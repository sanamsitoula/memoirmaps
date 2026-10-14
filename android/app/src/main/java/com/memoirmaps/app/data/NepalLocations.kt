package com.memoirmaps.app.data

data class NepalPlace(
    val id: String,
    val nameEn: String,
    val nameNe: String,
    val subtitleEn: String,
    val subtitleNe: String,
    val lat: Double,
    val lng: Double,
    val coords: String
)

object NepalLocations {
    val PLACES = listOf(
        NepalPlace("kathmandu", "Kathmandu", "काठमाडौँ", "The Valley of Temples", "मन्दिरहरूको उपत्यका", 27.7172, 85.3240, "27°43'02\" N / 85°19'26\" E"),
        NepalPlace("lalitpur", "Lalitpur (Patan)", "ललितपुर", "City of Fine Arts", "ललित कलाको सहर", 27.6710, 85.3216, "27°40'15\" N / 85°19'17\" E"),
        NepalPlace("bhaktapur", "Bhaktapur", "भक्तपुर", "City of Devotees", "भक्तहरूको सहर", 27.6710, 85.4298, "27°40'15\" N / 85°25'47\" E"),
        NepalPlace("pokhara", "Pokhara", "पोखरा", "Lakeside Under Annapurna", "फेवाताल र अन्नपूर्ण", 28.2096, 83.9856, "28°12'34\" N / 83°59'08\" E"),
        NepalPlace("everest_ebc", "Everest Base Camp", "सगरमाथा आधार शिविर", "Khumbu Glacier, 5,364m", "खुम्बु हिमनदी ५,३६४ मि.", 28.0072, 86.8594, "28°00'26\" N / 86°51'34\" E"),
        NepalPlace("lumbini", "Lumbini", "लुम्बिनी", "Birthplace of Lord Buddha", "भगवान् बुद्धको जन्मस्थल", 27.4839, 83.2760, "27°29'02\" N / 83°16'34\" E"),
        NepalPlace("janakpur", "Janakpur", "जनकपुर", "City of Mithila Culture", "मिथिला संस्कृति", 26.7271, 85.9406, "26°43'37\" N / 85°56'26\" E")
    )

    fun findPlace(id: String): NepalPlace {
        return PLACES.find { it.id == id } ?: PLACES[0]
    }
}
