package com.memoirmaps.app.ui

import android.content.Intent
import android.os.Bundle
import android.widget.Button
import android.widget.EditText
import android.widget.RadioGroup
import android.widget.TextView
import androidx.appcompat.app.AppCompatActivity
import androidx.core.view.ViewCompat
import androidx.core.view.WindowInsetsCompat
import com.memoirmaps.app.R
import com.memoirmaps.app.data.MemoirDatabaseHelper
import com.memoirmaps.app.engine.MapStyleEngine

class CheckoutActivity : AppCompatActivity() {

    private lateinit var dbHelper: MemoirDatabaseHelper

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_checkout)

        val root = findViewById<android.view.View>(android.R.id.content)
        ViewCompat.setOnApplyWindowInsetsListener(root) { v, insets ->
            val sys = insets.getInsets(WindowInsetsCompat.Type.systemBars())
            v.setPadding(sys.left, sys.top, sys.right, sys.bottom)
            insets
        }

        dbHelper = MemoirDatabaseHelper(this)

        val config = PosterIntentExtras.fromIntent(intent)
        val price = if (intent.hasExtra("PRICE")) {
            intent.getIntExtra("PRICE", config.calculatePriceNpr())
        } else {
            config.calculatePriceNpr()
        }

        val styleName = MapStyleEngine.getPalette(config.styleId).name
        findViewById<TextView>(R.id.tvOrderItemTitle)?.text =
            config.headline.ifBlank { config.locationName }
        findViewById<TextView>(R.id.tvOrderItemMeta)?.text =
            "${config.summaryLine()} · $styleName"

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
            val name = editName.text.toString().trim()
            val phone = editPhone.text.toString().trim()
            val city = editCity.text.toString().trim()
            val tole = editTole.text.toString().trim()

            if (name.length < 2) {
                editName.error = "Please enter recipient name"
                editName.requestFocus()
                return@setOnClickListener
            }
            if (phone.length < 7) {
                editPhone.error = "Please enter a valid contact number"
                editPhone.requestFocus()
                return@setOnClickListener
            }
            if (city.isEmpty()) {
                editCity.error = "Please enter city or municipality"
                editCity.requestFocus()
                return@setOnClickListener
            }

            val address = if (tole.isNotEmpty()) "$city, $tole" else city
            val payMethod = when (radioGroup.checkedRadioButtonId) {
                R.id.rbEsewa -> "eSewa (Confirm on Delivery/Invoice)"
                R.id.rbKhalti -> "Khalti (Confirm on Delivery/Invoice)"
                R.id.rbFonepay -> "Fonepay QR (Confirm on Delivery/Invoice)"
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
