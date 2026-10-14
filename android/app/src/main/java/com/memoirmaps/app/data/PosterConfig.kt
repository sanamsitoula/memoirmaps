package com.memoirmaps.app.data

data class PosterConfig(
    val version: String = "1.0.0",
    var productType: String = "street_map", // street_map, star_map, trek_map
    var styleId: String = "minimal_light",
    var sizeId: String = "a3",
    var frameId: String = "oak_wood",
    var shapeMask: String = "rectangle", // rectangle, circle, heart, mountain
    var locationName: String = "Kathmandu",
    var latitude: Double = 27.7172,
    var longitude: Double = 85.3240,
    var zoom: Float = 1.0f,
    var panX: Float = 0f,
    var panY: Float = 0f,
    var headline: String = "KATHMANDU",
    var subtitle: String = "Where our story began",
    var dateAd: String = "2021-11-01",
    var dateBs: String = "१५ कात्तिक २०७८",
    var calendarMode: String = "BS",
    var coordinates: String = "27°43'02\" N / 85°19'26\" E",
    var customNote: String = "Dedicated to you, forever.",
    var showMarker: Boolean = true
) {
    fun calculatePriceNpr(): Int {
        val basePrice = when (sizeId) {
            "a4" -> 1200
            "a3" -> 1800
            "30x40" -> 2200
            "50x70" -> 3400
            else -> 1800
        }
        val framePrice = when (frameId) {
            "oak_wood" -> 1400
            "matte_black", "pure_white" -> 1200
            else -> 0
        }
        return basePrice + framePrice
    }
}
