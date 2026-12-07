package com.memoirmaps.app.ui

import android.content.Intent
import android.os.Bundle
import android.widget.Button
import android.widget.TextView
import androidx.appcompat.app.AppCompatActivity
import androidx.core.content.ContextCompat
import androidx.core.view.ViewCompat
import androidx.core.view.WindowInsetsCompat
import com.memoirmaps.app.R
import com.memoirmaps.app.data.PosterConfig
import com.memoirmaps.app.engine.PosterCanvasView

class WallMockupActivity : AppCompatActivity() {

    private lateinit var mockView: PosterCanvasView
    private lateinit var tvSpec: TextView
    private lateinit var tvPrice: TextView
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

        config = PosterIntentExtras.fromIntent(intent)

        mockView = findViewById(R.id.mockupPosterCanvas)
        tvSpec = findViewById(R.id.tvMockupSpec)
        tvPrice = findViewById(R.id.tvMockupPrice)

        mockView.showFrame = true
        mockView.isInteractive = false
        mockView.config = config

        val sizeButtons = mapOf(
            "a4" to findViewById<Button>(R.id.btnMockSizeA4),
            "a3" to findViewById<Button>(R.id.btnMockSizeA3),
            "30x40" to findViewById<Button>(R.id.btnMockSize30x40),
            "50x70" to findViewById<Button>(R.id.btnMockSize50x70)
        )
        sizeButtons.forEach { (id, btn) ->
            btn?.setOnClickListener {
                config.sizeId = id
                mockView.refreshDisplay()
                refreshMockupUi()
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
                mockView.refreshDisplay()
                refreshMockupUi()
            }
        }

        refreshMockupUi()

        findViewById<Button>(R.id.btnOrderFromMockup)?.setOnClickListener {
            val checkoutIntent = Intent(this, CheckoutActivity::class.java)
            PosterIntentExtras.writeToIntent(config, checkoutIntent)
            startActivity(checkoutIntent)
        }
    }

    private fun refreshMockupUi() {
        tvSpec.text = config.summaryLine()
        tvPrice.text = "NPR ${String.format("%,d", config.calculatePriceNpr())}"

        PosterSelectionUi.styleChipGroup(
            mapOf(
                "a4" to findViewById(R.id.btnMockSizeA4),
                "a3" to findViewById(R.id.btnMockSizeA3),
                "30x40" to findViewById(R.id.btnMockSize30x40),
                "50x70" to findViewById(R.id.btnMockSize50x70)
            ),
            config.sizeId,
            this,
            unselectedBgColor = ContextCompat.getColor(this, R.color.color_paper)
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
