/**
 * Memoir Maps — Interactive Poster Canvas Engine & Storefront Logic
 */

document.addEventListener("DOMContentLoaded", () => {
    // 1. Palettes Map (10 Brand Styles)
    const PALETTES = {
        minimal_light: {
            bg: "#FDFBF7",
            water: "#DCE6EC",
            roads: "#E5DEC9",
            majorRoads: "#C9BA9B",
            buildings: "#F3EDE2",
            text: "#1F2A44",
            accent: "#B5482F",
            border: "#1F2A44"
        },
        midnight: {
            bg: "#0B1118",
            water: "#162536",
            roads: "#1F2F42",
            majorRoads: "#2F4663",
            buildings: "#131C27",
            text: "#E2E8F0",
            accent: "#06B6D4",
            border: "#2F4663"
        },
        terracotta: {
            bg: "#F8F2EC",
            water: "#D8E3E8",
            roads: "#EAD4C7",
            majorRoads: "#B5482F",
            buildings: "#F2E2D6",
            text: "#1F2A44",
            accent: "#B5482F",
            border: "#B5482F"
        },
        himalayan: {
            bg: "#F0F5F9",
            water: "#C7DDEB",
            roads: "#D4E2ED",
            majorRoads: "#4A90E2",
            buildings: "#E4EDF4",
            text: "#1F2A44",
            accent: "#2563EB",
            border: "#1F2A44"
        },
        sepia: {
            bg: "#EFE8DA",
            water: "#DDD0BD",
            roads: "#D8C9B0",
            majorRoads: "#9E825D",
            buildings: "#E5D9C4",
            text: "#3E2F1C",
            accent: "#8B4513",
            border: "#3E2F1C"
        },
        forest: {
            bg: "#EDF2EE",
            water: "#D1E2D7",
            roads: "#D6E3D8",
            majorRoads: "#3E6B5A",
            buildings: "#E2EBE4",
            text: "#1C332A",
            accent: "#3E6B5A",
            border: "#1C332A"
        },
        mono_ink: {
            bg: "#FFFFFF",
            water: "#EEEEEE",
            roads: "#CCCCCC",
            majorRoads: "#333333",
            buildings: "#F6F6F6",
            text: "#000000",
            accent: "#000000",
            border: "#000000"
        },
        blueprint: {
            bg: "#102A45",
            water: "#0A1D30",
            roads: "#1E4C7A",
            majorRoads: "#52A9E5",
            buildings: "#14375A",
            text: "#FFFFFF",
            accent: "#52A9E5",
            border: "#52A9E5"
        },
        gold_on_black: {
            bg: "#121214",
            water: "#222226",
            roads: "#2E2A20",
            majorRoads: "#D9A441",
            buildings: "#1A1A1E",
            text: "#F7F2E9",
            accent: "#D9A441",
            border: "#D9A441"
        },
        pastel: {
            bg: "#F9F4F6",
            water: "#E2DCE6",
            roads: "#EDDFE5",
            majorRoads: "#C48E98",
            buildings: "#F2E8ED",
            text: "#3A2931",
            accent: "#C48E98",
            border: "#3A2931"
        }
    };

    // 2. State
    const state = {
        locale: "en",
        product: "street_map",
        placeId: "kathmandu",
        locationName: "Kathmandu",
        lat: 27.7172,
        lng: 85.3240,
        style: "minimal_light",
        mask: "rectangle",
        headline: "KATHMANDU",
        subtitle: "Where our story began",
        dateAd: "2021-11-01",
        dateBs: "१५ कात्तिक २०७८",
        calMode: "BS",
        coordinates: '27°43\'02" N / 85°19\'26" E',
        note: "Dedicated to you, forever.",
        size: "a3",
        frame: "oak_wood",
        showMarker: true,
        zoom: 1.0,
        panX: 0,
        panY: 0,
        cart: []
    };

    // 3. Translations Dictionary
    const I18N = {
        en: {
            hero_title: "Your story, mapped.",
            hero_sub: "Turn the places and moments you love into custom museum-quality wall art. Where you met, where you grew up, or the mountain you summited.",
            btn_design_yours: "Design Yours Now →",
            btn_explore: "Explore Nepal Designs",
            editor_title: "Craft Your Memoir in Real Time",
            lbl_product_type: "Poster Type",
            prod_street: "StreetMap",
            prod_star: "StarMap",
            prod_trek: "Trek Route",
            lbl_location: "Location or Landmark",
            lbl_style: "Map Style & Theme",
            lbl_mask: "Poster Shape Mask",
            lbl_texts: "Custom Typography & Headings",
            lbl_size_frame: "Size & Framing Options",
            btn_add_to_cart: "Add to Cart & Order",
            cart_title: "Your Memoir Cart",
            checkout_heading: "Delivery & Payment (Nepal)"
        },
        ne: {
            hero_title: "तपाईंको कथा, नक्सामा।",
            hero_sub: "तपाईंको जीवनका अमूल्य पल र ठाउँहरूलाई सुन्दर वाल-पोस्टरमा सजाउनुहोस्। जहाँ भेट भयो, जहाँ जन्म भयो वा जुन हिमाल चढ्नुभयो।",
            btn_design_yours: "अहिले डिजाइन गर्नुहोस् →",
            btn_explore: "नेपालका डिजाइनहरू हेर्नुहोस्",
            editor_title: "आफ्नो पोस्टर प्रत्यक्ष तयार गर्नुहोस्",
            lbl_product_type: "पोस्टर प्रकार",
            prod_street: "सडक नक्सा",
            prod_star: "तारापुञ्ज (StarMap)",
            prod_trek: "हिमाल पदमार्ग",
            lbl_location: "स्थान वा ऐतिहासिक सम्पदा",
            lbl_style: "रङ र नक्सा शैली",
            lbl_mask: "पोस्टर फ्रेमको आकार",
            lbl_texts: "शीर्षक र मिति मिलाउनुहोस्",
            lbl_size_frame: "साइज र फ्रेम छनोट",
            btn_add_to_cart: "अर्डर गर्नुहोस्",
            cart_title: "तपाईंको सङ्ग्रह",
            checkout_heading: "डेलिभरी र भुक्तानी (नेपाल)"
        }
    };

    // 4. Preloaded Nepal Places
    const PLACES = [
        { id: "kathmandu", nameEn: "Kathmandu", nameNe: "काठमाडौँ", lat: 27.7172, lng: 85.3240, coords: '27°43\'02" N / 85°19\'26" E' },
        { id: "pokhara", nameEn: "Pokhara", nameNe: "पोखरा", lat: 28.2096, lng: 83.9856, coords: '28°12\'34" N / 83°59\'08" E' },
        { id: "everest_ebc", nameEn: "Everest Base Camp", nameNe: "सगरमाथा आधार शिविर", lat: 28.0072, lng: 86.8594, coords: '28°00\'26" N / 86°51\'34" E' },
        { id: "bhaktapur", nameEn: "Bhaktapur", nameNe: "भक्तपुर", lat: 27.6710, lng: 85.4298, coords: '27°40\'15" N / 85°25\'47" E' },
        { id: "lumbini", nameEn: "Lumbini", nameNe: "लुम्बिनी", lat: 27.4839, lng: 83.2760, coords: '27°29\'02" N / 83°16\'34" E' },
        { id: "janakpur", nameEn: "Janakpur", nameNe: "जनकपुर", lat: 26.7271, lng: 85.9406, coords: '26°43\'37" N / 85°56\'26" E' }
    ];

    // 5. Canvas Renderers
    const editorCanvas = document.getElementById("editorCanvas");
    const heroCanvas = document.getElementById("heroPosterCanvas");
    const mockupCanvas = document.getElementById("mockupCanvas");

    function renderPosterToCanvas(canvas, customState) {
        if (!canvas) return;
        const ctx = canvas.getContext("2d");
        const s = customState || state;
        const palette = PALETTES[s.style] || PALETTES.minimal_light;

        const w = canvas.width;
        const h = canvas.height;

        // 1. Clear & Background
        ctx.fillStyle = palette.bg;
        ctx.fillRect(0, 0, w, h);

        // 2. Poster Margin & Inner Border
        const margin = Math.round(w * 0.06);
        const mapW = w - margin * 2;
        const mapH = Math.round(h * 0.68);
        const mapX = margin;
        const mapY = margin;

        ctx.save();

        // 3. Shape Mask Clipping
        if (s.mask === "circle") {
            ctx.beginPath();
            const r = Math.min(mapW, mapH) / 2;
            ctx.arc(mapX + mapW / 2, mapY + mapH / 2, r, 0, Math.PI * 2);
            ctx.clip();
        } else if (s.mask === "heart") {
            ctx.beginPath();
            const cx = mapX + mapW / 2;
            const cy = mapY + mapH / 2 - 20;
            const size = Math.min(mapW, mapH) * 0.45;
            ctx.moveTo(cx, cy + size * 0.4);
            ctx.bezierCurveTo(cx, cy, cx - size, cy - size * 0.6, cx - size, cy);
            ctx.bezierCurveTo(cx - size, cy + size * 0.6, cx, cy + size * 1.1, cx, cy + size * 1.4);
            ctx.bezierCurveTo(cx, cy + size * 1.1, cx + size, cy + size * 0.6, cx + size, cy);
            ctx.bezierCurveTo(cx + size, cy - size * 0.6, cx, cy, cx, cy + size * 0.4);
            ctx.clip();
        } else if (s.mask === "mountain") {
            ctx.beginPath();
            ctx.rect(mapX, mapY, mapW, mapH);
            ctx.clip();
        } else {
            // Rectangle
            ctx.beginPath();
            ctx.rect(mapX, mapY, mapW, mapH);
            ctx.clip();
        }

        // 4. Content Render (StreetMap vs StarMap vs Trek)
        if (s.product === "star_map") {
            renderStarSky(ctx, mapX, mapY, mapW, mapH, palette);
        } else if (s.product === "trek_map") {
            renderTrekElevation(ctx, mapX, mapY, mapW, mapH, palette, s);
        } else {
            renderVectorStreets(ctx, mapX, mapY, mapW, mapH, palette, s);
        }

        // Draw pin/heart marker
        if (s.showMarker && s.product === "street_map") {
            const centerX = mapX + mapW / 2 + s.panX;
            const centerY = mapY + mapH / 2 + s.panY;
            drawHeartMarker(ctx, centerX, centerY, palette.accent);
        }

        ctx.restore();

        // 5. Border Frame around map
        ctx.strokeStyle = palette.border;
        ctx.lineWidth = 1.5;
        if (s.mask === "circle") {
            ctx.beginPath();
            const r = Math.min(mapW, mapH) / 2;
            ctx.arc(mapX + mapW / 2, mapY + mapH / 2, r, 0, Math.PI * 2);
            ctx.stroke();
        } else if (s.mask === "rectangle") {
            ctx.strokeRect(mapX, mapY, mapW, mapH);
        }

        // 6. Typography Section
        const textY = mapY + mapH + 40;
        ctx.textAlign = "center";

        // Headline
        ctx.fillStyle = palette.text;
        ctx.font = `700 ${Math.round(w * 0.052)}px 'Fraunces', 'Noto Serif Devanagari', serif`;
        ctx.letterSpacing = "0.08em";
        ctx.fillText((s.headline || "MEMOIR MAPS").toUpperCase(), w / 2, textY + 24);

        // Subtitle
        ctx.font = `400 ${Math.round(w * 0.026)}px 'Inter', 'Noto Sans Devanagari', sans-serif`;
        ctx.fillStyle = palette.text === "#FFFFFF" || palette.text === "#F7F2E9" ? "#CBD5E1" : "#556477";
        ctx.fillText(s.subtitle || "", w / 2, textY + 60);

        // Divider
        ctx.strokeStyle = palette.accent;
        ctx.lineWidth = 1;
        ctx.beginPath();
        ctx.moveTo(w / 2 - 40, textY + 76);
        ctx.lineTo(w / 2 + 40, textY + 76);
        ctx.stroke();

        // Date Line (BS / AD)
        const dateToShow = s.calMode === "BS" ? s.dateBs : s.dateAd;
        ctx.font = `600 ${Math.round(w * 0.024)}px 'Inter', 'Noto Sans Devanagari', sans-serif`;
        ctx.fillStyle = palette.text;
        ctx.fillText(dateToShow || "", w / 2, textY + 104);

        // Coordinates
        ctx.font = `500 ${Math.round(w * 0.020)}px 'Inter', sans-serif`;
        ctx.fillStyle = palette.text === "#FFFFFF" || palette.text === "#F7F2E9" ? "#94A3B8" : "#718096";
        ctx.fillText(s.coordinates || "", w / 2, textY + 130);

        // Small Brand Stamp
        ctx.font = `400 ${Math.round(w * 0.014)}px 'Inter', sans-serif`;
        ctx.fillStyle = "#A0AEC0";
        ctx.fillText("MEMOIR MAPS · MADE IN NEPAL", w / 2, h - 22);
    }

    // Street Map Vector Simulator
    function renderVectorStreets(ctx, x, y, w, h, pal, s) {
        // Water Background Body
        ctx.fillStyle = pal.water;
        ctx.beginPath();
        ctx.arc(x + w * 0.8 + s.panX, y + h * 0.3 + s.panY, w * 0.35, 0, Math.PI * 2);
        ctx.fill();

        // Secondary River Stream
        ctx.strokeStyle = pal.water;
        ctx.lineWidth = 16 * s.zoom;
        ctx.beginPath();
        ctx.moveTo(x, y + h * 0.7 + s.panY);
        ctx.bezierCurveTo(x + w * 0.4, y + h * 0.6, x + w * 0.6, y + h * 0.8, x + w, y + h * 0.75);
        ctx.stroke();

        // Minor Roads Grid
        ctx.strokeStyle = pal.roads;
        ctx.lineWidth = 2 * s.zoom;
        const step = 28 * s.zoom;
        for (let gx = -100; gx < w + 200; gx += step) {
            ctx.beginPath();
            ctx.moveTo(x + gx + s.panX, y - 50);
            ctx.lineTo(x + gx + s.panX + 60, y + h + 50);
            ctx.stroke();
        }
        for (let gy = -100; gy < h + 200; gy += step * 1.3) {
            ctx.beginPath();
            ctx.moveTo(x - 50, y + gy + s.panY);
            ctx.lineTo(x + w + 50, y + gy + s.panY - 40);
            ctx.stroke();
        }

        // Major Arterial Roads
        ctx.strokeStyle = pal.majorRoads;
        ctx.lineWidth = 5 * s.zoom;

        // Ring Road Loop
        ctx.beginPath();
        ctx.ellipse(x + w / 2 + s.panX, y + h / 2 + s.panY, w * 0.38 * s.zoom, h * 0.34 * s.zoom, 0.2, 0, Math.PI * 2);
        ctx.stroke();

        // Diagonal thoroughfare
        ctx.beginPath();
        ctx.moveTo(x - 20, y + h * 0.2 + s.panY);
        ctx.lineTo(x + w + 20, y + h * 0.8 + s.panY);
        ctx.stroke();

        // Cross thoroughfare
        ctx.beginPath();
        ctx.moveTo(x + w * 0.3 + s.panX, y - 20);
        ctx.lineTo(x + w * 0.7 + s.panX, y + h + 20);
        ctx.stroke();
    }

    // Star Sky Night Simulator
    function renderStarSky(ctx, x, y, w, h, pal) {
        // Night sky deep circular gradient
        const cx = x + w / 2;
        const cy = y + h / 2;
        const r = Math.min(w, h) * 0.46;

        const grad = ctx.createRadialGradient(cx, cy, 10, cx, cy, r);
        grad.addColorStop(0, "#1A2538");
        grad.addColorStop(0.7, "#0D131C");
        grad.addColorStop(1, "#070A0F");

        ctx.fillStyle = grad;
        ctx.beginPath();
        ctx.arc(cx, cy, r, 0, Math.PI * 2);
        ctx.fill();

        // Constellation Lines (Ursa Major / Saptarishi & Orion)
        ctx.strokeStyle = "rgba(217, 164, 65, 0.6)"; // Prayer flag gold line
        ctx.lineWidth = 1.2;

        const stars = [
            { x: cx - 60, y: cy - 70 },
            { x: cx - 20, y: cy - 60 },
            { x: cx + 20, y: cy - 50 },
            { x: cx + 60, y: cy - 40 },
            { x: cx + 80, y: cy - 10 },
            { x: cx + 50, y: cy + 10 },
            { x: cx + 20, y: cy - 10 }
        ];

        ctx.beginPath();
        ctx.moveTo(stars[0].x, stars[0].y);
        for (let i = 1; i < stars.length; i++) {
            ctx.lineTo(stars[i].x, stars[i].y);
        }
        ctx.stroke();

        // Draw star points
        ctx.fillStyle = "#FFF";
        for (let s of stars) {
            ctx.beginPath();
            ctx.arc(s.x, s.y, 2.5, 0, Math.PI * 2);
            ctx.fill();
        }

        // Random Milky Way dust particles
        for (let i = 0; i < 280; i++) {
            const angle = Math.random() * Math.PI * 2;
            const dist = Math.sqrt(Math.random()) * r * 0.95;
            const px = cx + Math.cos(angle) * dist;
            const py = cy + Math.sin(angle) * dist;
            const sz = Math.random() * 1.5;
            ctx.fillStyle = Math.random() > 0.8 ? "rgba(217, 164, 65, 0.8)" : "rgba(255, 255, 255, 0.7)";
            ctx.fillRect(px, py, sz, sz);
        }

        // Celestial Axis Rings
        ctx.strokeStyle = "rgba(255,255,255,0.15)";
        ctx.lineWidth = 0.8;
        ctx.beginPath();
        ctx.arc(cx, cy, r * 0.7, 0, Math.PI * 2);
        ctx.stroke();
    }

    // Trek Route Elevation Simulator
    function renderTrekElevation(ctx, x, y, w, h, pal, s) {
        // Mountain silhouettes
        ctx.fillStyle = pal.buildings;
        ctx.beginPath();
        ctx.moveTo(x, y + h);
        ctx.lineTo(x + w * 0.2, y + h * 0.3);
        ctx.lineTo(x + w * 0.5, y + h * 0.5);
        ctx.lineTo(x + w * 0.7, y + h * 0.15); // Peak 5,364m
        ctx.lineTo(x + w, y + h * 0.4);
        ctx.lineTo(x + w, y + h);
        ctx.fill();

        // Trek Route Red Dash
        ctx.strokeStyle = "#EF4444";
        ctx.lineWidth = 3;
        ctx.setLineDash([6, 6]);
        ctx.beginPath();
        ctx.moveTo(x + w * 0.1, y + h * 0.85);
        ctx.lineTo(x + w * 0.35, y + h * 0.65);
        ctx.lineTo(x + w * 0.5, y + h * 0.45);
        ctx.lineTo(x + w * 0.7, y + h * 0.18);
        ctx.stroke();
        ctx.setLineDash([]);

        // Altitude Flags
        ctx.fillStyle = pal.text;
        ctx.font = "bold 12px 'Inter', sans-serif";
        ctx.fillText("5,364m (Kala Patthar)", x + w * 0.7, y + h * 0.12);
    }

    function drawHeartMarker(ctx, x, y, color) {
        ctx.fillStyle = color || "#B5482F";
        ctx.beginPath();
        const s = 12;
        ctx.moveTo(x, y + s / 4);
        ctx.bezierCurveTo(x, y, x - s, y - s / 2, x - s, y);
        ctx.bezierCurveTo(x - s, y + s / 2, x, y + s, x, y + s * 1.3);
        ctx.bezierCurveTo(x, y + s, x + s, y + s / 2, x + s, y);
        ctx.bezierCurveTo(x + s, y - s / 2, x, y, x, y + s / 4);
        ctx.fill();
    }

    // 6. UI Update & Sync Function
    function refreshAllCanvases() {
        renderPosterToCanvas(editorCanvas);
        renderPosterToCanvas(heroCanvas);
        renderPosterToCanvas(mockupCanvas);

        // Update pricing
        let base = 1800;
        if (state.size === "a4") base = 1200;
        else if (state.size === "a3") base = 1800;
        else if (state.size === "30x40") base = 2200;
        else if (state.size === "50x70") base = 3400;

        let framePrice = 0;
        if (state.frame === "oak_wood") framePrice = 1400;
        else if (state.frame === "matte_black" || state.frame === "pure_white") framePrice = 1200;

        const total = base + framePrice;
        const totalFormatted = `NPR ${total.toLocaleString()}`;
        document.getElementById("editorTotalPrice").textContent = totalFormatted;
    }

    // 7. Event Listeners & Interactive Handlers

    // Place selection
    function applyPlace(placeId) {
        const p = PLACES.find(item => item.id === placeId);
        if (!p) return;
        state.placeId = p.id;
        state.locationName = state.locale === "ne" ? p.nameNe : p.nameEn;
        state.lat = p.lat;
        state.lng = p.lng;
        state.coordinates = p.coords;
        state.headline = state.locationName.toUpperCase();
        document.getElementById("inputLocationSearch").value = state.locationName;
        document.getElementById("inputHeadline").value = state.headline;
        document.getElementById("inputCoordinates").value = state.coordinates;
        refreshAllCanvases();
    }
    window.selectPlaceDirect = applyPlace;

    document.querySelectorAll(".tag-pill").forEach(btn => {
        btn.addEventListener("click", () => applyPlace(btn.dataset.place));
    });

    document.querySelectorAll(".inspire-card").forEach(card => {
        card.addEventListener("click", () => {
            applyPlace(card.dataset.place);
            if (card.dataset.style) {
                state.style = card.dataset.style;
                document.querySelectorAll(".style-card").forEach(s => s.classList.remove("active"));
                const activeStyle = document.querySelector(`.style-card[data-style="${card.dataset.style}"]`);
                if (activeStyle) activeStyle.classList.add("active");
            }
            window.location.hash = "#editor";
        });
    });

    // Style Swatches
    document.querySelectorAll(".style-card").forEach(card => {
        card.addEventListener("click", () => {
            document.querySelectorAll(".style-card").forEach(c => c.classList.remove("active"));
            card.classList.add("active");
            state.style = card.dataset.style;
            refreshAllCanvases();
        });
    });

    // Product Mode
    document.querySelectorAll("#productSegmented .segment-btn").forEach(btn => {
        btn.addEventListener("click", () => {
            document.querySelectorAll("#productSegmented .segment-btn").forEach(b => b.classList.remove("active"));
            btn.classList.add("active");
            state.product = btn.dataset.product;
            if (state.product === "star_map") {
                state.headline = "UNDER THESE STARS";
                state.subtitle = "The night our journey began";
            } else if (state.product === "trek_map") {
                state.headline = "EVEREST BASE CAMP";
                state.subtitle = "Summit & Trail Elevation 5,364m";
            } else {
                state.headline = state.locationName.toUpperCase();
                state.subtitle = "Where our story began";
            }
            document.getElementById("inputHeadline").value = state.headline;
            document.getElementById("inputSubtitle").value = state.subtitle;
            refreshAllCanvases();
        });
    });

    // Shape Mask
    document.querySelectorAll("#maskSegmented .segment-btn").forEach(btn => {
        btn.addEventListener("click", () => {
            document.querySelectorAll("#maskSegmented .segment-btn").forEach(b => b.classList.remove("active"));
            btn.classList.add("active");
            state.mask = btn.dataset.mask;
            refreshAllCanvases();
        });
    });

    // Text Inputs
    document.getElementById("inputHeadline").addEventListener("input", e => {
        state.headline = e.target.value;
        refreshAllCanvases();
    });
    document.getElementById("inputSubtitle").addEventListener("input", e => {
        state.subtitle = e.target.value;
        refreshAllCanvases();
    });

    // Calendar & Dual Date
    const inputDateAd = document.getElementById("inputDateAd");
    const inputDateFormatted = document.getElementById("inputDateFormatted");
    const btnCalBs = document.getElementById("btnCalBs");
    const btnCalAd = document.getElementById("btnCalAd");

    function updateDualDate() {
        const adVal = inputDateAd.value;
        if (window.BikramSambat) {
            const bsObj = window.BikramSambat.adToBsApprox(adVal);
            state.dateBs = window.BikramSambat.formatBsDate(bsObj, state.locale);
            state.dateAd = window.BikramSambat.formatAdDate(adVal, state.locale);
            inputDateFormatted.value = state.calMode === "BS" ? state.dateBs : state.dateAd;
        }
        refreshAllCanvases();
    }

    inputDateAd.addEventListener("change", updateDualDate);
    btnCalBs.addEventListener("click", () => {
        state.calMode = "BS";
        btnCalBs.classList.add("active");
        btnCalAd.classList.remove("active");
        updateDualDate();
    });
    btnCalAd.addEventListener("click", () => {
        state.calMode = "AD";
        btnCalAd.classList.add("active");
        btnCalBs.classList.remove("active");
        updateDualDate();
    });

    // Size & Frame pickers
    document.getElementById("selectSize").addEventListener("change", e => {
        state.size = e.target.value;
        refreshAllCanvases();
    });
    document.getElementById("selectFrame").addEventListener("change", e => {
        state.frame = e.target.value;
        // Also update mockup room frame style
        const roomFrame = document.getElementById("roomFrame");
        roomFrame.className = `room-frame frame-${state.frame}`;
        refreshAllCanvases();
    });

    // Room Mockup Frame Pills
    document.querySelectorAll(".frame-pill").forEach(pill => {
        pill.addEventListener("click", () => {
            document.querySelectorAll(".frame-pill").forEach(p => p.classList.remove("active"));
            pill.classList.add("active");
            state.frame = pill.dataset.frame;
            document.getElementById("selectFrame").value = state.frame;
            const roomFrame = document.getElementById("roomFrame");
            roomFrame.className = `room-frame frame-${state.frame}`;
            refreshAllCanvases();
        });
    });

    // Zoom & Pan Actions
    document.getElementById("btnZoomIn").addEventListener("click", () => {
        state.zoom = Math.min(2.5, state.zoom + 0.2);
        refreshAllCanvases();
    });
    document.getElementById("btnZoomOut").addEventListener("click", () => {
        state.zoom = Math.max(0.6, state.zoom - 0.2);
        refreshAllCanvases();
    });
    document.getElementById("btnResetView").addEventListener("click", () => {
        state.zoom = 1.0;
        state.panX = 0;
        state.panY = 0;
        refreshAllCanvases();
    });
    document.getElementById("btnToggleMarker").addEventListener("click", () => {
        state.showMarker = !state.showMarker;
        refreshAllCanvases();
    });

    // Drag / Pan on Editor Canvas
    let isDragging = false;
    let startX = 0;
    let startY = 0;

    editorCanvas.addEventListener("mousedown", e => {
        isDragging = true;
        startX = e.clientX - state.panX;
        startY = e.clientY - state.panY;
    });
    window.addEventListener("mousemove", e => {
        if (!isDragging) return;
        state.panX = e.clientX - startX;
        state.panY = e.clientY - startY;
        refreshAllCanvases();
    });
    window.addEventListener("mouseup", () => {
        isDragging = false;
    });

    // Touch support for mobile
    editorCanvas.addEventListener("touchstart", e => {
        if (e.touches.length === 1) {
            isDragging = true;
            startX = e.touches[0].clientX - state.panX;
            startY = e.touches[0].clientY - state.panY;
        }
    });
    editorCanvas.addEventListener("touchmove", e => {
        if (isDragging && e.touches.length === 1) {
            state.panX = e.touches[0].clientX - startX;
            state.panY = e.touches[0].clientY - startY;
            refreshAllCanvases();
        }
    });
    editorCanvas.addEventListener("touchend", () => {
        isDragging = false;
    });

    // Bilingual Language Switcher
    const langToggleBtn = document.getElementById("langToggle");
    const langEn = document.getElementById("langEn");
    const langNe = document.getElementById("langNe");

    function setLanguage(newLocale) {
        state.locale = newLocale;
        if (newLocale === "ne") {
            langNe.classList.add("active");
            langEn.classList.remove("active");
        } else {
            langEn.classList.add("active");
            langNe.classList.remove("active");
        }

        document.querySelectorAll("[data-i18n]").forEach(el => {
            const key = el.dataset.i18n;
            if (I18N[newLocale] && I18N[newLocale][key]) {
                el.textContent = I18N[newLocale][key];
            }
        });
        updateDualDate();
        refreshAllCanvases();
    }

    langToggleBtn.addEventListener("click", () => {
        setLanguage(state.locale === "en" ? "ne" : "en");
    });

    // Cart & Checkout Logic
    const cartOverlay = document.getElementById("cartOverlay");
    const openCartBtn = document.getElementById("openCartBtn");
    const closeCartBtn = document.getElementById("closeCartBtn");
    const btnAddToCart = document.getElementById("btnAddToCart");
    const cartItemsList = document.getElementById("cartItemsList");
    const checkoutFormSection = document.getElementById("checkoutFormSection");
    const cartCount = document.getElementById("cartCount");
    const orderSuccessModal = document.getElementById("orderSuccessModal");
    const btnCloseSuccessModal = document.getElementById("btnCloseSuccessModal");
    const btnPlaceOrder = document.getElementById("btnPlaceOrder");

    function updateCartUi() {
        cartCount.textContent = state.cart.length;
        if (state.cart.length === 0) {
            cartItemsList.innerHTML = '<div class="empty-cart-state"><p>Your cart is empty. Design your first map poster!</p></div>';
            checkoutFormSection.style.display = "none";
        } else {
            checkoutFormSection.style.display = "flex";
            let html = "";
            let subtotal = 0;
            state.cart.forEach((item, idx) => {
                subtotal += item.price;
                html += `
                    <div class="cart-item-card">
                        <div class="cart-item-info">
                            <h4>${item.headline} (${item.product})</h4>
                            <p>${item.size.toUpperCase()} · ${item.frame.replace("_", " ")}</p>
                            <strong>NPR ${item.price.toLocaleString()}</strong>
                        </div>
                    </div>
                `;
            });
            cartItemsList.innerHTML = html;
            document.getElementById("summarySubtotal").textContent = `NPR ${subtotal.toLocaleString()}`;
            document.getElementById("summaryTotal").textContent = `NPR ${(subtotal + 150).toLocaleString()}`;
        }
    }

    btnAddToCart.addEventListener("click", () => {
        let price = 1800;
        if (state.size === "a4") price = 1200;
        else if (state.size === "30x40") price = 2200;
        else if (state.size === "50x70") price = 3400;
        if (state.frame !== "none") price += 1400;

        state.cart.push({
            headline: state.headline,
            product: state.product,
            size: state.size,
            frame: state.frame,
            price: price
        });
        updateCartUi();
        cartOverlay.classList.add("active");
    });

    openCartBtn.addEventListener("click", () => cartOverlay.classList.add("active"));
    closeCartBtn.addEventListener("click", () => cartOverlay.classList.remove("active"));
    cartOverlay.addEventListener("click", e => {
        if (e.target === cartOverlay) cartOverlay.classList.remove("active");
    });

    btnPlaceOrder.addEventListener("click", () => {
        cartOverlay.classList.remove("active");
        state.cart = [];
        updateCartUi();
        document.getElementById("displayOrderId").textContent = `MM-${Math.floor(10000 + Math.random() * 90000)}`;
        orderSuccessModal.style.display = "flex";
    });

    btnCloseSuccessModal.addEventListener("click", () => {
        orderSuccessModal.style.display = "none";
    });

    // Render initial thumbnails for inspiration gallery
    function renderGalleryThumbs() {
        const ktmCanvas = document.getElementById("thumbKtm");
        const pkrCanvas = document.getElementById("thumbPkr");
        const ebcCanvas = document.getElementById("thumbEbc");
        const lumbiniCanvas = document.getElementById("thumbLumbini");

        renderPosterToCanvas(ktmCanvas, { ...state, headline: "KATHMANDU", style: "terracotta" });
        renderPosterToCanvas(pkrCanvas, { ...state, headline: "POKHARA", style: "minimal_light" });
        renderPosterToCanvas(ebcCanvas, { ...state, headline: "EVEREST BASE CAMP", product: "trek_map", style: "himalayan" });
        renderPosterToCanvas(lumbiniCanvas, { ...state, headline: "LUMBINI", style: "sepia" });
    }

    // Init
    updateDualDate();
    refreshAllCanvases();
    renderGalleryThumbs();
});
