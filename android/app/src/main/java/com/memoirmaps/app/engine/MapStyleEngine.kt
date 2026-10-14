package com.memoirmaps.app.engine

import android.graphics.Color

data class MapPalette(
    val id: String,
    val name: String,
    val bg: Int,
    val water: Int,
    val roads: Int,
    val majorRoads: Int,
    val buildings: Int,
    val text: Int,
    val accent: Int
)

object MapStyleEngine {
    val PALETTES = mapOf(
        "minimal_light" to MapPalette(
            "minimal_light", "Minimal Light",
            Color.parseColor("#FDFBF7"), Color.parseColor("#DCE6EC"),
            Color.parseColor("#E5DEC9"), Color.parseColor("#C9BA9B"),
            Color.parseColor("#F3EDE2"), Color.parseColor("#1F2A44"),
            Color.parseColor("#B5482F")
        ),
        "midnight" to MapPalette(
            "midnight", "Midnight",
            Color.parseColor("#0B1118"), Color.parseColor("#162536"),
            Color.parseColor("#1F2F42"), Color.parseColor("#2F4663"),
            Color.parseColor("#131C27"), Color.parseColor("#E2E8F0"),
            Color.parseColor("#06B6D4")
        ),
        "terracotta" to MapPalette(
            "terracotta", "Terracotta Brick",
            Color.parseColor("#F8F2EC"), Color.parseColor("#D8E3E8"),
            Color.parseColor("#EAD4C7"), Color.parseColor("#B5482F"),
            Color.parseColor("#F2E2D6"), Color.parseColor("#1F2A44"),
            Color.parseColor("#B5482F")
        ),
        "himalayan" to MapPalette(
            "himalayan", "Himalayan Peaks",
            Color.parseColor("#F0F5F9"), Color.parseColor("#C7DDEB"),
            Color.parseColor("#D4E2ED"), Color.parseColor("#4A90E2"),
            Color.parseColor("#E4EDF4"), Color.parseColor("#1F2A44"),
            Color.parseColor("#2563EB")
        ),
        "sepia" to MapPalette(
            "sepia", "Vintage Sepia",
            Color.parseColor("#EFE8DA"), Color.parseColor("#DDD0BD"),
            Color.parseColor("#D8C9B0"), Color.parseColor("#9E825D"),
            Color.parseColor("#E5D9C4"), Color.parseColor("#3E2F1C"),
            Color.parseColor("#8B4513")
        ),
        "forest" to MapPalette(
            "forest", "Pine Forest",
            Color.parseColor("#EDF2EE"), Color.parseColor("#D1E2D7"),
            Color.parseColor("#D6E3D8"), Color.parseColor("#3E6B5A"),
            Color.parseColor("#E2EBE4"), Color.parseColor("#1C332A"),
            Color.parseColor("#3E6B5A")
        ),
        "gold_on_black" to MapPalette(
            "gold_on_black", "Gold on Black",
            Color.parseColor("#121214"), Color.parseColor("#222226"),
            Color.parseColor("#2E2A20"), Color.parseColor("#D9A441"),
            Color.parseColor("#1A1A1E"), Color.parseColor("#F7F2E9"),
            Color.parseColor("#D9A441")
        )
    )

    fun getPalette(styleId: String): MapPalette {
        return PALETTES[styleId] ?: PALETTES["minimal_light"]!!
    }
}
