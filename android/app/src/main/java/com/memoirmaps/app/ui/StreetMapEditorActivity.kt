package com.memoirmaps.app.ui

import android.content.Intent
import android.os.Bundle
import android.widget.*
import androidx.appcompat.app.AppCompatActivity
import com.memoirmaps.app.R
import com.memoirmaps.app.data.BikramSambat
import com.memoirmaps.app.data.NepalLocations
import com.memoirmaps.app.data.PosterConfig
import com.memoirmaps.app.engine.PosterCanvasView

class StreetMapEditorActivity : AppCompatActivity() {

    private lateinit var posterView: PosterCanvasView
    private lateinit var inputHeadline: EditText
    private lateinit var inputSubtitle: EditText
    private lateinit var tvPrice: TextView
    private var config = PosterConfig()

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_street_map_editor)

        val prodType = intent.getStringExtra("PRODUCT_TYPE") ?: "street_map"
        config.productType = prodType
        if (prodType == "star_map") {
            config.headline = "UNDER THESE STARS"
            config.subtitle = "Where our story began"
        }

        posterView = findViewById(R.id.editorCanvasView)
        inputHeadline = findViewById(R.id.editHeadline)
        inputSubtitle = findViewById(R.id.editSubtitle)
        tvPrice = findViewById(R.id.tvTotalPrice)

        inputHeadline.setText(config.headline)
        inputSubtitle.setText(config.subtitle)
        posterView.config = config

        setupLocationButtons()
        setupStyleButtons()
        setupShapeButtons()
        updatePrice()

        findViewById<Button>(R.id.btnProceedCheckout).setOnClickListener {
            val intent = Intent(this, CheckoutActivity::class.java).apply {
                putExtra("HEADLINE", config.headline)
                putExtra("SUBTITLE", config.subtitle)
                putExtra("STYLE", config.styleId)
                putExtra("PRICE", config.calculatePriceNpr())
            }
            startActivity(intent)
        }

        findViewById<Button>(R.id.btnViewOnWall).setOnClickListener {
            val intent = Intent(this, WallMockupActivity::class.java).apply {
                putExtra("STYLE", config.styleId)
                putExtra("HEADLINE", config.headline)
            }
            startActivity(intent)
        }
    }

    private fun setupLocationButtons() {
        findViewById<Button>(R.id.btnPlaceKtm)?.setOnClickListener { setPlace("kathmandu") }
        findViewById<Button>(R.id.btnPlacePkr)?.setOnClickListener { setPlace("pokhara") }
        findViewById<Button>(R.id.btnPlaceEbc)?.setOnClickListener { setPlace("everest_ebc") }
        findViewById<Button>(R.id.btnPlaceLumbini)?.setOnClickListener { setPlace("lumbini") }
    }

    private fun setPlace(id: String) {
        val place = NepalLocations.findPlace(id)
        config.locationName = place.nameEn
        config.headline = place.nameEn.uppercase()
        config.coordinates = place.coords
        inputHeadline.setText(config.headline)
        posterView.config = config
    }

    private fun setupStyleButtons() {
        findViewById<Button>(R.id.btnStyleMinimal)?.setOnClickListener { config.styleId = "minimal_light"; posterView.config = config }
        findViewById<Button>(R.id.btnStyleTerracotta)?.setOnClickListener { config.styleId = "terracotta"; posterView.config = config }
        findViewById<Button>(R.id.btnStyleHimalayan)?.setOnClickListener { config.styleId = "himalayan"; posterView.config = config }
        findViewById<Button>(R.id.btnStyleMidnight)?.setOnClickListener { config.styleId = "midnight"; posterView.config = config }
    }

    private fun setupShapeButtons() {
        findViewById<Button>(R.id.btnMaskRect)?.setOnClickListener { config.shapeMask = "rectangle"; posterView.config = config }
        findViewById<Button>(R.id.btnMaskCircle)?.setOnClickListener { config.shapeMask = "circle"; posterView.config = config }
        findViewById<Button>(R.id.btnMaskHeart)?.setOnClickListener { config.shapeMask = "heart"; posterView.config = config }
    }

    private fun updatePrice() {
        val price = config.calculatePriceNpr()
        tvPrice.text = "NPR ${String.format("%,d", price)}"
    }
}
