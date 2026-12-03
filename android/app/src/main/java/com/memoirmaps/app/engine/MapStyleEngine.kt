package com.memoirmaps.app.engine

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
            0xFFFDFBF7.toInt(), 0xFFDCE6EC.toInt(),
            0xFFE5DEC9.toInt(), 0xFFC9BA9B.toInt(),
            0xFFF3EDE2.toInt(), 0xFF1F2A44.toInt(),
            0xFFB5482F.toInt()
        ),
        "midnight" to MapPalette(
            "midnight", "Midnight",
            0xFF0B1118.toInt(), 0xFF162536.toInt(),
            0xFF1F2F42.toInt(), 0xFF2F4663.toInt(),
            0xFF131C27.toInt(), 0xFFE2E8F0.toInt(),
            0xFF06B6D4.toInt()
        ),
        "terracotta" to MapPalette(
            "terracotta", "Terracotta Brick",
            0xFFF8F2EC.toInt(), 0xFFD8E3E8.toInt(),
            0xFFEAD4C7.toInt(), 0xFFB5482F.toInt(),
            0xFFF2E2D6.toInt(), 0xFF1F2A44.toInt(),
            0xFFB5482F.toInt()
        ),
        "himalayan" to MapPalette(
            "himalayan", "Himalayan Peaks",
            0xFFF0F5F9.toInt(), 0xFFC7DDEB.toInt(),
            0xFFD4E2ED.toInt(), 0xFF4A90E2.toInt(),
            0xFFE4EDF4.toInt(), 0xFF1F2A44.toInt(),
            0xFF2563EB.toInt()
        ),
        "sepia" to MapPalette(
            "sepia", "Vintage Sepia",
            0xFFEFE8DA.toInt(), 0xFFDDD0BD.toInt(),
            0xFFD8C9B0.toInt(), 0xFF9E825D.toInt(),
            0xFFE5D9C4.toInt(), 0xFF3E2F1C.toInt(),
            0xFF8B4513.toInt()
        ),
        "forest" to MapPalette(
            "forest", "Pine Forest",
            0xFFEDF2EE.toInt(), 0xFFD1E2D7.toInt(),
            0xFFD6E3D8.toInt(), 0xFF3E6B5A.toInt(),
            0xFFE2EBE4.toInt(), 0xFF1C332A.toInt(),
            0xFF3E6B5A.toInt()
        ),
        "gold_on_black" to MapPalette(
            "gold_on_black", "Gold on Black",
            0xFF121214.toInt(), 0xFF222226.toInt(),
            0xFF2E2A20.toInt(), 0xFFD9A441.toInt(),
            0xFF1A1A1E.toInt(), 0xFFF7F2E9.toInt(),
            0xFFD9A441.toInt()
        )
    )

    fun getPalette(styleId: String): MapPalette {
        return PALETTES[styleId] ?: PALETTES["minimal_light"]!!
    }
}
