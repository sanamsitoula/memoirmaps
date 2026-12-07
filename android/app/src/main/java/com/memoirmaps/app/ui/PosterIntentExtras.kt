package com.memoirmaps.app.ui

import android.content.Intent
import com.memoirmaps.app.data.PosterConfig

object PosterIntentExtras {

    fun writeToIntent(config: PosterConfig, intent: Intent) {
        intent.apply {
            putExtra("PRODUCT_TYPE", config.productType)
            putExtra("STYLE", config.styleId)
            putExtra("SHAPE_MASK", config.shapeMask)
            putExtra("HEADLINE", config.headline)
            putExtra("SUBTITLE", config.subtitle)
            putExtra("LOCATION_NAME", config.locationName)
            putExtra("COORDINATES", config.coordinates)
            putExtra("DATE_BS", config.dateBs)
            putExtra("DATE_AD", config.dateAd)
            putExtra("CALENDAR_MODE", config.calendarMode)
            putExtra("SIZE_ID", config.sizeId)
            putExtra("FRAME_ID", config.frameId)
            putExtra("ZOOM", config.zoom)
            putExtra("PAN_X", config.panX)
            putExtra("PAN_Y", config.panY)
            putExtra("PRICE", config.calculatePriceNpr())
        }
    }

    fun fromIntent(intent: Intent, defaultConfig: PosterConfig = PosterConfig()): PosterConfig {
        return defaultConfig.apply {
            productType = intent.getStringExtra("PRODUCT_TYPE") ?: productType
            styleId = intent.getStringExtra("STYLE") ?: styleId
            shapeMask = intent.getStringExtra("SHAPE_MASK") ?: shapeMask
            headline = intent.getStringExtra("HEADLINE") ?: headline
            subtitle = intent.getStringExtra("SUBTITLE") ?: subtitle
            locationName = intent.getStringExtra("LOCATION_NAME") ?: locationName
            coordinates = intent.getStringExtra("COORDINATES") ?: coordinates
            dateBs = intent.getStringExtra("DATE_BS") ?: dateBs
            dateAd = intent.getStringExtra("DATE_AD") ?: dateAd
            calendarMode = intent.getStringExtra("CALENDAR_MODE") ?: calendarMode
            sizeId = intent.getStringExtra("SIZE_ID") ?: sizeId
            frameId = intent.getStringExtra("FRAME_ID") ?: frameId
            zoom = intent.getFloatExtra("ZOOM", zoom)
            panX = intent.getFloatExtra("PAN_X", panX)
            panY = intent.getFloatExtra("PAN_Y", panY)
        }
    }
}
