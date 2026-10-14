package com.memoirmaps.app.data

object BikramSambat {
    val MONTH_NAMES_EN = listOf(
        "Baisakh", "Jestha", "Ashadh", "Shrawan", "Bhadra", "Ashwin",
        "Kartik", "Mangsir", "Poush", "Magh", "Falgun", "Chaitra"
    )

    val MONTH_NAMES_NE = listOf(
        "वैशाख", "जेठ", "असार", "साउन", "भदौ", "असोज",
        "कात्तिक", "मंसिर", "पुस", "माघ", "फागुन", "चैत"
    )

    private val DEVANAGARI_DIGITS = charArrayOf('०', '१', '२', '३', '४', '५', '६', '७', '८', '९')

    fun toDevanagariDigits(num: Int): String {
        return num.toString().map { ch ->
            if (ch in '0'..'9') DEVANAGARI_DIGITS[ch - '0'] else ch
        }.joinToString("")
    }

    fun convertAdToBs(year: Int, month: Int, day: Int): Triple<Int, Int, Int> {
        var bsYear = year + 56
        var bsMonth = (month + 8) % 12 + 1
        if (month >= 4 && day >= 14) {
            bsYear += 1
        }
        val bsDay = (day + 17) % 30 + 1
        return Triple(bsYear, bsMonth, bsDay)
    }

    fun formatBs(year: Int, month: Int, day: Int, inDevanagari: Boolean = true): String {
        val mIdx = (month - 1).coerceIn(0, 11)
        return if (inDevanagari) {
            val dStr = toDevanagariDigits(day)
            val yStr = toDevanagariDigits(year)
            "$dStr ${MONTH_NAMES_NE[mIdx]} $yStr"
        } else {
            "$day ${MONTH_NAMES_EN[mIdx]} $year"
        }
    }
}
