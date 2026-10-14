"""
Build script for Memoir Maps Native Mobile App (Apple Cupertino Design Concept).
"""

import os

BASE_DIR = r"D:\claude_project\memoirmaps"
ANDROID_DIR = os.path.join(BASE_DIR, "android")
APP_DIR = os.path.join(ANDROID_DIR, "app")
SRC_DIR = os.path.join(APP_DIR, "src", "main")
JAVA_DIR = os.path.join(SRC_DIR, "java", "com", "memoirmaps", "app")
RES_DIR = os.path.join(SRC_DIR, "res")

os.makedirs(os.path.join(JAVA_DIR, "data"), exist_ok=True)
os.makedirs(os.path.join(JAVA_DIR, "engine"), exist_ok=True)
os.makedirs(os.path.join(JAVA_DIR, "ui"), exist_ok=True)
os.makedirs(os.path.join(RES_DIR, "drawable"), exist_ok=True)
os.makedirs(os.path.join(RES_DIR, "layout"), exist_ok=True)
os.makedirs(os.path.join(RES_DIR, "values"), exist_ok=True)
os.makedirs(os.path.join(RES_DIR, "values-ne"), exist_ok=True)

# 1. Gradle Project Files
build_gradle_root = """plugins {
    id("com.android.application") version "8.7.2" apply false
    id("org.jetbrains.kotlin.android") version "2.0.21" apply false
}
"""

settings_gradle = """pluginManagement {
    repositories {
        google()
        mavenCentral()
        gradlePluginPortal()
    }
}
dependencyResolutionManagement {
    repositoriesMode.set(RepositoriesMode.FAIL_ON_PROJECT_REPOS)
    repositories {
        google()
        mavenCentral()
    }
}
rootProject.name = "MemoirMaps"
include(":app")
"""

gradle_properties = """org.gradle.jvmargs=-Xmx2048m -Dfile.encoding=UTF-8
android.useAndroidX=true
android.enableJetifier=true
kotlin.code.style=official
"""

app_build_gradle = """plugins {
    id("com.android.application")
    id("org.jetbrains.kotlin.android")
}

android {
    namespace = "com.memoirmaps.app"
    compileSdk = 35

    defaultConfig {
        applicationId = "com.memoirmaps.app"
        minSdk = 26
        targetSdk = 35
        versionCode = 1
        versionName = "1.0.0"

        testInstrumentationRunner = "androidx.test.runner.AndroidJUnitRunner"
        vectorDrawables {
            useSupportLibrary = true
        }
    }

    buildTypes {
        release {
            isMinifyEnabled = true
            proguardFiles(
                getDefaultProguardFile("proguard-android-optimize.txt"),
                "proguard-rules.pro"
            )
        }
        debug {
            applicationIdSuffix = ".debug"
            isDebuggable = true
        }
    }

    compileOptions {
        sourceCompatibility = JavaVersion.VERSION_17
        targetCompatibility = JavaVersion.VERSION_17
    }

    kotlinOptions {
        jvmTarget = "17"
    }

    buildFeatures {
        viewBinding = true
    }
}

dependencies {
    // AndroidX & Material 3 (styled as Apple Cupertino)
    implementation("androidx.core:core-ktx:1.15.0")
    implementation("androidx.appcompat:appcompat:1.7.0")
    implementation("com.google.android.material:material:1.12.0")
    implementation("androidx.constraintlayout:constraintlayout:2.2.0")
    implementation("androidx.cardview:cardview:1.0.0")

    // Lifecycle & Coroutines
    implementation("androidx.lifecycle:lifecycle-runtime-ktx:2.8.7")
    implementation("org.jetbrains.kotlinx:kotlinx-coroutines-android:1.9.0")

    // JSON serialization
    implementation("com.google.code.gson:gson:2.11.0")

    // Testing
    testImplementation("junit:junit:4.13.2")
    androidTestImplementation("androidx.test.ext:junit:1.2.1")
}
"""

proguard_rules = """# Memoir Maps ProGuard / R8 Rules
-keepclassmembers class com.memoirmaps.app.data.** { *; }
-keep class com.memoirmaps.app.data.** { *; }
"""

# Write gradle files
with open(os.path.join(ANDROID_DIR, "build.gradle.kts"), "w", encoding="utf-8") as f:
    f.write(build_gradle_root)
with open(os.path.join(ANDROID_DIR, "settings.gradle.kts"), "w", encoding="utf-8") as f:
    f.write(settings_gradle)
with open(os.path.join(ANDROID_DIR, "gradle.properties"), "w", encoding="utf-8") as f:
    f.write(gradle_properties)
with open(os.path.join(APP_DIR, "build.gradle.kts"), "w", encoding="utf-8") as f:
    f.write(app_build_gradle)
with open(os.path.join(APP_DIR, "proguard-rules.pro"), "w", encoding="utf-8") as f:
    f.write(proguard_rules)
print("Created Android Gradle files")

# 2. Android Manifest
manifest_xml = """<?xml version="1.0" encoding="utf-8"?>
<manifest xmlns:android="http://schemas.android.com/apk/res/android"
    package="com.memoirmaps.app">

    <uses-permission android:name="android.permission.INTERNET" />
    <uses-permission android:name="android.permission.ACCESS_NETWORK_STATE" />
    <uses-permission android:name="android.permission.ACCESS_FINE_LOCATION" />
    <uses-permission android:name="android.permission.ACCESS_COARSE_LOCATION" />

    <application
        android:name=".MemoirApplication"
        android:allowBackup="true"
        android:icon="@drawable/ic_pin_book_logo"
        android:label="@string/app_name"
        android:roundIcon="@drawable/ic_pin_book_logo"
        android:supportsRtl="true"
        android:theme="@style/Theme.MemoirMaps.Cupertino">

        <!-- Main Home Activity -->
        <activity
            android:name=".MainActivity"
            android:exported="true"
            android:launchMode="singleTop">
            <intent-filter>
                <action android:name="android.intent.action.MAIN" />
                <category android:name="android.intent.category.LAUNCHER" />
            </intent-filter>
        </activity>

        <!-- StreetMap Editor Activity -->
        <activity
            android:name=".ui.StreetMapEditorActivity"
            android:exported="false"
            android:screenOrientation="portrait" />

        <!-- StarMap Editor Activity -->
        <activity
            android:name=".ui.StarMapEditorActivity"
            android:exported="false"
            android:screenOrientation="portrait" />

        <!-- Wall Mockup Visualizer Activity -->
        <activity
            android:name=".ui.WallMockupActivity"
            android:exported="false"
            android:screenOrientation="portrait" />

        <!-- Nepal Administrative Checkout Activity -->
        <activity
            android:name=".ui.CheckoutActivity"
            android:exported="false"
            android:screenOrientation="portrait" />

        <!-- Order Success & Tracking Activity -->
        <activity
            android:name=".ui.OrderSuccessActivity"
            android:exported="false"
            android:screenOrientation="portrait" />

    </application>
</manifest>
"""
with open(os.path.join(SRC_DIR, "AndroidManifest.xml"), "w", encoding="utf-8") as f:
    f.write(manifest_xml)
print("Created AndroidManifest.xml")

# 3. Resources: colors.xml, themes.xml, strings.xml, values-ne/strings.xml
colors_xml = """<?xml version="1.0" encoding="utf-8"?>
<resources>
    <!-- Memoir Maps 60-30-10 Color Tokens -->
    <color name="color_paper">#F7F2E9</color>
    <color name="color_white">#FFFFFF</color>
    <color name="color_ink">#1F2A44</color>
    <color name="color_mist">#DCE6EC</color>
    <color name="color_clay">#B5482F</color>
    <color name="color_pine">#3E6B5A</color>
    <color name="color_gold">#D9A441</color>
    <color name="color_charcoal">#2B2B2B</color>
    <color name="color_border">#E5DFD4</color>
    <color name="color_subtext">#64748B</color>

    <!-- Payment Brand Colors -->
    <color name="color_esewa">#60BB46</color>
    <color name="color_khalti">#5C2D91</color>
    <color name="color_fonepay">#E11B22</color>
</resources>
"""

themes_xml = """<?xml version="1.0" encoding="utf-8"?>
<resources>
    <!-- Apple Cupertino Design Concept on Material 3 -->
    <style name="Theme.MemoirMaps.Cupertino" parent="Theme.Material3.Light.NoActionBar">
        <item name="colorPrimary">@color/color_ink</item>
        <item name="colorSecondary">@color/color_clay</item>
        <item name="android:windowBackground">@color/color_paper</item>
        <item name="android:statusBarColor">@color/color_paper</item>
        <item name="android:navigationBarColor">@color/color_paper</item>
        <item name="android:windowLightStatusBar">true</item>
    </style>
</resources>
"""

strings_en = """<?xml version="1.0" encoding="utf-8"?>
<resources>
    <string name="app_name">Memoir Maps</string>
    <string name="tagline">Your story, mapped.</string>
    <string name="nav_editor">Create Poster</string>
    <string name="nav_popular">Popular Places</string>
    <string name="nav_mockup">Wall Visualizer</string>
    
    <!-- Hero & Home -->
    <string name="hero_title">Your story, mapped.</string>
    <string name="hero_sub">Turn the places and moments you cherish into custom museum-quality wall art. Made in Nepal.</string>
    <string name="btn_design_street">Design StreetMap</string>
    <string name="btn_design_star">Design StarMap</string>
    <string name="btn_design_trek">Himalayan Trek Route</string>
    
    <!-- Editor -->
    <string name="lbl_style">Map Style</string>
    <string name="lbl_mask">Shape Mask</string>
    <string name="lbl_headline">Headline</string>
    <string name="lbl_subtitle">Subtitle</string>
    <string name="lbl_calendar_date">Date &amp; Calendar</string>
    <string name="lbl_coordinates">Coordinates</string>
    <string name="lbl_size_frame">Size &amp; Frame</string>
    <string name="btn_preview_wall">Preview on Wall</string>
    <string name="btn_add_to_cart">Add to Cart</string>
    
    <!-- Checkout -->
    <string name="checkout_title">Checkout (Nepal)</string>
    <string name="delivery_address">Delivery Address</string>
    <string name="payment_method">Payment Method</string>
    <string name="btn_confirm_order">Confirm &amp; Place Order</string>
</resources>
"""

strings_ne = """<?xml version="1.0" encoding="utf-8"?>
<resources>
    <string name="app_name">मेमोआर म्यापस</string>
    <string name="tagline">तपाईंको कथा, नक्सामा।</string>
    <string name="nav_editor">पोस्टर बनाउनुहोस्</string>
    <string name="nav_popular">लोकप्रिय स्थानहरू</string>
    <string name="nav_mockup">भित्ते दृश्य</string>
    
    <!-- Hero & Home -->
    <string name="hero_title">तपाईंको कथा, नक्सामा।</string>
    <string name="hero_sub">तपाईंको जीवनका अमूल्य पल र ठाउँहरूलाई सुन्दर वाल-पोस्टरमा सजाउनुहोस्। नेपालमै बनेको।</string>
    <string name="btn_design_street">सडक नक्सा बनाउनुहोस्</string>
    <string name="btn_design_star">तारापुञ्ज (StarMap)</string>
    <string name="btn_design_trek">हिमाल पदमार्ग नक्सा</string>
    
    <!-- Editor -->
    <string name="lbl_style">शैली र रङ</string>
    <string name="lbl_mask">फ्रेम आकार</string>
    <string name="lbl_headline">शीर्षक</string>
    <string name="lbl_subtitle">उपशीर्षक</string>
    <string name="lbl_calendar_date">मिति (बिक्रम संवत् / AD)</string>
    <string name="lbl_coordinates">अक्षांश र देशान्तर</string>
    <string name="lbl_size_frame">साइज र फ्रेम</string>
    <string name="btn_preview_wall">भित्तामा हेर्नुहोस्</string>
    <string name="btn_add_to_cart">अर्डर थप्नुहोस्</string>
    
    <!-- Checkout -->
    <string name="checkout_title">अर्डर र भुक्तानी</string>
    <string name="delivery_address">डेलिभरी ठेगाना</string>
    <string name="payment_method">भुक्तानी माध्यम</string>
    <string name="btn_confirm_order">अर्डर निश्चित गर्नुहोस्</string>
</resources>
"""

with open(os.path.join(RES_DIR, "values", "colors.xml"), "w", encoding="utf-8") as f:
    f.write(colors_xml)
with open(os.path.join(RES_DIR, "values", "themes.xml"), "w", encoding="utf-8") as f:
    f.write(themes_xml)
with open(os.path.join(RES_DIR, "values", "strings.xml"), "w", encoding="utf-8") as f:
    f.write(strings_en)
with open(os.path.join(RES_DIR, "values-ne", "strings.xml"), "w", encoding="utf-8") as f:
    f.write(strings_ne)
print("Created Android resource values & localization")

# 4. Vector Drawables
ic_pin_book_logo = """<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="48dp"
    android:height="48dp"
    android:viewportWidth="48"
    android:viewportHeight="48">
    <!-- Map Pin Shape in Ink Indigo -->
    <path
        android:fillColor="#1F2A44"
        android:pathData="M24,4C14.6,4 7,11.6 7,21C7,33 24,44 24,44C24,44 41,33 41,21C41,11.6 33.4,4 24,4Z" />
    <!-- Open Book Interior in Paper Cream -->
    <path
        android:strokeColor="#F7F2E9"
        android:strokeWidth="2.5"
        android:strokeLineCap="round"
        android:strokeLineJoin="round"
        android:pathData="M24,16V26M24,26C21.8,24.3 18.6,23.9 15.5,24.3V16.3C18.6,16 21.8,16.3 24,18M24,26C26.2,24.3 29.4,23.9 32.5,24.3V16.3C29.4,16 26.2,16.3 24,18" />
</vector>
"""

ic_mountain = """<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="24dp"
    android:height="24dp"
    android:viewportWidth="24"
    android:viewportHeight="24">
    <path
        android:fillColor="#1F2A44"
        android:pathData="M14,6L2,20H22L17,13L14,17L11,13L14,6Z"/>
</vector>
"""

ic_star_cluster = """<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="24dp"
    android:height="24dp"
    android:viewportWidth="24"
    android:viewportHeight="24">
    <path
        android:fillColor="#D9A441"
        android:pathData="M12,2L14.4,7.8L20.6,8.2L15.8,12.4L17.2,18.4L12,15.2L6.8,18.4L8.2,12.4L3.4,8.2L9.6,7.8L12,2Z"/>
</vector>
"""

with open(os.path.join(RES_DIR, "drawable", "ic_pin_book_logo.xml"), "w", encoding="utf-8") as f:
    f.write(ic_pin_book_logo)
with open(os.path.join(RES_DIR, "drawable", "ic_mountain.xml"), "w", encoding="utf-8") as f:
    f.write(ic_mountain)
with open(os.path.join(RES_DIR, "drawable", "ic_star_cluster.xml"), "w", encoding="utf-8") as f:
    f.write(ic_star_cluster)
print("Created Android vector drawables")

# 5. Kotlin Data Models & Engines
app_kt = """package com.memoirmaps.app

import android.app.Application
import android.util.Log

class MemoirApplication : Application() {
    override fun onCreate() {
        super.onCreate()
        Log.i("MemoirMaps", "Memoir Maps application initialized. Brand design system loaded.")
    }
}
"""
with open(os.path.join(JAVA_DIR, "MemoirApplication.kt"), "w", encoding="utf-8") as f:
    f.write(app_kt)

poster_config_kt = """package com.memoirmaps.app.data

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
    var coordinates: String = "27°43'02\\\" N / 85°19'26\\\" E",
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
"""
with open(os.path.join(JAVA_DIR, "data", "PosterConfig.kt"), "w", encoding="utf-8") as f:
    f.write(poster_config_kt)

bikram_sambat_kt = """package com.memoirmaps.app.data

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
"""
with open(os.path.join(JAVA_DIR, "data", "BikramSambat.kt"), "w", encoding="utf-8") as f:
    f.write(bikram_sambat_kt)

nepal_locations_kt = """package com.memoirmaps.app.data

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
        NepalPlace("kathmandu", "Kathmandu", "काठमाडौँ", "The Valley of Temples", "मन्दिरहरूको उपत्यका", 27.7172, 85.3240, "27°43'02\\\" N / 85°19'26\\\" E"),
        NepalPlace("lalitpur", "Lalitpur (Patan)", "ललितपुर", "City of Fine Arts", "ललित कलाको सहर", 27.6710, 85.3216, "27°40'15\\\" N / 85°19'17\\\" E"),
        NepalPlace("bhaktapur", "Bhaktapur", "भक्तपुर", "City of Devotees", "भक्तहरूको सहर", 27.6710, 85.4298, "27°40'15\\\" N / 85°25'47\\\" E"),
        NepalPlace("pokhara", "Pokhara", "पोखरा", "Lakeside Under Annapurna", "फेवाताल र अन्नपूर्ण", 28.2096, 83.9856, "28°12'34\\\" N / 83°59'08\\\" E"),
        NepalPlace("everest_ebc", "Everest Base Camp", "सगरमाथा आधार शिविर", "Khumbu Glacier, 5,364m", "खुम्बु हिमनदी ५,३६४ मि.", 28.0072, 86.8594, "28°00'26\\\" N / 86°51'34\\\" E"),
        NepalPlace("lumbini", "Lumbini", "लुम्बिनी", "Birthplace of Lord Buddha", "भगवान् बुद्धको जन्मस्थल", 27.4839, 83.2760, "27°29'02\\\" N / 83°16'34\\\" E"),
        NepalPlace("janakpur", "Janakpur", "जनकपुर", "City of Mithila Culture", "मिथिला संस्कृति", 26.7271, 85.9406, "26°43'37\\\" N / 85°56'26\\\" E")
    )

    fun findPlace(id: String): NepalPlace {
        return PLACES.find { it.id == id } ?: PLACES[0]
    }
}
"""
with open(os.path.join(JAVA_DIR, "data", "NepalLocations.kt"), "w", encoding="utf-8") as f:
    f.write(nepal_locations_kt)

db_helper_kt = """package com.memoirmaps.app.data

import android.content.ContentValues
import android.content.Context
import android.database.sqlite.SQLiteDatabase
import android.database.sqlite.SQLiteOpenHelper
import com.google.gson.Gson

class MemoirDatabaseHelper(context: Context) : SQLiteOpenHelper(context, "memoir_maps.db", null, 1) {

    private val gson = Gson()

    override fun onCreate(db: SQLiteDatabase) {
        db.execSQL(
            \"\"\"
            CREATE TABLE saved_designs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                headline TEXT,
                product_type TEXT,
                style_id TEXT,
                config_json TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
            \"\"\".trimIndent()
        )
        db.execSQL(
            \"\"\"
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
            \"\"\".trimIndent()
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
"""
with open(os.path.join(JAVA_DIR, "data", "MemoirDatabaseHelper.kt"), "w", encoding="utf-8") as f:
    f.write(db_helper_kt)

map_style_engine_kt = """package com.memoirmaps.app.engine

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
"""
with open(os.path.join(JAVA_DIR, "engine", "MapStyleEngine.kt"), "w", encoding="utf-8") as f:
    f.write(map_style_engine_kt)

poster_canvas_view_kt = """package com.memoirmaps.app.engine

import android.content.Context
import android.graphics.*
import android.util.AttributeSet
import android.view.MotionEvent
import android.view.ScaleGestureDetector
import android.view.View
import com.memoirmaps.app.data.PosterConfig

class PosterCanvasView @JvmOverloads constructor(
    context: Context,
    attrs: AttributeSet? = null,
    defStyleAttr: Int = 0
) : View(context, attrs, defStyleAttr) {

    var config: PosterConfig = PosterConfig()
        set(value) {
            field = value
            invalidate()
        }

    private val paint = Paint(Paint.ANTI_ALIAS_FLAG)
    private val textPaint = Paint(Paint.ANTI_ALIAS_FLAG)
    private val path = Path()

    private var lastTouchX = 0f
    private var lastTouchY = 0f
    private var isDragging = false

    private val scaleDetector = ScaleGestureDetector(context, object : ScaleGestureDetector.SimpleOnScaleGestureListener() {
        override fun onScale(detector: ScaleGestureDetector): Boolean {
            config.zoom = (config.zoom * detector.scaleFactor).coerceIn(0.6f, 3.0f)
            invalidate()
            return true
        }
    })

    override fun onTouchEvent(event: MotionEvent): Boolean {
        scaleDetector.onTouchEvent(event)
        when (event.actionMasked) {
            MotionEvent.ACTION_DOWN -> {
                lastTouchX = event.x
                lastTouchY = event.y
                isDragging = true
            }
            MotionEvent.ACTION_MOVE -> {
                if (isDragging && !scaleDetector.isInProgress) {
                    val dx = event.x - lastTouchX
                    val dy = event.y - lastTouchY
                    config.panX += dx
                    config.panY += dy
                    lastTouchX = event.x
                    lastTouchY = event.y
                    invalidate()
                }
            }
            MotionEvent.ACTION_UP, MotionEvent.ACTION_CANCEL -> {
                isDragging = false
            }
        }
        return true
    }

    override fun onDraw(canvas: Canvas) {
        super.onDraw(canvas)
        val w = width.toFloat()
        val h = height.toFloat()
        val palette = MapStyleEngine.getPalette(config.styleId)

        // 1. Background Fill
        canvas.drawColor(palette.bg)

        // 2. Margins
        val margin = w * 0.06f
        val mapW = w - margin * 2
        val mapH = h * 0.68f
        val mapX = margin
        val mapY = margin

        canvas.save()

        // 3. Shape Mask Clipping
        path.reset()
        if (config.shapeMask == "circle") {
            val r = Math.min(mapW, mapH) / 2
            path.addCircle(mapX + mapW / 2, mapY + mapH / 2, r, Path.Direction.CW)
            canvas.clipPath(path)
        } else if (config.shapeMask == "heart") {
            val cx = mapX + mapW / 2
            val cy = mapY + mapH / 2 - 10
            val size = Math.min(mapW, mapH) * 0.42f
            path.moveTo(cx, cy + size * 0.4f)
            path.cubicTo(cx, cy, cx - size, cy - size * 0.6f, cx - size, cy)
            path.cubicTo(cx - size, cy + size * 0.6f, cx, cy + size * 1.1f, cx, cy + size * 1.4f)
            path.cubicTo(cx, cy + size * 1.1f, cx + size, cy + size * 0.6f, cx + size, cy)
            path.cubicTo(cx + size, cy - size * 0.6f, cx, cy, cx, cy + size * 0.4f)
            canvas.clipPath(path)
        } else {
            path.addRect(mapX, mapY, mapX + mapW, mapY + mapH, Path.Direction.CW)
            canvas.clipPath(path)
        }

        // 4. Map / Celestial Render
        if (config.productType == "star_map") {
            drawCelestialSky(canvas, mapX, mapY, mapW, mapH, palette)
        } else {
            drawVectorStreets(canvas, mapX, mapY, mapW, mapH, palette)
        }

        canvas.restore()

        // 5. Border
        paint.style = Paint.Style.STROKE
        paint.color = palette.accent
        paint.strokeWidth = 2f
        if (config.shapeMask == "circle") {
            val r = Math.min(mapW, mapH) / 2
            canvas.drawCircle(mapX + mapW / 2, mapY + mapH / 2, r, paint)
        } else {
            canvas.drawRect(mapX, mapY, mapX + mapW, mapY + mapH, paint)
        }

        // 6. Typography
        val textY = mapY + mapH + 30f
        textPaint.textAlign = Paint.Align.CENTER
        textPaint.isFakeBoldText = true
        textPaint.color = palette.text
        textPaint.textSize = w * 0.056f
        canvas.drawText(config.headline.uppercase(), w / 2, textY + 28f, textPaint)

        textPaint.isFakeBoldText = false
        textPaint.textSize = w * 0.028f
        textPaint.color = Color.parseColor("#556477")
        canvas.drawText(config.subtitle, w / 2, textY + 68f, textPaint)

        // Date & Coordinates
        paint.style = Paint.Style.STROKE
        paint.color = palette.accent
        paint.strokeWidth = 1f
        canvas.drawLine(w / 2 - 40, textY + 84f, w / 2 + 40, textY + 84f, paint)

        val dateText = if (config.calendarMode == "BS") config.dateBs else config.dateAd
        textPaint.color = palette.text
        textPaint.textSize = w * 0.024f
        canvas.drawText(dateText, w / 2, textY + 112f, textPaint)

        textPaint.color = Color.parseColor("#718096")
        textPaint.textSize = w * 0.020f
        canvas.drawText(config.coordinates, w / 2, textY + 138f, textPaint)
    }

    private fun drawVectorStreets(canvas: Canvas, x: Float, y: Float, w: Float, h: Float, pal: MapPalette) {
        paint.style = Paint.Style.FILL
        paint.color = pal.water
        canvas.drawCircle(x + w * 0.75f + config.panX, y + h * 0.35f + config.panY, w * 0.32f, paint)

        paint.style = Paint.Style.STROKE
        paint.color = pal.roads
        paint.strokeWidth = 2f * config.zoom
        val step = 32f * config.zoom
        var gx = -100f
        while (gx < w + 200f) {
            canvas.drawLine(x + gx + config.panX, y - 50, x + gx + config.panX + 60, y + h + 50, paint)
            gx += step
        }

        paint.color = pal.majorRoads
        paint.strokeWidth = 5f * config.zoom
        canvas.drawOval(
            RectF(
                x + w * 0.15f + config.panX, y + h * 0.2f + config.panY,
                x + w * 0.85f + config.panX, y + h * 0.8f + config.panY
            ),
            paint
        )
    }

    private fun drawCelestialSky(canvas: Canvas, x: Float, y: Float, w: Float, h: Float, pal: MapPalette) {
        paint.style = Paint.Style.FILL
        paint.color = Color.parseColor("#09101A")
        val cx = x + w / 2
        val cy = y + h / 2
        val r = Math.min(w, h) * 0.45f
        canvas.drawCircle(cx, cy, r, paint)

        paint.color = Color.WHITE
        for (i in 0..120) {
            val ang = Math.random() * Math.PI * 2
            val dist = Math.sqrt(Math.random()) * r * 0.95f
            val px = (cx + Math.cos(ang) * dist).toFloat()
            val py = (cy + Math.sin(ang) * dist).toFloat()
            canvas.drawCircle(px, py, 1.5f, paint)
        }
    }
}
"""
with open(os.path.join(JAVA_DIR, "engine", "PosterCanvasView.kt"), "w", encoding="utf-8") as f:
    f.write(poster_canvas_view_kt)

# 6. Activities: MainActivity, StreetMapEditorActivity, WallMockupActivity, CheckoutActivity, OrderSuccessActivity
main_activity_kt = """package com.memoirmaps.app

import android.content.Intent
import android.os.Bundle
import android.widget.Button
import android.widget.TextView
import androidx.appcompat.app.AppCompatActivity
import com.memoirmaps.app.ui.CheckoutActivity
import com.memoirmaps.app.ui.StreetMapEditorActivity
import com.memoirmaps.app.ui.WallMockupActivity

class MainActivity : AppCompatActivity() {

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_main)

        findViewById<Button>(R.id.btnOpenStreetEditor).setOnClickListener {
            val intent = Intent(this, StreetMapEditorActivity::class.java).apply {
                putExtra("PRODUCT_TYPE", "street_map")
            }
            startActivity(intent)
        }

        findViewById<Button>(R.id.btnOpenStarEditor).setOnClickListener {
            val intent = Intent(this, StreetMapEditorActivity::class.java).apply {
                putExtra("PRODUCT_TYPE", "star_map")
            }
            startActivity(intent)
        }

        findViewById<Button>(R.id.btnOpenWallMockup).setOnClickListener {
            startActivity(Intent(this, WallMockupActivity::class.java))
        }
    }
}
"""
with open(os.path.join(JAVA_DIR, "MainActivity.kt"), "w", encoding="utf-8") as f:
    f.write(main_activity_kt)

street_editor_kt = """package com.memoirmaps.app.ui

import android.content.Intent
import android.os.Bundle
import android.widget.*
import androidx.appcompat.app.AppCompatActivity
import com.memoirmaps.app.R
import com.memoirmaps.app.data.BikramSambat
import com.memoirmaps.app.data.NepalLocations
import com.memoirmaps.app.data.PosterConfig
import com.memoirmaps.app.engine.PosterCanvasView

class StreetMapEditorActivity : AppCompatActivity() {

    private lateinit var posterView: PosterCanvasView
    private lateinit var inputHeadline: EditText
    private lateinit var inputSubtitle: EditText
    private lateinit var tvPrice: TextView
    private var config = PosterConfig()

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_street_map_editor)

        val prodType = intent.getStringExtra("PRODUCT_TYPE") ?: "street_map"
        config.productType = prodType
        if (prodType == "star_map") {
            config.headline = "UNDER THESE STARS"
            config.subtitle = "Where our story began"
        }

        posterView = findViewById(R.id.editorCanvasView)
        inputHeadline = findViewById(R.id.editHeadline)
        inputSubtitle = findViewById(R.id.editSubtitle)
        tvPrice = findViewById(R.id.tvTotalPrice)

        inputHeadline.setText(config.headline)
        inputSubtitle.setText(config.subtitle)
        posterView.config = config

        setupLocationButtons()
        setupStyleButtons()
        setupShapeButtons()
        updatePrice()

        findViewById<Button>(R.id.btnProceedCheckout).setOnClickListener {
            val intent = Intent(this, CheckoutActivity::class.java).apply {
                putExtra("HEADLINE", config.headline)
                putExtra("SUBTITLE", config.subtitle)
                putExtra("STYLE", config.styleId)
                putExtra("PRICE", config.calculatePriceNpr())
            }
            startActivity(intent)
        }

        findViewById<Button>(R.id.btnViewOnWall).setOnClickListener {
            val intent = Intent(this, WallMockupActivity::class.java).apply {
                putExtra("STYLE", config.styleId)
                putExtra("HEADLINE", config.headline)
            }
            startActivity(intent)
        }
    }

    private fun setupLocationButtons() {
        findViewById<Button>(R.id.btnPlaceKtm)?.setOnClickListener { setPlace("kathmandu") }
        findViewById<Button>(R.id.btnPlacePkr)?.setOnClickListener { setPlace("pokhara") }
        findViewById<Button>(R.id.btnPlaceEbc)?.setOnClickListener { setPlace("everest_ebc") }
        findViewById<Button>(R.id.btnPlaceLumbini)?.setOnClickListener { setPlace("lumbini") }
    }

    private fun setPlace(id: String) {
        val place = NepalLocations.findPlace(id)
        config.locationName = place.nameEn
        config.headline = place.nameEn.uppercase()
        config.coordinates = place.coords
        inputHeadline.setText(config.headline)
        posterView.config = config
    }

    private fun setupStyleButtons() {
        findViewById<Button>(R.id.btnStyleMinimal)?.setOnClickListener { config.styleId = "minimal_light"; posterView.config = config }
        findViewById<Button>(R.id.btnStyleTerracotta)?.setOnClickListener { config.styleId = "terracotta"; posterView.config = config }
        findViewById<Button>(R.id.btnStyleHimalayan)?.setOnClickListener { config.styleId = "himalayan"; posterView.config = config }
        findViewById<Button>(R.id.btnStyleMidnight)?.setOnClickListener { config.styleId = "midnight"; posterView.config = config }
    }

    private fun setupShapeButtons() {
        findViewById<Button>(R.id.btnMaskRect)?.setOnClickListener { config.shapeMask = "rectangle"; posterView.config = config }
        findViewById<Button>(R.id.btnMaskCircle)?.setOnClickListener { config.shapeMask = "circle"; posterView.config = config }
        findViewById<Button>(R.id.btnMaskHeart)?.setOnClickListener { config.shapeMask = "heart"; posterView.config = config }
    }

    private fun updatePrice() {
        val price = config.calculatePriceNpr()
        tvPrice.text = "NPR ${String.format("%,d", price)}"
    }
}
"""
with open(os.path.join(JAVA_DIR, "ui", "StreetMapEditorActivity.kt"), "w", encoding="utf-8") as f:
    f.write(street_editor_kt)

star_editor_kt = """package com.memoirmaps.app.ui

import android.os.Bundle
import androidx.appcompat.app.AppCompatActivity
import com.memoirmaps.app.R

class StarMapEditorActivity : AppCompatActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        // Reuses core PosterCanvasView engine in star mode
    }
}
"""
with open(os.path.join(JAVA_DIR, "ui", "StarMapEditorActivity.kt"), "w", encoding="utf-8") as f:
    f.write(star_editor_kt)

wall_mockup_kt = """package com.memoirmaps.app.ui

import android.os.Bundle
import android.widget.Button
import androidx.appcompat.app.AppCompatActivity
import com.memoirmaps.app.R
import com.memoirmaps.app.data.PosterConfig
import com.memoirmaps.app.engine.PosterCanvasView

class WallMockupActivity : AppCompatActivity() {

    private lateinit var mockView: PosterCanvasView
    private var config = PosterConfig()

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_wall_mockup)

        val style = intent.getStringExtra("STYLE") ?: "minimal_light"
        val headline = intent.getStringExtra("HEADLINE") ?: "KATHMANDU"
        config.styleId = style
        config.headline = headline

        mockView = findViewById(R.id.mockupPosterCanvas)
        mockView.config = config

        findViewById<Button>(R.id.btnFrameOak).setOnClickListener {
            config.frameId = "oak_wood"
            mockView.config = config
        }
        findViewById<Button>(R.id.btnFrameBlack).setOnClickListener {
            config.frameId = "matte_black"
            mockView.config = config
        }
        findViewById<Button>(R.id.btnFrameWhite).setOnClickListener {
            config.frameId = "pure_white"
            mockView.config = config
        }
    }
}
"""
with open(os.path.join(JAVA_DIR, "ui", "WallMockupActivity.kt"), "w", encoding="utf-8") as f:
    f.write(wall_mockup_kt)

checkout_activity_kt = """package com.memoirmaps.app.ui

import android.content.Intent
import android.os.Bundle
import android.widget.*
import androidx.appcompat.app.AppCompatActivity
import com.memoirmaps.app.R
import com.memoirmaps.app.data.MemoirDatabaseHelper

class CheckoutActivity : AppCompatActivity() {

    private lateinit var dbHelper: MemoirDatabaseHelper

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_checkout)

        dbHelper = MemoirDatabaseHelper(this)

        val price = intent.getIntExtra("PRICE", 3200)
        val headline = intent.getStringExtra("HEADLINE") ?: "Kathmandu"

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
            val name = editName.text.toString().ifEmpty { "Customer" }
            val phone = editPhone.text.toString().ifEmpty { "9800000000" }
            val address = "${editCity.text}, ${editTole.text}"
            val payMethod = when (radioGroup.checkedRadioButtonId) {
                R.id.rbEsewa -> "eSewa"
                R.id.rbKhalti -> "Khalti"
                R.id.rbFonepay -> "Fonepay"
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
"""
with open(os.path.join(JAVA_DIR, "ui", "CheckoutActivity.kt"), "w", encoding="utf-8") as f:
    f.write(checkout_activity_kt)

order_success_kt = """package com.memoirmaps.app.ui

import android.os.Bundle
import android.widget.Button
import android.widget.TextView
import androidx.appcompat.app.AppCompatActivity
import com.memoirmaps.app.R

class OrderSuccessActivity : AppCompatActivity() {

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_order_success)

        val orderId = intent.getStringExtra("ORDER_ID") ?: "MM-84920"
        val total = intent.getIntExtra("TOTAL", 3350)
        val payMethod = intent.getStringExtra("PAY_METHOD") ?: "eSewa"

        findViewById<TextView>(R.id.tvOrderId).text = orderId
        findViewById<TextView>(R.id.tvOrderDetails).text = "Total: NPR ${String.format("%,d", total)} via $payMethod"

        findViewById<Button>(R.id.btnDone).setOnClickListener {
            finish()
        }
    }
}
"""
with open(os.path.join(JAVA_DIR, "ui", "OrderSuccessActivity.kt"), "w", encoding="utf-8") as f:
    f.write(order_success_kt)
print("Created Kotlin Activities")

# 7. Layout XML Files
layout_main = """<?xml version="1.0" encoding="utf-8"?>
<ScrollView xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:background="@color/color_paper"
    android:padding="20dp">

    <LinearLayout
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:orientation="vertical">

        <ImageView
            android:layout_width="48dp"
            android:layout_height="48dp"
            android:layout_gravity="center_horizontal"
            android:layout_marginTop="20dp"
            android:src="@drawable/ic_pin_book_logo" />

        <TextView
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:layout_gravity="center_horizontal"
            android:layout_marginTop="12dp"
            android:text="@string/app_name"
            android:textColor="@color/color_ink"
            android:textSize="28sp"
            android:textStyle="bold" />

        <TextView
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:layout_gravity="center_horizontal"
            android:layout_marginTop="4dp"
            android:text="@string/tagline"
            android:textColor="@color/color_subtext"
            android:textSize="14sp" />

        <TextView
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:layout_marginTop="32dp"
            android:text="@string/hero_sub"
            android:textColor="@color/color_charcoal"
            android:textSize="15sp"
            android:lineSpacingExtra="4dp" />

        <!-- Actions -->
        <Button
            android:id="@+id/btnOpenStreetEditor"
            android:layout_width="match_parent"
            android:layout_height="56dp"
            android:layout_marginTop="36dp"
            android:backgroundTint="@color/color_ink"
            android:text="@string/btn_design_street"
            android:textColor="@color/color_paper"
            android:textStyle="bold" />

        <Button
            android:id="@+id/btnOpenStarEditor"
            android:layout_width="match_parent"
            android:layout_height="56dp"
            android:layout_marginTop="12dp"
            android:backgroundTint="@color/color_clay"
            android:text="@string/btn_design_star"
            android:textColor="@color/color_white"
            android:textStyle="bold" />

        <Button
            android:id="@+id/btnOpenWallMockup"
            android:layout_width="match_parent"
            android:layout_height="56dp"
            android:layout_marginTop="12dp"
            android:backgroundTint="@color/color_white"
            android:text="@string/nav_mockup"
            android:textColor="@color/color_ink"
            android:textStyle="bold" />

        <TextView
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:layout_gravity="center_horizontal"
            android:layout_marginTop="36dp"
            android:text="🇳🇵 Made in Nepal · 300 DPI Museum Prints"
            android:textColor="@color/color_subtext"
            android:textSize="12sp" />

    </LinearLayout>
</ScrollView>
"""
with open(os.path.join(RES_DIR, "layout", "activity_main.xml"), "w", encoding="utf-8") as f:
    f.write(layout_main)

layout_street_editor = """<?xml version="1.0" encoding="utf-8"?>
<LinearLayout xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:orientation="vertical"
    android:background="@color/color_paper">

    <!-- Top Canvas Viewport -->
    <FrameLayout
        android:layout_width="match_parent"
        android:layout_height="0dp"
        android:layout_weight="1.2"
        android:background="#EDE7DB"
        android:padding="16dp">

        <com.memoirmaps.app.engine.PosterCanvasView
            android:id="@+id/editorCanvasView"
            android:layout_width="match_parent"
            android:layout_height="match_parent"
            android:layout_gravity="center" />
    </FrameLayout>

    <!-- Bottom Controls ScrollView -->
    <ScrollView
        android:layout_width="match_parent"
        android:layout_height="0dp"
        android:layout_weight="1"
        android:padding="16dp">

        <LinearLayout
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:orientation="vertical">

            <!-- Quick Places -->
            <TextView
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:text="Quick Places in Nepal"
                android:textColor="@color/color_ink"
                android:textSize="12sp"
                android:textStyle="bold" />

            <HorizontalScrollView
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:layout_marginTop="6dp">
                <LinearLayout
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:orientation="horizontal">
                    <Button android:id="@+id/btnPlaceKtm" android:layout_width="wrap_content" android:layout_height="36dp" android:text="Kathmandu" android:backgroundTint="@color/color_white" android:textColor="@color/color_ink" android:layout_marginEnd="6dp" />
                    <Button android:id="@+id/btnPlacePkr" android:layout_width="wrap_content" android:layout_height="36dp" android:text="Pokhara" android:backgroundTint="@color/color_white" android:textColor="@color/color_ink" android:layout_marginEnd="6dp" />
                    <Button android:id="@+id/btnPlaceEbc" android:layout_width="wrap_content" android:layout_height="36dp" android:text="Everest EBC" android:backgroundTint="@color/color_white" android:textColor="@color/color_ink" android:layout_marginEnd="6dp" />
                    <Button android:id="@+id/btnPlaceLumbini" android:layout_width="wrap_content" android:layout_height="36dp" android:text="Lumbini" android:backgroundTint="@color/color_white" android:textColor="@color/color_ink" />
                </LinearLayout>
            </HorizontalScrollView>

            <!-- Styles -->
            <TextView
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:layout_marginTop="14dp"
                android:text="@string/lbl_style"
                android:textColor="@color/color_ink"
                android:textSize="12sp"
                android:textStyle="bold" />

            <HorizontalScrollView
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:layout_marginTop="6dp">
                <LinearLayout
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:orientation="horizontal">
                    <Button android:id="@+id/btnStyleMinimal" android:layout_width="wrap_content" android:layout_height="36dp" android:text="Minimal Light" android:backgroundTint="@color/color_white" android:textColor="@color/color_ink" android:layout_marginEnd="6dp" />
                    <Button android:id="@+id/btnStyleTerracotta" android:layout_width="wrap_content" android:layout_height="36dp" android:text="Terracotta" android:backgroundTint="@color/color_clay" android:textColor="@color/color_white" android:layout_marginEnd="6dp" />
                    <Button android:id="@+id/btnStyleHimalayan" android:layout_width="wrap_content" android:layout_height="36dp" android:text="Himalayan" android:backgroundTint="#3B82F6" android:textColor="@color/color_white" android:layout_marginEnd="6dp" />
                    <Button android:id="@+id/btnStyleMidnight" android:layout_width="wrap_content" android:layout_height="36dp" android:text="Midnight" android:backgroundTint="#0B1118" android:textColor="@color/color_white" />
                </LinearLayout>
            </HorizontalScrollView>

            <!-- Shape Masks -->
            <TextView
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:layout_marginTop="14dp"
                android:text="@string/lbl_mask"
                android:textColor="@color/color_ink"
                android:textSize="12sp"
                android:textStyle="bold" />

            <LinearLayout
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:layout_marginTop="6dp"
                android:orientation="horizontal">
                <Button android:id="@+id/btnMaskRect" android:layout_width="0dp" android:layout_height="36dp" android:layout_weight="1" android:text="Rectangle" android:backgroundTint="@color/color_white" android:textColor="@color/color_ink" android:layout_marginEnd="4dp" />
                <Button android:id="@+id/btnMaskCircle" android:layout_width="0dp" android:layout_height="36dp" android:layout_weight="1" android:text="Circle" android:backgroundTint="@color/color_white" android:textColor="@color/color_ink" android:layout_marginEnd="4dp" />
                <Button android:id="@+id/btnMaskHeart" android:layout_width="0dp" android:layout_height="36dp" android:layout_weight="1" android:text="Heart" android:backgroundTint="@color/color_white" android:textColor="@color/color_ink" />
            </LinearLayout>

            <!-- Text Customization -->
            <EditText
                android:id="@+id/editHeadline"
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:layout_marginTop="14dp"
                android:hint="@string/lbl_headline"
                android:textColor="@color/color_ink"
                android:background="@color/color_white"
                android:padding="10dp" />

            <EditText
                android:id="@+id/editSubtitle"
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:layout_marginTop="8dp"
                android:hint="@string/lbl_subtitle"
                android:textColor="@color/color_ink"
                android:background="@color/color_white"
                android:padding="10dp" />

            <!-- Purchase & Mockup Bottom Strip -->
            <LinearLayout
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:layout_marginTop="20dp"
                android:gravity="center_vertical"
                android:orientation="horizontal">
                <TextView
                    android:id="@+id/tvTotalPrice"
                    android:layout_width="0dp"
                    android:layout_height="wrap_content"
                    android:layout_weight="1"
                    android:text="NPR 3,200"
                    android:textSize="20sp"
                    android:textStyle="bold"
                    android:textColor="@color/color_ink" />

                <Button
                    android:id="@+id/btnViewOnWall"
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:text="@string/btn_preview_wall"
                    android:backgroundTint="@color/color_white"
                    android:textColor="@color/color_ink"
                    android:layout_marginEnd="8dp" />

                <Button
                    android:id="@+id/btnProceedCheckout"
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:text="@string/btn_add_to_cart"
                    android:backgroundTint="@color/color_ink"
                    android:textColor="@color/color_paper" />
            </LinearLayout>

        </LinearLayout>
    </ScrollView>
</LinearLayout>
"""
with open(os.path.join(RES_DIR, "layout", "activity_street_map_editor.xml"), "w", encoding="utf-8") as f:
    f.write(layout_street_editor)

layout_wall_mockup = """<?xml version="1.0" encoding="utf-8"?>
<LinearLayout xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:orientation="vertical"
    android:background="#DFD5C6">

    <!-- Living Room Frame Viewport -->
    <FrameLayout
        android:layout_width="match_parent"
        android:layout_height="0dp"
        android:layout_weight="1"
        android:padding="32dp">

        <com.memoirmaps.app.engine.PosterCanvasView
            android:id="@+id/mockupPosterCanvas"
            android:layout_width="260dp"
            android:layout_height="360dp"
            android:layout_gravity="center"
            android:elevation="16dp" />
    </FrameLayout>

    <!-- Frame Material Selection Bar -->
    <LinearLayout
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:background="@color/color_white"
        android:padding="20dp"
        android:orientation="vertical">

        <TextView
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:text="Select Frame Material"
            android:textColor="@color/color_ink"
            android:textStyle="bold"
            android:textSize="14sp" />

        <LinearLayout
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:layout_marginTop="10dp"
            android:orientation="horizontal">

            <Button
                android:id="@+id/btnFrameOak"
                android:layout_width="0dp"
                android:layout_height="44dp"
                android:layout_weight="1"
                android:text="🪵 Oak Wood"
                android:backgroundTint="#9D7446"
                android:textColor="@color/color_white"
                android:layout_marginEnd="6dp" />

            <Button
                android:id="@+id/btnFrameBlack"
                android:layout_width="0dp"
                android:layout_height="44dp"
                android:layout_weight="1"
                android:text="⬛ Matte Black"
                android:backgroundTint="#111"
                android:textColor="@color/color_white"
                android:layout_marginEnd="6dp" />

            <Button
                android:id="@+id/btnFrameWhite"
                android:layout_width="0dp"
                android:layout_height="44dp"
                android:layout_weight="1"
                android:text="⬜ Pure White"
                android:backgroundTint="#FAF8F5"
                android:textColor="@color/color_ink" />
        </LinearLayout>
    </LinearLayout>
</LinearLayout>
"""
with open(os.path.join(RES_DIR, "layout", "activity_wall_mockup.xml"), "w", encoding="utf-8") as f:
    f.write(layout_wall_mockup)

layout_checkout = """<?xml version="1.0" encoding="utf-8"?>
<ScrollView xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:background="@color/color_paper"
    android:padding="20dp">

    <LinearLayout
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:orientation="vertical">

        <TextView
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:text="@string/checkout_title"
            android:textColor="@color/color_ink"
            android:textSize="24sp"
            android:textStyle="bold" />

        <TextView
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:layout_marginTop="20dp"
            android:text="@string/delivery_address"
            android:textColor="@color/color_ink"
            android:textStyle="bold" />

        <EditText
            android:id="@+id/editCustomerName"
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:layout_marginTop="8dp"
            android:hint="Full Name (नाम)"
            android:background="@color/color_white"
            android:padding="12dp" />

        <EditText
            android:id="@+id/editCustomerPhone"
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:layout_marginTop="8dp"
            android:hint="Mobile Phone (मोबाइल नम्बर)"
            android:inputType="phone"
            android:background="@color/color_white"
            android:padding="12dp" />

        <EditText
            android:id="@+id/editCity"
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:layout_marginTop="8dp"
            android:hint="City / Municipality (काठमाडौँ / पोखरा)"
            android:background="@color/color_white"
            android:padding="12dp" />

        <EditText
            android:id="@+id/editTole"
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:layout_marginTop="8dp"
            android:hint="Ward, Tole, Landmark (वडा नं., टोल, चोक)"
            android:background="@color/color_white"
            android:padding="12dp" />

        <TextView
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:layout_marginTop="24dp"
            android:text="@string/payment_method"
            android:textColor="@color/color_ink"
            android:textStyle="bold" />

        <RadioGroup
            android:id="@+id/rgPayment"
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:layout_marginTop="8dp">

            <RadioButton
                android:id="@+id/rbEsewa"
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:text="eSewa Mobile Wallet"
                android:textColor="@color/color_ink"
                android:checked="true" />

            <RadioButton
                android:id="@+id/rbKhalti"
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:text="Khalti Digital Wallet"
                android:textColor="@color/color_ink" />

            <RadioButton
                android:id="@+id/rbFonepay"
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:text="Fonepay QR"
                android:textColor="@color/color_ink" />

            <RadioButton
                android:id="@+id/rbCod"
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:text="Cash on Delivery (COD)"
                android:textColor="@color/color_ink" />
        </RadioGroup>

        <!-- Summary -->
        <LinearLayout
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:layout_marginTop="24dp"
            android:background="#EFE8DA"
            android:padding="16dp"
            android:orientation="vertical">

            <LinearLayout
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:orientation="horizontal">
                <TextView android:layout_width="0dp" android:layout_height="wrap_content" android:layout_weight="1" android:text="Subtotal:" />
                <TextView android:id="@+id/tvSubtotal" android:layout_width="wrap_content" android:layout_height="wrap_content" android:text="NPR 3,200" android:textStyle="bold" />
            </LinearLayout>

            <LinearLayout
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:layout_marginTop="6dp"
                android:orientation="horizontal">
                <TextView android:layout_width="0dp" android:layout_height="wrap_content" android:layout_weight="1" android:text="Delivery:" />
                <TextView android:layout_width="wrap_content" android:layout_height="wrap_content" android:text="NPR 150" />
            </LinearLayout>

            <LinearLayout
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:layout_marginTop="12dp"
                android:orientation="horizontal">
                <TextView android:layout_width="0dp" android:layout_height="wrap_content" android:layout_weight="1" android:text="Total (VAT Incl.):" android:textStyle="bold" android:textSize="16sp" />
                <TextView android:id="@+id/tvTotal" android:layout_width="wrap_content" android:layout_height="wrap_content" android:text="NPR 3,350" android:textStyle="bold" android:textSize="18sp" android:textColor="@color/color_ink" />
            </LinearLayout>
        </LinearLayout>

        <Button
            android:id="@+id/btnPlaceOrder"
            android:layout_width="match_parent"
            android:layout_height="56dp"
            android:layout_marginTop="24dp"
            android:backgroundTint="@color/color_ink"
            android:text="@string/btn_confirm_order"
            android:textColor="@color/color_paper"
            android:textStyle="bold" />

    </LinearLayout>
</ScrollView>
"""
with open(os.path.join(RES_DIR, "layout", "activity_checkout.xml"), "w", encoding="utf-8") as f:
    f.write(layout_checkout)

layout_order_success = """<?xml version="1.0" encoding="utf-8"?>
<LinearLayout xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:orientation="vertical"
    android:background="@color/color_paper"
    android:gravity="center"
    android:padding="24dp">

    <TextView
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:text="🎉"
        android:textSize="54sp" />

    <TextView
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:layout_marginTop="16dp"
        android:text="Order Confirmed!"
        android:textColor="@color/color_ink"
        android:textSize="26sp"
        android:textStyle="bold" />

    <TextView
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:layout_marginTop="8dp"
        android:text="Your custom memoir poster has been sent to our Kathmandu print facility."
        android:textColor="@color/color_subtext"
        android:textAlignment="center"
        android:textSize="14sp" />

    <LinearLayout
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:layout_marginTop="24dp"
        android:background="@color/color_white"
        android:padding="16dp"
        android:gravity="center"
        android:orientation="vertical">

        <TextView
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:text="Order Reference:"
            android:textSize="12sp"
            android:textColor="@color/color_subtext" />

        <TextView
            android:id="@+id/tvOrderId"
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:layout_marginTop="4dp"
            android:text="MM-84920"
            android:textSize="22sp"
            android:textStyle="bold"
            android:textColor="@color/color_clay" />

        <TextView
            android:id="@+id/tvOrderDetails"
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:layout_marginTop="4dp"
            android:text="Total: NPR 3,350 via eSewa"
            android:textSize="13sp"
            android:textColor="@color/color_ink" />
    </LinearLayout>

    <Button
        android:id="@+id/btnDone"
        android:layout_width="match_parent"
        android:layout_height="52dp"
        android:layout_marginTop="32dp"
        android:backgroundTint="@color/color_ink"
        android:text="Back to Home"
        android:textColor="@color/color_paper" />
</LinearLayout>
"""
with open(os.path.join(RES_DIR, "layout", "activity_order_success.xml"), "w", encoding="utf-8") as f:
    f.write(layout_order_success)
print("Created Android layouts")

print("All Android files generated successfully!")

