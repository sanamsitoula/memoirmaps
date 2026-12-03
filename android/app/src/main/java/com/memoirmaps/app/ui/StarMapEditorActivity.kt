package com.memoirmaps.app.ui

import android.content.Intent
import android.os.Bundle
import androidx.appcompat.app.AppCompatActivity

class StarMapEditorActivity : AppCompatActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        startActivity(
            Intent(this, StreetMapEditorActivity::class.java).apply {
                putExtra("PRODUCT_TYPE", "star_map")
            }
        )
        finish()
    }
}
