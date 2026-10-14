package com.memoirmaps.app.ui

import android.os.Bundle
import android.widget.Button
import android.widget.TextView
import androidx.appcompat.app.AppCompatActivity
import com.memoirmaps.app.R

class OrderSuccessActivity : AppCompatActivity() {

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_order_success)

        val orderId = intent.getStringExtra("ORDER_ID") ?: "MM-84920"
        val total = intent.getIntExtra("TOTAL", 3350)
        val payMethod = intent.getStringExtra("PAY_METHOD") ?: "eSewa"

        findViewById<TextView>(R.id.tvOrderId).text = orderId
        findViewById<TextView>(R.id.tvOrderDetails).text = "Total: NPR ${String.format("%,d", total)} via $payMethod"

        findViewById<Button>(R.id.btnDone).setOnClickListener {
            finish()
        }
    }
}
