package com.memoirmaps.app.data

import android.content.ContentValues
import android.content.Context
import android.database.sqlite.SQLiteDatabase
import android.database.sqlite.SQLiteOpenHelper
import com.google.gson.Gson

class MemoirDatabaseHelper(context: Context) : SQLiteOpenHelper(context, "memoir_maps.db", null, 1) {

    private val gson = Gson()

    override fun onCreate(db: SQLiteDatabase) {
        db.execSQL(
            """
            CREATE TABLE saved_designs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                headline TEXT,
                product_type TEXT,
                style_id TEXT,
                config_json TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
            """.trimIndent()
        )
        db.execSQL(
            """
            CREATE TABLE orders (
                order_id TEXT PRIMARY KEY,
                customer_name TEXT,
                phone TEXT,
                address TEXT,
                payment_method TEXT,
                total_npr INTEGER,
                status TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
            """.trimIndent()
        )
    }

    override fun onUpgrade(db: SQLiteDatabase, oldVersion: Int, newVersion: Int) {
        db.execSQL("DROP TABLE IF EXISTS saved_designs")
        db.execSQL("DROP TABLE IF EXISTS orders")
        onCreate(db)
    }

    fun saveDesign(config: PosterConfig): Long {
        val db = writableDatabase
        val values = ContentValues().apply {
            put("headline", config.headline)
            put("product_type", config.productType)
            put("style_id", config.styleId)
            put("config_json", gson.toJson(config))
        }
        return db.insert("saved_designs", null, values)
    }

    fun saveOrder(orderId: String, name: String, phone: String, address: String, payMethod: String, total: Int): Long {
        val db = writableDatabase
        val values = ContentValues().apply {
            put("order_id", orderId)
            put("customer_name", name)
            put("phone", phone)
            put("address", address)
            put("payment_method", payMethod)
            put("total_npr", total)
            put("status", "Processing")
        }
        return db.insert("orders", null, values)
    }
}
