/**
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
