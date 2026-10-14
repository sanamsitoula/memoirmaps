package com.memoirmaps.app

import android.content.Intent
import android.os.Bundle
import android.widget.Button
import android.widget.TextView
import androidx.appcompat.app.AppCompatActivity
import com.memoirmaps.app.ui.CheckoutActivity
import com.memoirmaps.app.ui.StreetMapEditorActivity
import com.memoirmaps.app.ui.WallMockupActivity

class MainActivity : AppCompatActivity() {

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_main)

        findViewById<Button>(R.id.btnOpenStreetEditor).setOnClickListener {
            val intent = Intent(this, StreetMapEditorActivity::class.java).apply {
                putExtra("PRODUCT_TYPE", "street_map")
            }
            startActivity(intent)
        }

        findViewById<Button>(R.id.btnOpenStarEditor).setOnClickListener {
            val intent = Intent(this, StreetMapEditorActivity::class.java).apply {
                putExtra("PRODUCT_TYPE", "star_map")
            }
            startActivity(intent)
        }

        findViewById<Button>(R.id.btnOpenWallMockup).setOnClickListener {
            startActivity(Intent(this, WallMockupActivity::class.java))
        }
    }
}
