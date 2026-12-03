package com.memoirmaps.app.ui

import android.content.Intent
import android.graphics.Bitmap
import android.os.Bundle
import android.widget.Button
import android.widget.EditText
import android.widget.TextView
import android.widget.Toast
import androidx.appcompat.app.AppCompatActivity
import androidx.core.content.FileProvider
import androidx.core.view.ViewCompat
import androidx.core.view.WindowInsetsCompat
import androidx.core.widget.doAfterTextChanged
import com.memoirmaps.app.R
import com.memoirmaps.app.data.MemoirDatabaseHelper
import com.memoirmaps.app.data.NepalLocations
import com.memoirmaps.app.data.PosterConfig
import com.memoirmaps.app.engine.PosterCanvasView
import java.io.File
import java.io.FileOutputStream

class StreetMapEditorActivity : AppCompatActivity() {

    private lateinit var posterView: PosterCanvasView
    private lateinit var inputHeadline: EditText
    private lateinit var inputSubtitle: EditText
    private lateinit var tvPrice: TextView
    private lateinit var dbHelper: MemoirDatabaseHelper
    private var config = PosterConfig()

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_street_map_editor)

        val root = findViewById<android.view.View>(android.R.id.content)
        ViewCompat.setOnApplyWindowInsetsListener(root) { v, insets ->
            val sys = insets.getInsets(WindowInsetsCompat.Type.systemBars())
            v.setPadding(sys.left, sys.top, sys.right, sys.bottom)
            insets
        }

        dbHelper = MemoirDatabaseHelper(this)

        val prodType = intent.getStringExtra("PRODUCT_TYPE") ?: "street_map"
        config.productType = prodType
        when (prodType) {
            "star_map" -> {
                config.styleId = "midnight"
                config.headline = "UNDER THESE STARS"
                config.subtitle = "Where our story began"
            }
            "trek_map" -> {
                val ebc = NepalLocations.findPlace("everest_ebc")
                config.styleId = "himalayan"
                config.locationName = ebc.nameEn
                config.headline = ebc.nameEn.uppercase()
                config.subtitle = ebc.subtitleEn
                config.coordinates = ebc.coords
            }
        }

        posterView = findViewById(R.id.editorCanvasView)
        inputHeadline = findViewById(R.id.editHeadline)
        inputSubtitle = findViewById(R.id.editSubtitle)
        tvPrice = findViewById(R.id.tvTotalPrice)

        inputHeadline.setText(config.headline)
        inputSubtitle.setText(config.subtitle)
        posterView.config = config

        inputHeadline.doAfterTextChanged { text ->
            config.headline = text?.toString().orEmpty()
            posterView.invalidate()
        }
        inputSubtitle.doAfterTextChanged { text ->
            config.subtitle = text?.toString().orEmpty()
            posterView.invalidate()
        }

        setupLocationButtons()
        setupStyleButtons()
        setupShapeButtons()
        setupSizeAndCalendarButtons()
        updatePrice()

        findViewById<Button>(R.id.btnSharePoster)?.setOnClickListener {
            sharePosterPng()
        }

        findViewById<Button>(R.id.btnViewOnWall).setOnClickListener {
            val intent = Intent(this, WallMockupActivity::class.java)
            putConfigExtras(intent)
            startActivity(intent)
        }

        findViewById<Button>(R.id.btnProceedCheckout).setOnClickListener {
            dbHelper.saveDesign(config)
            val intent = Intent(this, CheckoutActivity::class.java)
            putConfigExtras(intent)
            startActivity(intent)
        }
    }

    private fun putConfigExtras(intent: Intent) {
        intent.apply {
            putExtra("PRODUCT_TYPE", config.productType)
            putExtra("STYLE", config.styleId)
            putExtra("SHAPE_MASK", config.shapeMask)
            putExtra("HEADLINE", config.headline)
            putExtra("SUBTITLE", config.subtitle)
            putExtra("LOCATION_NAME", config.locationName)
            putExtra("COORDINATES", config.coordinates)
            putExtra("DATE_BS", config.dateBs)
            putExtra("DATE_AD", config.dateAd)
            putExtra("CALENDAR_MODE", config.calendarMode)
            putExtra("SIZE_ID", config.sizeId)
            putExtra("FRAME_ID", config.frameId)
            putExtra("PRICE", config.calculatePriceNpr())
        }
    }

    private fun sharePosterPng() {
        try {
            val outDir = File(cacheDir, "posters").apply { mkdirs() }
            val file = File(outDir, "memoir_poster_${System.currentTimeMillis()}.png")
            val bmp = posterView.exportBitmap()
            FileOutputStream(file).use { out ->
                bmp.compress(Bitmap.CompressFormat.PNG, 100, out)
            }
            bmp.recycle()

            val uri = FileProvider.getUriForFile(this, "$packageName.fileprovider", file)
            val shareIntent = Intent(Intent.ACTION_SEND).apply {
                type = "image/png"
                putExtra(Intent.EXTRA_STREAM, uri)
                putExtra(Intent.EXTRA_SUBJECT, "Memoir Maps — ${config.headline}")
                addFlags(Intent.FLAG_GRANT_READ_URI_PERMISSION)
            }
            startActivity(Intent.createChooser(shareIntent, "Share Poster Preview"))
        } catch (e: Exception) {
            Toast.makeText(this, "Could not export poster preview", Toast.LENGTH_SHORT).show()
        }
    }

    private fun setupLocationButtons() {
        findViewById<Button>(R.id.btnPlaceKtm)?.setOnClickListener { setPlace("kathmandu") }
        findViewById<Button>(R.id.btnPlacePkr)?.setOnClickListener { setPlace("pokhara") }
        findViewById<Button>(R.id.btnPlaceEbc)?.setOnClickListener { setPlace("everest_ebc") }
        findViewById<Button>(R.id.btnPlaceLumbini)?.setOnClickListener { setPlace("lumbini") }
        findViewById<Button>(R.id.btnPlaceBhaktapur)?.setOnClickListener { setPlace("bhaktapur") }
        findViewById<Button>(R.id.btnPlaceJanakpur)?.setOnClickListener { setPlace("janakpur") }
    }

    private fun setPlace(id: String) {
        val place = NepalLocations.findPlace(id)
        config.locationName = place.nameEn
        config.headline = place.nameEn.uppercase()
        config.subtitle = place.subtitleEn
        config.coordinates = place.coords
        inputHeadline.setText(config.headline)
        inputSubtitle.setText(config.subtitle)
        posterView.config = config
    }

    private fun setupStyleButtons() {
        findViewById<Button>(R.id.btnStyleMinimal)?.setOnClickListener { config.styleId = "minimal_light"; posterView.invalidate() }
        findViewById<Button>(R.id.btnStyleTerracotta)?.setOnClickListener { config.styleId = "terracotta"; posterView.invalidate() }
        findViewById<Button>(R.id.btnStyleHimalayan)?.setOnClickListener { config.styleId = "himalayan"; posterView.invalidate() }
        findViewById<Button>(R.id.btnStyleMidnight)?.setOnClickListener { config.styleId = "midnight"; posterView.invalidate() }
        findViewById<Button>(R.id.btnStyleSepia)?.setOnClickListener { config.styleId = "sepia"; posterView.invalidate() }
        findViewById<Button>(R.id.btnStyleForest)?.setOnClickListener { config.styleId = "forest"; posterView.invalidate() }
        findViewById<Button>(R.id.btnStyleGoldBlack)?.setOnClickListener { config.styleId = "gold_on_black"; posterView.invalidate() }
    }

    private fun setupShapeButtons() {
        findViewById<Button>(R.id.btnMaskRect)?.setOnClickListener { config.shapeMask = "rectangle"; posterView.invalidate() }
        findViewById<Button>(R.id.btnMaskCircle)?.setOnClickListener { config.shapeMask = "circle"; posterView.invalidate() }
        findViewById<Button>(R.id.btnMaskHeart)?.setOnClickListener { config.shapeMask = "heart"; posterView.invalidate() }
    }

    private fun setupSizeAndCalendarButtons() {
        findViewById<Button>(R.id.btnSizeA4)?.setOnClickListener { config.sizeId = "a4"; updatePrice() }
        findViewById<Button>(R.id.btnSizeA3)?.setOnClickListener { config.sizeId = "a3"; updatePrice() }
        findViewById<Button>(R.id.btnSize50x70)?.setOnClickListener { config.sizeId = "50x70"; updatePrice() }

        val btnCal = findViewById<Button>(R.id.btnToggleCalendar)
        btnCal?.setOnClickListener {
            config.calendarMode = if (config.calendarMode == "BS") "AD" else "BS"
            btnCal.text = if (config.calendarMode == "BS") "Calendar: BS" else "Calendar: AD"
            posterView.invalidate()
        }
    }

    private fun updatePrice() {
        val price = config.calculatePriceNpr()
        tvPrice.text = "NPR ${String.format("%,d", price)}"
    }
}
