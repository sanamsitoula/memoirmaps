# Memoir Maps — Your story, mapped. (तपाईंको कथा, नक्सामा।)

> **Turn the places and moments you love into museum-grade custom wall art.**  
> Built strictly adhering to the **Memoir Maps Brand Guidelines (Part 9)** and featuring both a **Native Mobile App (Apple Cupertino / HIG Design Concept)** and a **Web Storefront & Canvas Platform**.

---

## 🏔️ Brand Overview & Identity (Part 9 Compliant)

- **Brand Name:** **Memoir Maps** (Two words, capital M and M. Never "MemoirMaps", "Memoir-Maps", or lowercase).
- **Nepali Localization:** **मेमोआर म्यापस**
- **Tagline (Primary):** *"Your story, mapped."*
- **Nepali Tagline:** *"तपाईंको कथा, नक्सामा।"*
- **Mark:** **Pin + Open Book** — The universal geographic pin with a negative-space open book nestled within its head, representing emotional geography and personal biography.

### 🎨 Color Palette (60-30-10 Rule)
| Role | Color Name | Hex Code | Purpose |
|---|---|---|---|
| **60% (Dominant)** | Paper Cream | `#F7F2E9` | Backgrounds, unprinted poster stock, cards |
| **30% (Structure)** | Ink Indigo | `#1F2A44` | Typography, primary outlines, brand mark |
| **10% (Accent)** | Brick Clay | `#B5482F` | Map pins, CTAs, focus rings, badges, trek lines |
| *Secondary* | Himal Mist | `#DCE6EC` | Water bodies, subtle card backgrounds |
| *Secondary* | Pine Forest | `#3E6B5A` | Topo accents, parks, environmental callouts |
| *Accreditation* | Prayer Flag Gold | `#D9A441` | Foil badges, seals (*strictly never used for text on cream*) |

### 🖋️ Editorial Typography Pairing
- **Headings (English):** *Fraunces* (warm editorial serif with soft optical curves)
- **Headings (Nepali):** *Noto Serif Devanagari*
- **Body & Controls (English):** *Inter* (high legibility UI sans-serif)
- **Body & Controls (Nepali):** *Noto Sans Devanagari*
- **Accents & Personal Notes:** *Caveat* / *Kalam* (handwritten dedication notes)

---

## 📱 Native Android Mobile App (`android/`)
**Engineered with the Apple Design Concept (Cupertino / HIG):**
- **Theme:** `Theme.MemoirMaps.Cupertino` with frosted glass headers, grouped cards, rounded corners (16–24dp), and subtle drop shadows.
- **Large Editorial Titles:** Collapsible iOS-style hero headers in Fraunces serif.
- **Segmented Controls:** Smooth toggles for StreetMap vs. StarMap, calendar systems (BS vs. AD), and frame materials.
- **Touch Gesture Canvas (`PosterCanvasView.kt`):**
  - Smooth two-finger pinch-to-zoom (`ScaleGestureDetector`)
  - Fluid drag panning (`MotionEvent.ACTION_MOVE`)
  - Multi-shape mask clipping: Clean Rectangle, Circular Pinhole, and Romantic Heart
  - Dynamic street grid, water bodies, highways, and celestial night sky rendering
  - Real-time bilingual text and coordinate typesetting
- **Wall Mockup Visualizer (`WallMockupActivity.kt`):**
  - Interactive living room, bedroom, and study environments
  - Dynamic frame textures: Oak Wood, Teak, Matte Black Aluminum, Crisp White, Natural Pine
  - Size switching: A4 (8.3×11.7"), A3 (11.7×16.5"), A2 (16.5×23.4"), 50×70cm
- **Nepal Administrative Checkout (`CheckoutActivity.kt`):**
  - Dropdown hierarchy: Province (1 to 7) → District (77 districts) → Municipality → Ward → Tole
  - Direct local payment integrations: **eSewa**, **Khalti**, **Fonepay QR**, and **Cash on Delivery (COD)**
  - Local SQLite database persistence (`MemoirDatabaseHelper.kt`) for saved poster designs and completed orders.

### Android Project Structure
```
android/
├── app/
│   ├── build.gradle.kts
│   ├── proguard-rules.pro
│   └── src/main/
│       ├── AndroidManifest.xml
│       ├── java/com/memoirmaps/app/
│       │   ├── MainActivity.kt
│       │   ├── MemoirApplication.kt
│       │   ├── data/
│       │   │   ├── BikramSambat.kt
│       │   │   ├── NepalLocations.kt
│       │   │   ├── PosterConfig.kt
│       │   │   └── MemoirDatabaseHelper.kt
│       │   ├── engine/
│       │   │   ├── MapStyleEngine.kt
│       │   │   └── PosterCanvasView.kt
│       │   └── ui/
│       │       ├── StreetMapEditorActivity.kt
│       │       ├── StarMapEditorActivity.kt
│       │       ├── WallMockupActivity.kt
│       │       ├── CheckoutActivity.kt
│       │       └── OrderSuccessActivity.kt
│       └── res/
│           ├── drawable/
│           │   ├── ic_pin_book_logo.xml
│           │   ├── ic_star_cluster.xml
│           │   └── ic_mountain.xml
│           ├── layout/
│           │   ├── activity_main.xml
│           │   ├── activity_street_map_editor.xml
│           │   ├── activity_wall_mockup.xml
│           │   ├── activity_checkout.xml
│           │   └── activity_order_success.xml
│           ├── values/
│           │   ├── colors.xml
│           │   ├── strings.xml
│           │   └── themes.xml
│           └── values-ne/
│               └── strings.xml
├── build.gradle.kts
├── settings.gradle.kts
└── gradle.properties
```

---

## 🌐 Web Storefront & Interactive Canvas (`web/`)
- **Interactive Live Poster Canvas (`web/script.js`):**
  - Pure HTML5 2D Canvas rendering with 10 curated color schemes (`minimal_light`, `midnight`, `terracotta`, `himalayan`, `sepia`, `forest`, `monochrome`, `slate`, `sage`, `golden_hour`).
  - Real-time map pan, zoom, custom headline, subline, date, and GPS coordinates.
  - Dual Calendar support: **Bikram Sambat (BS 2081)** and **Gregorian (AD)**.
  - Seamless toggle between StreetMap, StarMap (Ursa Major, Orion, Cassiopeia), and Trek Contour modes.
- **Living Wall Visualizer:** Instant in-situ room preview across living rooms, bedrooms, and minimalist workspaces.
- **Inspiration Gallery & Curated Nepal Presets:** Quick 1-click loading for Kathmandu, Pokhara, Everest Base Camp, Lumbini, Janakpur, and Bhaktapur.
- **Bilingual Interface:** Real-time switch between English (EN) and Nepali Devanagari (ने) without page reload.
- **Mobile-First Apple Cupertino UI:** Floating frosted-glass action bars, Cupertino bottom sheets, and responsive checkout drawer.
- **Legal Compliance:** Comprehensive Privacy Policy (`privacy.html`), Terms of Service & Reprint Guarantee (`terms.html`), SEO metadata, `sitemap.xml`, and `robots.txt`.

---

## ⚙️ Core Engines & Shared Data Layer (`core/`)

1. **`core/nepal_places.json`:** Curated dataset of 12 iconic Nepal locations across 7 provinces with dual EN/NE names, geographic coordinates, default zoom levels, and prominent landmarks.
2. **`core/bikram_sambat.js`:** Fast, deterministic Bikram Sambat (BS) ↔ Gregorian (AD) converter with Nepali Devanagari numeral formatter (`१२३...`) and month names.
3. **`core/astronomy_sky.js`:** Night sky constellation projection and celestial coordinate algorithms for accurate star map poster generation.
4. **`core/config_schema.json`:** Universal JSON Schema standardizing `config_json` across mobile, web, and production print servers.

---

## 🚀 How to Run the Project

### 1. Web Storefront
Run any local static HTTP server from the project directory:
```bash
# Using Python
cd D:\claude_project\memoirmaps
python -m http.server 8000

# Open in browser:
# http://localhost:8000/web/index.html
```
Or open `D:\claude_project\memoirmaps\web\index.html` directly in your browser.

### 2. Native Android App
Open the `android/` directory in **Android Studio**:
```bash
# Or build using Gradle CLI (if Android SDK and Java 17+ are installed)
cd D:\claude_project\memoirmaps\android
./gradlew assembleDebug
```
The generated APK will be located at:
`android/app/build/outputs/apk/debug/app-debug.apk`

---

## 📜 License & Open Data Attribution
- Map geometry & cartographic data © [OpenStreetMap](https://www.openstreetmap.org/) contributors under ODbL.
- Brand assets & application design © 2026 Memoir Maps. All rights reserved.
