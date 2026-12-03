package com.memoirmaps.app.ui

import android.content.Intent
import android.os.Bundle
import android.widget.Button
import androidx.appcompat.app.AppCompatActivity
import androidx.core.view.ViewCompat
import androidx.core.view.WindowInsetsCompat
import com.memoirmaps.app.R
import com.memoirmaps.app.data.PosterConfig
import com.memoirmaps.app.engine.PosterCanvasView

class WallMockupActivity : AppCompatActivity() {

    private lateinit var mockView: PosterCanvasView
    private var config = PosterConfig()

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_wall_mockup)

        val root = findViewById<android.view.View>(android.R.id.content)
        ViewCompat.setOnApplyWindowInsetsListener(root) { v, insets ->
            val sys = insets.getInsets(WindowInsetsCompat.Type.systemBars())
            v.setPadding(sys.left, sys.top, sys.right, sys.bottom)
            insets
        }

        config.apply {
            productType = intent.getStringExtra("PRODUCT_TYPE") ?: productType
            styleId = intent.getStringExtra("STYLE") ?: styleId
            shapeMask = intent.getStringExtra("SHAPE_MASK") ?: shapeMask
            headline = intent.getStringExtra("HEADLINE") ?: headline
            subtitle = intent.getStringExtra("SUBTITLE") ?: subtitle
            locationName = intent.getStringExtra("LOCATION_NAME") ?: locationName
            coordinates = intent.getStringExtra("COORDINATES") ?: coordinates
            dateBs = intent.getStringExtra("DATE_BS") ?: dateBs
            dateAd = intent.getStringExtra("DATE_AD") ?: dateAd
            calendarMode = intent.getStringExtra("CALENDAR_MODE") ?: calendarMode
            sizeId = intent.getStringExtra("SIZE_ID") ?: sizeId
            frameId = intent.getStringExtra("FRAME_ID") ?: frameId
        }

        mockView = findViewById(R.id.mockupPosterCanvas)
        mockView.showFrame = true
        mockView.config = config

        findViewById<Button>(R.id.btnFrameOak).setOnClickListener {
            config.frameId = "oak_wood"
            mockView.invalidate()
        }
        findViewById<Button>(R.id.btnFrameBlack).setOnClickListener {
            config.frameId = "matte_black"
            mockView.invalidate()
        }
        findViewById<Button>(R.id.btnFrameWhite).setOnClickListener {
            config.frameId = "pure_white"
            mockView.invalidate()
        }
        findViewById<Button>(R.id.btnOrderFromMockup)?.setOnClickListener {
            startActivity(
                Intent(this, CheckoutActivity::class.java).apply {
                    putExtra("HEADLINE", config.headline)
                    putExtra("PRICE", config.calculatePriceNpr())
                }
            )
        }
    }
}
