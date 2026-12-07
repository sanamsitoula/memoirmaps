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
    private lateinit var tvPosterSpec: TextView
    private lateinit var dbHelper: MemoirDatabaseHelper
    private var config = PosterConfig()
    private var activePlaceId = "kathmandu"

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
                activePlaceId = "everest_ebc"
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
        tvPosterSpec = findViewById(R.id.tvEditorPosterSpec)

        posterView.showFrame = true
        posterView.isInteractive = true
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
        setupSizeFrameAndCalendarButtons()
        refreshSelectionUi()

        findViewById<Button>(R.id.btnSharePoster)?.setOnClickListener {
            sharePosterPng()
        }

        findViewById<Button>(R.id.btnViewOnWall).setOnClickListener {
            val intent = Intent(this, WallMockupActivity::class.java)
            PosterIntentExtras.writeToIntent(config, intent)
            startActivity(intent)
        }

        findViewById<Button>(R.id.btnProceedCheckout).setOnClickListener {
            dbHelper.saveDesign(config)
            val intent = Intent(this, CheckoutActivity::class.java)
            PosterIntentExtras.writeToIntent(config, intent)
            startActivity(intent)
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
        val placeButtons = mapOf(
            "kathmandu" to findViewById<Button>(R.id.btnPlaceKtm),
            "pokhara" to findViewById<Button>(R.id.btnPlacePkr),
            "everest_ebc" to findViewById<Button>(R.id.btnPlaceEbc),
            "lumbini" to findViewById<Button>(R.id.btnPlaceLumbini),
            "bhaktapur" to findViewById<Button>(R.id.btnPlaceBhaktapur),
            "janakpur" to findViewById<Button>(R.id.btnPlaceJanakpur)
        )
        placeButtons.forEach { (id, btn) ->
            btn?.setOnClickListener { setPlace(id) }
        }
    }

    private fun setPlace(id: String) {
        activePlaceId = id
        val place = NepalLocations.findPlace(id)
        config.locationName = place.nameEn
        config.headline = place.nameEn.uppercase()
        config.subtitle = place.subtitleEn
        config.coordinates = place.coords
        inputHeadline.setText(config.headline)
        inputSubtitle.setText(config.subtitle)
        posterView.refreshDisplay()
        refreshSelectionUi()
    }

    private fun setupStyleButtons() {
        val styleButtons = mapOf(
            "minimal_light" to findViewById<Button>(R.id.btnStyleMinimal),
            "terracotta" to findViewById<Button>(R.id.btnStyleTerracotta),
            "himalayan" to findViewById<Button>(R.id.btnStyleHimalayan),
            "midnight" to findViewById<Button>(R.id.btnStyleMidnight),
            "sepia" to findViewById<Button>(R.id.btnStyleSepia),
            "forest" to findViewById<Button>(R.id.btnStyleForest),
            "gold_on_black" to findViewById<Button>(R.id.btnStyleGoldBlack)
        )
        styleButtons.forEach { (id, btn) ->
            btn?.setOnClickListener {
                config.styleId = id
                posterView.invalidate()
                refreshSelectionUi()
            }
        }
    }

    private fun setupShapeButtons() {
        val maskButtons = mapOf(
            "rectangle" to findViewById<Button>(R.id.btnMaskRect),
            "circle" to findViewById<Button>(R.id.btnMaskCircle),
            "heart" to findViewById<Button>(R.id.btnMaskHeart)
        )
        maskButtons.forEach { (id, btn) ->
            btn?.setOnClickListener {
                config.shapeMask = id
                posterView.invalidate()
                refreshSelectionUi()
            }
        }
    }

    private fun setupSizeFrameAndCalendarButtons() {
        val sizeButtons = mapOf(
            "a4" to findViewById<Button>(R.id.btnSizeA4),
            "a3" to findViewById<Button>(R.id.btnSizeA3),
            "30x40" to findViewById<Button>(R.id.btnSize30x40),
            "50x70" to findViewById<Button>(R.id.btnSize50x70)
        )
        sizeButtons.forEach { (id, btn) ->
            btn?.setOnClickListener {
                config.sizeId = id
                posterView.refreshDisplay()
                refreshSelectionUi()
            }
        }

        val frameButtons = mapOf(
            "none" to findViewById<Button>(R.id.btnFrameNone),
            "oak_wood" to findViewById<Button>(R.id.btnFrameOak),
            "matte_black" to findViewById<Button>(R.id.btnFrameBlack),
            "pure_white" to findViewById<Button>(R.id.btnFrameWhite)
        )
        frameButtons.forEach { (id, btn) ->
            btn?.setOnClickListener {
                config.frameId = id
                posterView.refreshDisplay()
                refreshSelectionUi()
            }
        }

        val btnCal = findViewById<Button>(R.id.btnToggleCalendar)
        btnCal?.setOnClickListener {
            config.calendarMode = if (config.calendarMode == "BS") "AD" else "BS"
            btnCal.text = if (config.calendarMode == "BS") "Calendar: BS" else "Calendar: AD"
            posterView.invalidate()
        }
    }

    private fun refreshSelectionUi() {
        val price = config.calculatePriceNpr()
        tvPrice.text = "NPR ${String.format("%,d", price)}"
        tvPosterSpec.text = config.summaryLine()

        PosterSelectionUi.styleChipGroup(
            mapOf(
                "kathmandu" to findViewById(R.id.btnPlaceKtm),
                "pokhara" to findViewById(R.id.btnPlacePkr),
                "everest_ebc" to findViewById(R.id.btnPlaceEbc),
                "lumbini" to findViewById(R.id.btnPlaceLumbini),
                "bhaktapur" to findViewById(R.id.btnPlaceBhaktapur),
                "janakpur" to findViewById(R.id.btnPlaceJanakpur)
            ),
            activePlaceId,
            this
        )

        PosterSelectionUi.styleSwatchGroup(
            mapOf(
                "minimal_light" to findViewById(R.id.btnStyleMinimal),
                "terracotta" to findViewById(R.id.btnStyleTerracotta),
                "himalayan" to findViewById(R.id.btnStyleHimalayan),
                "midnight" to findViewById(R.id.btnStyleMidnight),
                "sepia" to findViewById(R.id.btnStyleSepia),
                "forest" to findViewById(R.id.btnStyleForest),
                "gold_on_black" to findViewById(R.id.btnStyleGoldBlack)
            ),
            config.styleId,
            setOf("terracotta", "himalayan", "midnight", "sepia", "forest", "gold_on_black"),
            this
        )

        PosterSelectionUi.styleChipGroup(
            mapOf(
                "rectangle" to findViewById(R.id.btnMaskRect),
                "circle" to findViewById(R.id.btnMaskCircle),
                "heart" to findViewById(R.id.btnMaskHeart)
            ),
            config.shapeMask,
            this
        )

        PosterSelectionUi.styleChipGroup(
            mapOf(
                "a4" to findViewById(R.id.btnSizeA4),
                "a3" to findViewById(R.id.btnSizeA3),
                "30x40" to findViewById(R.id.btnSize30x40),
                "50x70" to findViewById(R.id.btnSize50x70)
            ),
            config.sizeId,
            this
        )

        PosterSelectionUi.styleSwatchGroup(
            mapOf(
                "none" to findViewById(R.id.btnFrameNone),
                "oak_wood" to findViewById(R.id.btnFrameOak),
                "matte_black" to findViewById(R.id.btnFrameBlack),
                "pure_white" to findViewById(R.id.btnFrameWhite)
            ),
            config.frameId,
            setOf("oak_wood", "matte_black"),
            this
        )
    }
}
