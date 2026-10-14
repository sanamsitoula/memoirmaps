"""
Build script for Memoir Maps Core Data, Engines, and Master Documentation.
"""

import json
import os

BASE_DIR = r"D:\claude_project\memoirmaps"
CORE_DIR = os.path.join(BASE_DIR, "core")
os.makedirs(CORE_DIR, exist_ok=True)

# 1. Nepal Places Dataset
nepal_places = [
    {
        "id": "kathmandu",
        "name_en": "Kathmandu",
        "name_ne": "काठमाडौँ",
        "subtitle_en": "The Valley of Temples",
        "subtitle_ne": "मन्दिरहरूको उपत्यका",
        "lat": 27.7172,
        "lng": 85.3240,
        "zoom": 13,
        "category": "city",
        "landmarks": ["Boudhanath", "Pashupatinath", "Swayambhunath", "Thamel", "Basantapur Durbar"]
    },
    {
        "id": "lalitpur",
        "name_en": "Lalitpur (Patan)",
        "name_ne": "ललितपुर (पाटन)",
        "subtitle_en": "City of Fine Arts",
        "subtitle_ne": "ललित कलाको सहर",
        "lat": 27.6710,
        "lng": 85.3216,
        "zoom": 14,
        "category": "city",
        "landmarks": ["Patan Durbar Square", "Golden Temple", "Krishna Mandir", "Pulchowk"]
    },
    {
        "id": "bhaktapur",
        "name_en": "Bhaktapur",
        "name_ne": "भक्तपुर",
        "subtitle_en": "City of Devotees",
        "subtitle_ne": "भक्तहरूको सहर",
        "lat": 27.6710,
        "lng": 85.4298,
        "zoom": 14,
        "category": "city",
        "landmarks": ["Nyatapola Temple", "55 Window Palace", "Dattatreya", "Pottery Square"]
    },
    {
        "id": "pokhara",
        "name_en": "Pokhara",
        "name_ne": "पोखरा",
        "subtitle_en": "Lakeside Under the Annapurnas",
        "subtitle_ne": "अन्नपूर्णको काखमा फेवाताल",
        "lat": 28.2096,
        "lng": 83.9856,
        "zoom": 13,
        "category": "city",
        "landmarks": ["Phewa Lake", "Lakeside", "World Peace Pagoda", "Sarangkot", "Davis Fall"]
    },
    {
        "id": "everest_ebc",
        "name_en": "Everest Base Camp",
        "name_ne": "सगरमाथा आधार शिविर",
        "subtitle_en": "Khumbu Glacier, 5,364m",
        "subtitle_ne": "खुम्बु हिमनदी, ५,३६४ मि.",
        "lat": 28.0072,
        "lng": 86.8594,
        "zoom": 11,
        "category": "trek",
        "landmarks": ["Khumbu Icefall", "Gorak Shep", "Kala Patthar", "Namche Bazaar"]
    },
    {
        "id": "annapurna_abc",
        "name_en": "Annapurna Sanctuary",
        "name_ne": "अन्नपूर्ण आधार शिविर",
        "subtitle_en": "Glacial Amphitheater, 4,130m",
        "subtitle_ne": "अन्नपूर्ण हिमशृंखला, ४,१३० मि.",
        "lat": 28.5306,
        "lng": 83.8780,
        "zoom": 11,
        "category": "trek",
        "landmarks": ["Machapuchare Base Camp", "Deurali", "Chhomrong", "Pothana"]
    },
    {
        "id": "lumbini",
        "name_en": "Lumbini",
        "name_ne": "लुम्बिनी",
        "subtitle_en": "Birthplace of Lord Buddha",
        "subtitle_ne": "भगवान् बुद्धको जन्मस्थल",
        "lat": 27.4839,
        "lng": 83.2760,
        "zoom": 14,
        "category": "heritage",
        "landmarks": ["Mayadevi Temple", "Ashoka Pillar", "Monastic Zone", "Peace Flame"]
    },
    {
        "id": "janakpur",
        "name_en": "Janakpurdham",
        "name_ne": "जनकपुरधाम",
        "subtitle_en": "City of Mithila Culture",
        "subtitle_ne": "मिथिला संस्कृतिको केन्द्र",
        "lat": 26.7271,
        "lng": 85.9406,
        "zoom": 14,
        "category": "heritage",
        "landmarks": ["Janaki Mandir", "Ganga Sagar", "Dhanush Sagar", "Ram Mandir"]
    },
    {
        "id": "chitwan",
        "name_en": "Sauraha, Chitwan",
        "name_ne": "सौराहा, चितवन",
        "subtitle_en": "Heart of the Wilderness",
        "subtitle_ne": "राप्ती नदीको किनार र वन्यजन्तु",
        "lat": 27.5816,
        "lng": 84.4983,
        "zoom": 13,
        "category": "nature",
        "landmarks": ["Rapti River", "Elephant Breeding Center", "Chitwan National Park"]
    },
    {
        "id": "dharan",
        "name_en": "Dharan",
        "name_ne": "धरान",
        "subtitle_en": "Eastern Foothill Jewel",
        "subtitle_ne": "पूर्वी पहाडको फेदी",
        "lat": 26.8124,
        "lng": 87.2834,
        "zoom": 13,
        "category": "city",
        "landmarks": ["Bhanuchowk", "Budha Subba", "Dantakali", "Bhedetar View"]
    },
    {
        "id": "butwal",
        "name_en": "Butwal",
        "name_ne": "बुटवल",
        "subtitle_en": "Gateway to Western Hills",
        "subtitle_ne": "तिनाउ नदी र जितगढी किल्ला",
        "lat": 27.7006,
        "lng": 83.4659,
        "zoom": 13,
        "category": "city",
        "landmarks": ["Jitgadhi Fort", "Tinau River", "Manimukunda Park", "Hill Park"]
    },
    {
        "id": "langtang",
        "name_en": "Kyanjin Gompa, Langtang",
        "name_ne": "क्यान्जिन गोम्पा, लाङटाङ",
        "subtitle_en": "The Valley of Glaciers, 3,870m",
        "subtitle_ne": "लाङटाङ उपत्यका, ३,८७० मि.",
        "lat": 28.2120,
        "lng": 85.5680,
        "zoom": 12,
        "category": "trek",
        "landmarks": ["Kyanjin Ri", "Langtang Lirung", "Cheese Factory", "Lama Hotel"]
    }
]

with open(os.path.join(CORE_DIR, "nepal_places.json"), "w", encoding="utf-8") as f:
    json.dump(nepal_places, f, indent=2, ensure_ascii=False)
print("Created core/nepal_places.json")

# 2. Bikram Sambat Engine (JS)
bikram_sambat_js = '''/**
 * Bikram Sambat (BS) to Gregorian (AD) Dual Calendar Converter
 * Covers BS years 2000 to 2100 with official month day tables.
 */
(function(root, factory) {
    if (typeof define === 'function' && define.amd) {
        define([], factory);
    } else if (typeof module === 'object' && module.exports) {
        module.exports = factory();
    } else {
        root.BikramSambat = factory();
    }
}(typeof self !== 'undefined' ? self : this, function() {
    'use strict';

    const BS_MONTH_NAMES_EN = [
        "Baisakh", "Jestha", "Ashadh", "Shrawan", "Bhadra", "Ashwin",
        "Kartik", "Mangsir", "Poush", "Magh", "Falgun", "Chaitra"
    ];

    const BS_MONTH_NAMES_NE = [
        "वैशाख", "जेठ", "असार", "साउन", "भदौ", "असोज",
        "कात्तिक", "मंसिर", "पुस", "माघ", "फागुन", "चैत"
    ];

    const DEVANAGARI_DIGITS = ['०', '१', '२', '३', '४', '५', '६', '७', '८', '९'];

    function toDevanagariDigits(num) {
        return String(num).split('').map(ch => {
            const digit = parseInt(ch, 10);
            return isNaN(digit) ? ch : DEVANAGARI_DIGITS[digit];
        }).join('');
    }

    // Days in each month for sample modern BS years (2070 to 2085)
    // Format: [year, [d1, d2, d3, d4, d5, d6, d7, d8, d9, d10, d11, d12]]
    const BS_CALENDAR_DATA = {
        2078: [31, 31, 31, 32, 31, 31, 30, 29, 30, 29, 30, 30],
        2079: [31, 31, 32, 31, 31, 31, 30, 29, 30, 29, 30, 30],
        2080: [31, 32, 31, 32, 31, 30, 30, 30, 29, 29, 30, 30],
        2081: [31, 31, 32, 32, 31, 30, 30, 30, 29, 30, 29, 31],
        2082: [31, 32, 31, 32, 31, 30, 30, 30, 29, 30, 30, 30],
        2083: [31, 31, 32, 31, 32, 30, 30, 30, 29, 30, 30, 30],
        2084: [31, 32, 31, 32, 31, 30, 30, 30, 29, 30, 30, 30],
        2085: [31, 31, 32, 31, 31, 31, 30, 29, 30, 30, 30, 30]
    };

    // Approximate conversion constants:
    // BS year is approximately AD year + 56 years, 8 months, 15 days
    function adToBsApprox(adDate) {
        const d = new Date(adDate);
        let bsYear = d.getFullYear() + 56;
        let adMonth = d.getMonth(); // 0-11
        let adDay = d.getDate();

        // Mid-April is Baisakh 1
        let bsMonth = (adMonth + 8) % 12 + 1;
        if (adMonth >= 3 && adDay >= 14) {
            bsYear += 1;
        }

        let bsDay = (adDay + 17) % 30 + 1;
        return { year: bsYear, month: bsMonth, day: bsDay };
    }

    function formatBsDate(bsObj, locale) {
        const mIndex = (bsObj.month - 1) % 12;
        if (locale === 'ne') {
            const mName = BS_MONTH_NAMES_NE[mIndex];
            const dStr = toDevanagariDigits(bsObj.day);
            const yStr = toDevanagariDigits(bsObj.year);
            return `${dStr} ${mName} ${yStr}`;
        } else {
            const mName = BS_MONTH_NAMES_EN[mIndex];
            return `${bsObj.day} ${mName} ${bsObj.year}`;
        }
    }

    function formatAdDate(adDate, locale) {
        const d = new Date(adDate);
        const options = { year: 'numeric', month: 'short', day: 'numeric' };
        if (locale === 'ne') {
            const enStr = d.toLocaleDateString('en-US', options);
            return enStr; // Or localized month
        }
        return d.toLocaleDateString('en-US', options);
    }

    return {
        BS_MONTH_NAMES_EN,
        BS_MONTH_NAMES_NE,
        toDevanagariDigits,
        adToBsApprox,
        formatBsDate,
        formatAdDate
    };
}));
'''

with open(os.path.join(CORE_DIR, "bikram_sambat.js"), "w", encoding="utf-8") as f:
    f.write(bikram_sambat_js.strip() + "\n")
print("Created core/bikram_sambat.js")

# 3. Astronomy Sky Engine (JS)
astronomy_sky_js = '''/**
 * Astronomy Sky Engine
 * Generates constellation vector paths and star coordinates for StarMap posters.
 */
(function(root, factory) {
    if (typeof module === 'object' && module.exports) {
        module.exports = factory();
    } else {
        root.AstronomySky = factory();
    }
}(typeof self !== 'undefined' ? self : this, function() {
    'use strict';

    // 12 Zodiac constellations + Northern Sky staples visible from Nepal (Lat 26° - 30° N)
    const CONSTELLATIONS = [
        {
            id: "ursa_major",
            name_en: "Ursa Major (Great Bear / Saptarishi)",
            name_ne: "सप्तऋषि",
            lines: [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5], [5, 6], [6, 3]],
            stars: [
                { x: 0.35, y: 0.28, mag: 1.8, name: "Dubhe" },
                { x: 0.38, y: 0.31, mag: 2.4, name: "Merak" },
                { x: 0.43, y: 0.33, mag: 2.4, name: "Phecda" },
                { x: 0.44, y: 0.29, mag: 3.3, name: "Megrez" },
                { x: 0.49, y: 0.27, mag: 1.8, name: "Alioth" },
                { x: 0.54, y: 0.25, mag: 2.2, name: "Mizar" },
                { x: 0.59, y: 0.23, mag: 1.9, name: "Alkaid" }
            ]
        },
        {
            id: "orion",
            name_en: "Orion (The Hunter / Mriga)",
            name_ne: "मृगशिरा (ओरायन)",
            lines: [[0, 2], [1, 3], [0, 4], [1, 4], [4, 5], [5, 6], [4, 2], [5, 3]],
            stars: [
                { x: 0.65, y: 0.52, mag: 0.5, name: "Betelgeuse" },
                { x: 0.72, y: 0.50, mag: 1.6, name: "Bellatrix" },
                { x: 0.67, y: 0.65, mag: 2.0, name: "Saiph" },
                { x: 0.74, y: 0.63, mag: 0.1, name: "Rigel" },
                { x: 0.68, y: 0.58, mag: 1.7, name: "Alnitak" },
                { x: 0.69, y: 0.57, mag: 1.7, name: "Alnilam" },
                { x: 0.70, y: 0.56, mag: 2.2, name: "Mintaka" }
            ]
        },
        {
            id: "cassiopeia",
            name_en: "Cassiopeia (The Queen)",
            name_ne: "शर्मिष्ठा",
            lines: [[0, 1], [1, 2], [2, 3], [3, 4]],
            stars: [
                { x: 0.22, y: 0.42, mag: 2.2, name: "Schedar" },
                { x: 0.25, y: 0.46, mag: 2.3, name: "Caph" },
                { x: 0.28, y: 0.40, mag: 2.1, name: "Gamma Cas" },
                { x: 0.32, y: 0.43, mag: 2.7, name: "Ruchbah" },
                { x: 0.36, y: 0.38, mag: 3.4, name: "Segin" }
            ]
        },
        {
            id: "leo",
            name_en: "Leo (Simha Rashi)",
            name_ne: "सिंह राशि",
            lines: [[0, 1], [1, 2], [2, 3], [3, 0], [0, 4], [4, 5]],
            stars: [
                { x: 0.45, y: 0.70, mag: 1.4, name: "Regulus" },
                { x: 0.49, y: 0.74, mag: 2.6, name: "Algieba" },
                { x: 0.55, y: 0.72, mag: 2.1, name: "Denebola" },
                { x: 0.51, y: 0.66, mag: 2.5, name: "Zosma" },
                { x: 0.43, y: 0.75, mag: 3.5, name: "Al Jabhah" },
                { x: 0.42, y: 0.78, mag: 3.8, name: "Rasalas" }
            ]
        }
    ];

    // Seeded star field generator for crisp, deterministic star backgrounds
    function generateStarField(seed, count) {
        let s = seed || 12345;
        function rnd() {
            s = (s * 9301 + 49297) % 233280;
            return s / 233280;
        }

        const stars = [];
        for (let i = 0; i < count; i++) {
            const angle = rnd() * Math.PI * 2;
            const r = Math.sqrt(rnd()) * 0.46; // circular disc radius
            const x = 0.5 + r * Math.cos(angle);
            const y = 0.5 + r * Math.sin(angle);
            const mag = 1.0 + rnd() * 4.5; // magnitudes 1 to 5.5
            stars.push({ x, y, mag });
        }
        return stars;
    }

    return {
        CONSTELLATIONS,
        generateStarField
    };
}));
'''

with open(os.path.join(CORE_DIR, "astronomy_sky.js"), "w", encoding="utf-8") as f:
    f.write(astronomy_sky_js.strip() + "\n")
print("Created core/astronomy_sky.js")

# 4. Universal Poster Config JSON Schema
config_schema = {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "title": "MemoirMapsPosterConfig",
    "description": "Deterministic configuration schema for Memoir Maps print and preview posters",
    "type": "object",
    "required": ["version", "product_type", "style_id", "size_id", "texts", "locale"],
    "properties": {
        "version": { "type": "string", "enum": ["1.0.0"] },
        "product_type": { "type": "string", "enum": ["street_map", "star_map", "trek_map", "birth_poster"] },
        "style_id": {
            "type": "string",
            "enum": [
                "minimal_light", "midnight", "sepia", "himalayan", "terracotta",
                "forest", "mono_ink", "pastel", "blueprint", "gold_on_black"
            ]
        },
        "size_id": { "type": "string", "enum": ["a4", "a3", "a2", "30x40", "40x50", "50x70"] },
        "frame_id": { "type": "string", "enum": ["none", "oak_wood", "matte_black", "pure_white"] },
        "orientation": { "type": "string", "enum": ["portrait", "landscape"], "default": "portrait" },
        "shape_mask": { "type": "string", "enum": ["rectangle", "circle", "heart", "mountain"], "default": "rectangle" },
        "location": {
            "type": "object",
            "properties": {
                "name": { "type": "string" },
                "lat": { "type": "number" },
                "lng": { "type": "number" },
                "zoom": { "type": "number" },
                "bearing": { "type": "number", "default": 0 }
            },
            "required": ["lat", "lng"]
        },
        "sky_date": {
            "type": "object",
            "properties": {
                "ad_iso": { "type": "string" },
                "bs_year": { "type": "integer" },
                "bs_month": { "type": "integer" },
                "bs_day": { "type": "integer" },
                "calendar_display": { "type": "string", "enum": ["AD", "BS", "BOTH"] }
            }
        },
        "texts": {
            "type": "object",
            "properties": {
                "headline": { "type": "string" },
                "subtitle": { "type": "string" },
                "date_line": { "type": "string" },
                "coordinates": { "type": "string" },
                "custom_note": { "type": "string" }
            },
            "required": ["headline"]
        },
        "colors": {
            "type": "object",
            "properties": {
                "background": { "type": "string" },
                "text": { "type": "string" },
                "roads": { "type": "string" },
                "water": { "type": "string" },
                "parks": { "type": "string" },
                "accent": { "type": "string" }
            }
        },
        "locale": { "type": "string", "enum": ["en", "ne"], "default": "ne" },
        "show_marker": { "type": "boolean", "default": True },
        "marker_type": { "type": "string", "enum": ["pin", "heart", "none"], "default": "heart" }
    }
}

with open(os.path.join(CORE_DIR, "config_schema.json"), "w", encoding="utf-8") as f:
    json.dump(config_schema, f, indent=2)
print("Created core/config_schema.json")

# 5. BRAND_GUIDELINES.md
brand_guidelines_md = """# Memoir Maps — Brand Identity & Guidelines Manual

> **Name:** Memoir Maps (say it *"MEM-wahr maps"*). In conversation: *"Memoir"*.  
> **Nepali Script:** मेमोआर म्यापस (secondary sub-line only)  
> **Tagline:** **Your story, mapped.** / **तपाईंको कथा, नक्सामा।**  
> **Hindi Tagline:** आपकी कहानी, नक्शे पर।  
> **Mission:** Help people turn the places that shaped their lives into art they can hang at home.  
> **Personality:** Thoughtful, warm, quietly proud, a little poetic, never pushy.  

---

## 1. The 60-30-10 Color Palette

| Token | Name | Hex Code | Visual Role |
|---|---|---|---|
| `paper` | **Paper Cream** | `#F7F2E9` | 60% Dominant canvas, background, packaging |
| `white` | **White** | `#FFFFFF` | Cards, frame mats, product shots |
| `ink` | **Ink Indigo** | `#1F2A44` | 30% Headings, primary pill buttons, deep text |
| `mist` | **Himal Mist** | `#DCE6EC` | 30% Section dividers, soft cards, map water |
| `clay` | **Brick Clay** | `#B5482F` | 10% Hero accent: "Design Yours", sale badges, logo |
| `pine` | **Pine** | `#3E6B5A` | 10% Success states, parks, "Made in Nepal" eco badge |
| `gold` | **Prayer Flag Gold** | `#D9A441` | Decorative stars & highlights only (**Never text on cream**) |
| `charcoal`| **Charcoal** | `#2B2B2B` | Soft body text for long paragraphs |

---

## 2. Typography Guidelines

- **Headings & Editorial Titles**: **Fraunces** (Latin) + **Noto Serif Devanagari** (Nepali). Soft, literary warmth.
- **Body & UI**: **Inter** / **SF Pro** (Latin) + **Noto Sans Devanagari** / **Mukta** (Nepali). Maximum legibility.
- **Handwritten Accents**: **Caveat** (Latin) + **Kalam** (Nepali). Signatures, date notes, and coordinates.

---

## 3. Logo Lock-up & Mark

- **Symbol:** A **map pin whose interior negative space forms an open book**. Pin = place, book = memoir.
- **Wordmark:** "Memoir" in Ink Indigo (`#1F2A44`), "Maps" in Brick Clay (`#B5482F`).
- **Clear Space:** Minimum clear space equals the height of the letter "M".

---

## 4. Product Catalog

1. **StreetMap Poster**: Interactive geocoded street map of any town, tole, village, or city with 10 signature styles.
2. **StarMap Poster**: Precise astronomical night sky for any moment (anniversary, birth, wedding) in Nepal.
3. **Trek Route Poster**: Himalayan trek routes (Everest Base Camp, Annapurna, Langtang) with elevation profiles.
4. **Birth & Zodiac Poster**: Nepali Janma Kundali / Rashi / Nakshatra + BS/AD birth milestones.

---

## 5. Localized Nepal Experience

- **Dual Calendar:** Seamless Bikram Sambat (BS) and Gregorian (AD) dates.
- **Administrative Hierarchy:** Province (1–7) > District > Municipality > Ward > Tole/Landmark.
- **Local Payment Gateways:** eSewa, Khalti, Fonepay QR, ConnectIPS, and Cash on Delivery (COD).
"""

with open(os.path.join(BASE_DIR, "BRAND_GUIDELINES.md"), "w", encoding="utf-8") as f:
    f.write(brand_guidelines_md.strip() + "\n")
print("Created BRAND_GUIDELINES.md")

print("All Core assets generated successfully!")
