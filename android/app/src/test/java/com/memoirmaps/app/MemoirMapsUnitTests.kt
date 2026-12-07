package com.memoirmaps.app

import com.memoirmaps.app.data.BikramSambat
import com.memoirmaps.app.data.NepalLocations
import com.memoirmaps.app.data.PosterConfig
import com.memoirmaps.app.engine.MapStyleEngine
import org.junit.Assert.assertEquals
import org.junit.Assert.assertNotNull
import org.junit.Assert.assertTrue
import org.junit.Test

class MemoirMapsUnitTests {

    @Test
    fun posterConfig_priceCalculation_includesSizeAndFrame() {
        val a4Oak = PosterConfig(sizeId = "a4", frameId = "oak_wood")
        assertEquals(2600, a4Oak.calculatePriceNpr())

        val a3Black = PosterConfig(sizeId = "a3", frameId = "matte_black")
        assertEquals(3000, a3Black.calculatePriceNpr())

        val largeUnframed = PosterConfig(sizeId = "50x70", frameId = "none")
        assertEquals(3400, largeUnframed.calculatePriceNpr())
    }

    @Test
    fun posterConfig_sizeAndFrameMetadata_updatesAspectScaleAndLabels() {
        val a4 = PosterConfig(sizeId = "a4", frameId = "none")
        val a3 = PosterConfig(sizeId = "a3", frameId = "oak_wood")
        val medium = PosterConfig(sizeId = "30x40", frameId = "matte_black")
        val hero = PosterConfig(sizeId = "50x70", frameId = "pure_white")

        assertEquals(0.75f, medium.aspectRatio(), 0.001f)
        assertEquals(50f / 70f, hero.aspectRatio(), 0.001f)
        assertTrue(a4.previewScaleFactor() < a3.previewScaleFactor())
        assertTrue(a3.previewScaleFactor() < medium.previewScaleFactor())
        assertTrue(medium.previewScaleFactor() < hero.previewScaleFactor())

        assertEquals("A4 (21 × 29.7 cm) · Print Only", a4.summaryLine())
        assertEquals("A3 (29.7 × 42 cm) · Oak Wood", a3.summaryLine())
        assertEquals("30×40 cm (30 × 40 cm) · Matte Black", medium.summaryLine())
        assertEquals("50×70 cm (50 × 70 cm) · Pure White", hero.summaryLine())
    }

    @Test
    fun bikramSambat_formatsDevanagariAndEnglishCorrectly() {
        assertEquals("१५ कात्तिक २०७८", BikramSambat.formatBs(2078, 7, 15, inDevanagari = true))
        assertEquals("15 Kartik 2078", BikramSambat.formatBs(2078, 7, 15, inDevanagari = false))
    }

    @Test
    fun mapStyleEngine_returnsValidPalettesAndFallback() {
        assertEquals(7, MapStyleEngine.PALETTES.size)
        val fallback = MapStyleEngine.getPalette("unknown_style")
        assertEquals("minimal_light", fallback.id)
    }

    @Test
    fun nepalLocations_findsExpectedPlaces() {
        assertTrue(NepalLocations.PLACES.size >= 7)
        val pkr = NepalLocations.findPlace("pokhara")
        assertNotNull(pkr)
        assertEquals("Pokhara", pkr.nameEn)
    }
}
