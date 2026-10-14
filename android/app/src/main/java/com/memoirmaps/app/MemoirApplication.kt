package com.memoirmaps.app

import android.app.Application
import android.util.Log

class MemoirApplication : Application() {
    override fun onCreate() {
        super.onCreate()
        Log.i("MemoirMaps", "Memoir Maps application initialized. Brand design system loaded.")
    }
}
