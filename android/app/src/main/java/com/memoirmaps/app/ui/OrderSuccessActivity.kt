package com.memoirmaps.app.ui

import android.os.Bundle
import android.widget.Button
import android.widget.TextView
import androidx.appcompat.app.AppCompatActivity
import androidx.core.view.ViewCompat
import androidx.core.view.WindowInsetsCompat
import com.memoirmaps.app.R

class OrderSuccessActivity : AppCompatActivity() {

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_order_success)

        val root = findViewById<android.view.View>(android.R.id.content)
        ViewCompat.setOnApplyWindowInsetsListener(root) { v, insets ->
            val sys = insets.getInsets(WindowInsetsCompat.Type.systemBars())
            v.setPadding(sys.left, sys.top, sys.right, sys.bottom)
            insets
        }

        val orderId = intent.getStringExtra("ORDER_ID") ?: "MM-84920"
        val total = intent.getIntExtra("TOTAL", 3350)
        val payMethod = intent.getStringExtra("PAY_METHOD") ?: "Cash on Delivery"

        findViewById<TextView>(R.id.tvOrderId).text = orderId
        findViewById<TextView>(R.id.tvOrderDetails).text =
            "Saved request total: NPR ${String.format("%,d", total)} ($payMethod)"

        findViewById<Button>(R.id.btnDone).setOnClickListener {
            finish()
        }
    }
}
