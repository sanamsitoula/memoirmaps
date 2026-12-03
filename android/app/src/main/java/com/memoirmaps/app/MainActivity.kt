package com.memoirmaps.app

import android.content.Intent
import android.os.Bundle
import android.widget.Button
import androidx.appcompat.app.AppCompatActivity
import androidx.core.view.ViewCompat
import androidx.core.view.WindowInsetsCompat
import com.memoirmaps.app.ui.StreetMapEditorActivity
import com.memoirmaps.app.ui.WallMockupActivity

class MainActivity : AppCompatActivity() {

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_main)

        val root = findViewById<android.view.View>(android.R.id.content)
        ViewCompat.setOnApplyWindowInsetsListener(root) { v, insets ->
            val sys = insets.getInsets(WindowInsetsCompat.Type.systemBars())
            v.setPadding(sys.left, sys.top, sys.right, sys.bottom)
            insets
        }

        findViewById<Button>(R.id.btnOpenStreetEditor).setOnClickListener {
            startActivity(
                Intent(this, StreetMapEditorActivity::class.java).apply {
                    putExtra("PRODUCT_TYPE", "street_map")
                }
            )
        }

        findViewById<Button>(R.id.btnOpenStarEditor).setOnClickListener {
            startActivity(
                Intent(this, StreetMapEditorActivity::class.java).apply {
                    putExtra("PRODUCT_TYPE", "star_map")
                }
            )
        }

        findViewById<Button>(R.id.btnOpenTrekEditor)?.setOnClickListener {
            startActivity(
                Intent(this, StreetMapEditorActivity::class.java).apply {
                    putExtra("PRODUCT_TYPE", "trek_map")
                }
            )
        }

        findViewById<Button>(R.id.btnOpenWallMockup).setOnClickListener {
            startActivity(Intent(this, WallMockupActivity::class.java))
        }
    }
}
