package com.memoirmaps.app.ui

import android.os.Bundle
import android.widget.Button
import androidx.appcompat.app.AppCompatActivity
import com.memoirmaps.app.R
import com.memoirmaps.app.data.PosterConfig
import com.memoirmaps.app.engine.PosterCanvasView

class WallMockupActivity : AppCompatActivity() {

    private lateinit var mockView: PosterCanvasView
    private var config = PosterConfig()

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_wall_mockup)

        val style = intent.getStringExtra("STYLE") ?: "minimal_light"
        val headline = intent.getStringExtra("HEADLINE") ?: "KATHMANDU"
        config.styleId = style
        config.headline = headline

        mockView = findViewById(R.id.mockupPosterCanvas)
        mockView.config = config

        findViewById<Button>(R.id.btnFrameOak).setOnClickListener {
            config.frameId = "oak_wood"
            mockView.config = config
        }
        findViewById<Button>(R.id.btnFrameBlack).setOnClickListener {
            config.frameId = "matte_black"
            mockView.config = config
        }
        findViewById<Button>(R.id.btnFrameWhite).setOnClickListener {
            config.frameId = "pure_white"
            mockView.config = config
        }
    }
}
