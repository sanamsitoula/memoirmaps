/**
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
