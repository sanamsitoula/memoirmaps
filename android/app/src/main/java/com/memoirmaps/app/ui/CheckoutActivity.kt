package com.memoirmaps.app.ui

import android.content.Intent
import android.os.Bundle
import android.widget.*
import androidx.appcompat.app.AppCompatActivity
import com.memoirmaps.app.R
import com.memoirmaps.app.data.MemoirDatabaseHelper

class CheckoutActivity : AppCompatActivity() {

    private lateinit var dbHelper: MemoirDatabaseHelper

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_checkout)

        dbHelper = MemoirDatabaseHelper(this)

        val price = intent.getIntExtra("PRICE", 3200)
        val headline = intent.getStringExtra("HEADLINE") ?: "Kathmandu"

        val tvSubtotal = findViewById<TextView>(R.id.tvSubtotal)
        val tvTotal = findViewById<TextView>(R.id.tvTotal)
        tvSubtotal.text = "NPR ${String.format("%,d", price)}"
        tvTotal.text = "NPR ${String.format("%,d", price + 150)}"

        val editName = findViewById<EditText>(R.id.editCustomerName)
        val editPhone = findViewById<EditText>(R.id.editCustomerPhone)
        val editCity = findViewById<EditText>(R.id.editCity)
        val editTole = findViewById<EditText>(R.id.editTole)
        val radioGroup = findViewById<RadioGroup>(R.id.rgPayment)

        findViewById<Button>(R.id.btnPlaceOrder).setOnClickListener {
            val name = editName.text.toString().ifEmpty { "Customer" }
            val phone = editPhone.text.toString().ifEmpty { "9800000000" }
            val address = "${editCity.text}, ${editTole.text}"
            val payMethod = when (radioGroup.checkedRadioButtonId) {
                R.id.rbEsewa -> "eSewa"
                R.id.rbKhalti -> "Khalti"
                R.id.rbFonepay -> "Fonepay"
                else -> "Cash on Delivery"
            }

            val orderId = "MM-${(10000..99999).random()}"
            dbHelper.saveOrder(orderId, name, phone, address, payMethod, price + 150)

            val intent = Intent(this, OrderSuccessActivity::class.java).apply {
                putExtra("ORDER_ID", orderId)
                putExtra("TOTAL", price + 150)
                putExtra("PAY_METHOD", payMethod)
            }
            startActivity(intent)
            finish()
        }
    }
}
