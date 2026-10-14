"""
Build script for Memoir Maps Web Storefront and Interactive Platform.
"""

import os

BASE_DIR = r"D:\claude_project\memoirmaps"
WEB_DIR = os.path.join(BASE_DIR, "web")
os.makedirs(WEB_DIR, exist_ok=True)

# 1. web/index.html
index_html = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Memoir Maps — Your story, mapped. | तपाईंको कथा, नक्सामा।</title>
    <meta name="description" content="Personalised map and star-map wall art made in Nepal. Turn the places and moments you cherish into custom museum-quality prints. Delivery across Nepal & worldwide.">
    
    <!-- OpenGraph & Twitter -->
    <meta property="og:title" content="Memoir Maps — Custom Map & Star-Map Posters">
    <meta property="og:description" content="Turn your special places into personalized wall art. Designed online in minutes, printed locally in Nepal.">
    <meta property="og:type" content="website">
    <meta property="og:image" content="https://memoirmaps.com/assets/og-cover.jpg">
    <meta name="twitter:card" content="summary_large_image">

    <!-- Fonts -->
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Caveat:wght@500;700&family=Fraunces:ital,opsz,wght@0,9..144,400;0,9..144,600;0,9..144,700;1,9..144,400&family=Inter:wght@400;500;600;700&family=Kalam:wght@400;700&family=Noto+Sans+Devanagari:wght@400;500;600;700&family=Noto+Serif+Devanagari:wght@500;700&display=swap" rel="stylesheet">
    
    <link rel="stylesheet" href="styles.css">
</head>
<body class="memoir-theme">
    <!-- Header -->
    <header class="site-header">
        <div class="header-inner">
            <a href="index.html" class="brand-lockup">
                <svg class="brand-logo" width="34" height="34" viewBox="0 0 34 34" fill="none" xmlns="http://www.w3.org/2000/svg">
                    <path d="M17 2C10.3726 2 5 7.37258 5 14C5 22.5 17 32 17 32C17 32 29 22.5 29 14C29 7.37258 23.6274 2 17 2Z" fill="#1F2A44"/>
                    <!-- Open Book negative space inside pin -->
                    <path d="M17 11V18M17 18C15.5 16.8 13.2 16.5 11 16.8V11.2C13.2 11 15.5 11.2 17 12.5M17 18C18.5 16.8 20.8 16.5 23 16.8V11.2C20.8 11 18.5 11.2 17 12.5M17 12.5V11" stroke="#F7F2E9" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
                </svg>
                <div class="brand-text">
                    <span class="brand-name">Memoir <span class="brand-accent">Maps</span></span>
                    <span class="brand-sub">मेमोआर म्यापस</span>
                </div>
            </a>

            <nav class="nav-links">
                <a href="#editor" class="nav-link" data-i18n="nav_editor">Create Poster</a>
                <a href="#inspiration" class="nav-link" data-i18n="nav_places">Popular Places</a>
                <a href="#occasions" class="nav-link" data-i18n="nav_occasions">Occasions</a>
                <a href="#mockup" class="nav-link" data-i18n="nav_mockup">Wall Visualizer</a>
                <a href="#journal" class="nav-link" data-i18n="nav_journal">Journal</a>
            </nav>

            <div class="header-actions">
                <!-- Language Toggle -->
                <button class="lang-toggle-btn" id="langToggle">
                    <span class="lang-opt active" id="langEn">EN</span>
                    <span class="lang-divider">/</span>
                    <span class="lang-opt" id="langNe">ने</span>
                </button>

                <!-- Cart Button -->
                <button class="cart-btn" id="openCartBtn">
                    <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                        <path d="M6 2L3 6v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2V6l-3-4z"></path>
                        <line x1="3" y1="6" x2="21" y2="6"></line>
                        <path d="M16 10a4 4 0 0 1-8 0"></path>
                    </svg>
                    <span class="cart-count" id="cartCount">0</span>
                </button>
            </div>
        </div>
    </header>

    <main>
        <!-- Hero Section -->
        <section class="hero-section">
            <div class="hero-container">
                <div class="hero-content">
                    <div class="hero-badge">
                        <span class="badge-dot"></span>
                        <span data-i18n="hero_badge">Made with craft in Nepal 🇳🇵</span>
                    </div>
                    <h1 class="hero-title" data-i18n="hero_title">
                        Your story, mapped.
                    </h1>
                    <p class="hero-subtitle" data-i18n="hero_sub">
                        Turn the places and moments you love into custom museum-quality wall art. 
                        Where you met, where you grew up, or the mountain you summited.
                    </p>

                    <div class="hero-cta-group">
                        <a href="#editor" class="btn-primary" data-i18n="btn_design_yours">
                            Design Yours Now →
                        </a>
                        <a href="#inspiration" class="btn-secondary" data-i18n="btn_explore">
                            Explore Nepal Designs
                        </a>
                    </div>

                    <div class="hero-stats">
                        <div class="stat-item">
                            <span class="stat-val">300 DPI</span>
                            <span class="stat-lbl" data-i18n="stat_dpi">Museum Art Paper</span>
                        </div>
                        <div class="stat-divider"></div>
                        <div class="stat-item">
                            <span class="stat-val">24-48 hrs</span>
                            <span class="stat-lbl" data-i18n="stat_delivery">Valley Delivery</span>
                        </div>
                        <div class="stat-divider"></div>
                        <div class="stat-item">
                            <span class="stat-val">BS & AD</span>
                            <span class="stat-lbl" data-i18n="stat_calendar">Dual Calendar</span>
                        </div>
                    </div>
                </div>

                <div class="hero-preview">
                    <div class="hero-frame-mockup">
                        <div class="poster-matte">
                            <canvas id="heroPosterCanvas" width="500" height="700"></canvas>
                        </div>
                        <div class="frame-reflection"></div>
                    </div>
                    <div class="floating-story-card">
                        <span class="story-tag">Thamel, Kathmandu</span>
                        <p class="story-quote">"Where our story began. Kartik 15, 2078."</p>
                    </div>
                </div>
            </div>
        </section>

        <!-- Live Poster Editor Studio -->
        <section class="editor-section" id="editor">
            <div class="section-heading">
                <span class="section-kicker" data-i18n="editor_kicker">LIVE DESIGN STUDIO</span>
                <h2 class="section-title" data-i18n="editor_title">Craft Your Memoir in Real Time</h2>
                <p class="section-sub" data-i18n="editor_sub">Pick any place in Nepal or the world, select your map style, and customize coordinates and dates.</p>
            </div>

            <div class="editor-layout">
                <!-- Controls Panel -->
                <div class="editor-controls">
                    <!-- Product Mode Tabs -->
                    <div class="control-group">
                        <label class="control-label" data-i18n="lbl_product_type">Poster Type</label>
                        <div class="segmented-control" id="productSegmented">
                            <button class="segment-btn active" data-product="street_map" data-i18n="prod_street">StreetMap</button>
                            <button class="segment-btn" data-product="star_map" data-i18n="prod_star">StarMap</button>
                            <button class="segment-btn" data-product="trek_map" data-i18n="prod_trek">Trek Route</button>
                        </div>
                    </div>

                    <!-- Place Search / Geocoding -->
                    <div class="control-group" id="locationGroup">
                        <label class="control-label" data-i18n="lbl_location">Location or Landmark</label>
                        <div class="search-input-wrapper">
                            <input type="text" id="inputLocationSearch" class="form-input" placeholder="e.g. Thamel, Pokhara Lakeside, Boudha..." value="Kathmandu, Nepal">
                            <button class="input-action-btn" id="btnUseMyLocation" title="Use My Current Location">📍</button>
                        </div>
                        <div class="quick-locations">
                            <button class="tag-pill" data-place="kathmandu">Kathmandu</button>
                            <button class="tag-pill" data-place="pokhara">Pokhara</button>
                            <button class="tag-place tag-pill" data-place="everest_ebc">Everest Base Camp</button>
                            <button class="tag-pill" data-place="bhaktapur">Bhaktapur</button>
                            <button class="tag-pill" data-place="lumbini">Lumbini</button>
                            <button class="tag-pill" data-place="janakpur">Janakpur</button>
                        </div>
                    </div>

                    <!-- Style Picker (10 Palettes) -->
                    <div class="control-group">
                        <label class="control-label" data-i18n="lbl_style">Map Style & Theme</label>
                        <div class="style-grid" id="styleGrid">
                            <button class="style-card active" data-style="minimal_light">
                                <div class="style-swatch" style="background: #FDFBF7; border: 1px solid #D5CBBB;"></div>
                                <span>Minimal Light</span>
                            </button>
                            <button class="style-card" data-style="midnight">
                                <div class="style-swatch" style="background: #0D131A; border: 1px solid #1F2A44;"></div>
                                <span>Midnight</span>
                            </button>
                            <button class="style-card" data-style="terracotta">
                                <div class="style-swatch" style="background: #F7EFEA; border-top: 4px solid #B5482F;"></div>
                                <span>Terracotta Brick</span>
                            </button>
                            <button class="style-card" data-style="himalayan">
                                <div class="style-swatch" style="background: #EEF4F8; border-top: 4px solid #3B82F6;"></div>
                                <span>Himalayan Peaks</span>
                            </button>
                            <button class="style-card" data-style="sepia">
                                <div class="style-swatch" style="background: #EFE8DA; border: 1px solid #8D734E;"></div>
                                <span>Vintage Sepia</span>
                            </button>
                            <button class="style-card" data-style="forest">
                                <div class="style-swatch" style="background: #EBF2ED; border-top: 4px solid #3E6B5A;"></div>
                                <span>Pine Forest</span>
                            </button>
                            <button class="style-card" data-style="mono_ink">
                                <div class="style-swatch" style="background: #FFFFFF; border: 1px solid #000000;"></div>
                                <span>Monochrome Ink</span>
                            </button>
                            <button class="style-card" data-style="blueprint">
                                <div class="style-swatch" style="background: #153250; border: 1px solid #4AA3DF;"></div>
                                <span>Architect Blueprint</span>
                            </button>
                            <button class="style-card" data-style="gold_on_black">
                                <div class="style-swatch" style="background: #111111; border-top: 4px solid #D9A441;"></div>
                                <span>Gold on Black</span>
                            </button>
                            <button class="style-card" data-style="pastel">
                                <div class="style-swatch" style="background: #F5EEF0; border-top: 4px solid #C48E98;"></div>
                                <span>Pastel Rose</span>
                            </button>
                        </div>
                    </div>

                    <!-- Shape Mask -->
                    <div class="control-group">
                        <label class="control-label" data-i18n="lbl_mask">Poster Shape Mask</label>
                        <div class="segmented-control" id="maskSegmented">
                            <button class="segment-btn active" data-mask="rectangle">Rectangle</button>
                            <button class="segment-btn" data-mask="circle">Circle</button>
                            <button class="segment-btn" data-mask="heart">Heart</button>
                            <button class="segment-btn" data-mask="mountain">Himalaya</button>
                        </div>
                    </div>

                    <!-- Text Customization -->
                    <div class="control-group">
                        <label class="control-label" data-i18n="lbl_texts">Custom Typography & Headings</label>
                        <div class="input-stack">
                            <input type="text" id="inputHeadline" class="form-input" placeholder="Headline (e.g. KATHMANDU)" value="KATHMANDU">
                            <input type="text" id="inputSubtitle" class="form-input" placeholder="Subtitle (e.g. Where our story began)" value="Where our story began">
                            
                            <!-- Dual Calendar Date Row -->
                            <div class="date-row">
                                <input type="date" id="inputDateAd" class="form-input" value="2021-11-01">
                                <div class="calendar-mode-toggle">
                                    <button class="cal-btn active" data-cal="BS" id="btnCalBs">BS (बिक्रम संवत्)</button>
                                    <button class="cal-btn" data-cal="AD" id="btnCalAd">AD</button>
                                </div>
                            </div>
                            <input type="text" id="inputDateFormatted" class="form-input" readonly value="१५ कात्तिक २०७८">

                            <input type="text" id="inputCoordinates" class="form-input" readonly value="27°43'02&quot; N / 85°19'26&quot; E">
                            <textarea id="inputCustomNote" class="form-textarea" rows="2" placeholder="Optional gift message or personal note...">Dedicated to you, forever.</textarea>
                        </div>
                    </div>

                    <!-- Size & Frame -->
                    <div class="control-group">
                        <label class="control-label" data-i18n="lbl_size_frame">Size & Framing Options</label>
                        <div class="size-frame-grid">
                            <select id="selectSize" class="form-select">
                                <option value="a4">A4 (21×30 cm) — NPR 1,200</option>
                                <option value="a3" selected>A3 (30×42 cm) — NPR 1,800</option>
                                <option value="30x40">30×40 cm — NPR 2,200</option>
                                <option value="50x70">50×70 cm (Hero Size) — NPR 3,400</option>
                            </select>

                            <select id="selectFrame" class="form-select">
                                <option value="none">Print Only (In Kraft Tube)</option>
                                <option value="oak_wood" selected>Oak Wood Frame (+ NPR 1,400)</option>
                                <option value="matte_black">Matte Black Frame (+ NPR 1,200)</option>
                                <option value="pure_white">Pure White Frame (+ NPR 1,200)</option>
                            </select>
                        </div>
                    </div>

                    <!-- Price & Add to Cart -->
                    <div class="editor-purchase-box">
                        <div class="price-display">
                            <span class="price-label" data-i18n="lbl_total_price">Total (VAT incl.):</span>
                            <span class="price-amount" id="editorTotalPrice">NPR 3,200</span>
                        </div>
                        <button class="btn-primary full-width" id="btnAddToCart">
                            <span data-i18n="btn_add_to_cart">Add to Cart & Order</span> →
                        </button>
                    </div>
                </div>

                <!-- Live Preview Stage -->
                <div class="editor-stage">
                    <div class="stage-toolbar">
                        <div class="stage-badge">
                            <span class="pulse-dot"></span>
                            <span id="canvasDpiIndicator">300 DPI Guaranteed Vector Quality</span>
                        </div>
                        <div class="stage-actions">
                            <button class="stage-btn" id="btnZoomIn" title="Zoom In">+</button>
                            <button class="stage-btn" id="btnZoomOut" title="Zoom Out">-</button>
                            <button class="stage-btn" id="btnResetView" title="Reset Frame">⟲</button>
                            <button class="stage-btn" id="btnToggleMarker" title="Toggle Landmark Marker">❤️ Pin</button>
                        </div>
                    </div>

                    <div class="poster-canvas-viewport" id="posterViewport">
                        <div class="poster-frame-wrapper" id="posterFrameWrapper">
                            <div class="poster-mat-border">
                                <canvas id="editorCanvas" width="900" height="1260"></canvas>
                            </div>
                        </div>
                    </div>
                    <div class="canvas-help-text">
                        <span>💡 Drag to pan map position · Scroll or pinch to zoom in/out</span>
                    </div>
                </div>
            </div>
        </section>

        <!-- Wall Mockup Visualizer -->
        <section class="mockup-section" id="mockup">
            <div class="section-heading">
                <span class="section-kicker" data-i18n="mockup_kicker">ROOM SIMULATOR</span>
                <h2 class="section-title" data-i18n="mockup_title">See It On Your Wall Before Printing</h2>
                <p class="section-sub" data-i18n="mockup_sub">Preview how your framed memoir poster looks in a warm, natural living space.</p>
            </div>

            <div class="mockup-stage-card">
                <div class="mockup-room-environment" id="roomEnvironment">
                    <!-- Wall & Furniture Background -->
                    <div class="room-wall"></div>
                    <div class="room-artwork" id="roomArtwork">
                        <div class="room-frame frame-oak" id="roomFrame">
                            <canvas id="mockupCanvas" width="300" height="420"></canvas>
                        </div>
                    </div>
                    <div class="room-shelf">
                        <div class="room-object plant">🌿</div>
                        <div class="room-object book">📚</div>
                        <div class="room-object lamp">🪔</div>
                    </div>
                </div>

                <div class="mockup-controls-bar">
                    <div class="frame-selector">
                        <span class="ctrl-sublabel">Select Frame Material:</span>
                        <div class="frame-pills">
                            <button class="frame-pill active" data-frame="oak_wood">🪵 Natural Oak Wood</button>
                            <button class="frame-pill" data-frame="matte_black">⬛ Matte Black</button>
                            <button class="frame-pill" data-frame="pure_white">⬜ Gallery White</button>
                        </div>
                    </div>
                    <a href="#editor" class="btn-secondary" data-i18n="btn_edit_details">Modify Poster Details</a>
                </div>
            </div>
        </section>

        <!-- Popular Nepal Inspiration Gallery -->
        <section class="inspiration-section" id="inspiration">
            <div class="section-heading">
                <span class="section-kicker" data-i18n="gallery_kicker">ICONIC NEPAL POSTERS</span>
                <h2 class="section-title" data-i18n="gallery_title">Popular Designs from the Homeland</h2>
                <p class="section-sub" data-i18n="gallery_sub">Start with one of our hand-crafted favorites and personalize it with your own date and message.</p>
            </div>

            <div class="inspiration-grid">
                <div class="inspire-card" data-place="kathmandu" data-style="terracotta">
                    <div class="inspire-img-wrap">
                        <canvas class="inspire-thumb" id="thumbKtm" width="300" height="420"></canvas>
                    </div>
                    <div class="inspire-info">
                        <h3>Kathmandu (काठमाडौँ)</h3>
                        <p>Terracotta Newari brick palette with Durbar & Thamel streets.</p>
                        <button class="btn-text">Customize this poster →</button>
                    </div>
                </div>

                <div class="inspire-card" data-place="pokhara" data-style="minimal_light">
                    <div class="inspire-img-wrap">
                        <canvas class="inspire-thumb" id="thumbPkr" width="300" height="420"></canvas>
                    </div>
                    <div class="inspire-info">
                        <h3>Pokhara (फेवाताल र पोखरा)</h3>
                        <p>Phewa Lake and Annapurna reflection in Minimal Light.</p>
                        <button class="btn-text">Customize this poster →</button>
                    </div>
                </div>

                <div class="inspire-card" data-place="everest_ebc" data-style="himalayan">
                    <div class="inspire-img-wrap">
                        <canvas class="inspire-thumb" id="thumbEbc" width="300" height="420"></canvas>
                    </div>
                    <div class="inspire-info">
                        <h3>Everest Base Camp (५,३६४ मि.)</h3>
                        <p>Khumbu glacier trail with elevation markers in Himalayan Blue.</p>
                        <button class="btn-text">Customize this poster →</button>
                    </div>
                </div>

                <div class="inspire-card" data-place="lumbini" data-style="sepia">
                    <div class="inspire-img-wrap">
                        <canvas class="inspire-thumb" id="thumbLumbini" width="300" height="420"></canvas>
                    </div>
                    <div class="inspire-info">
                        <h3>Lumbini (शान्तिदीप र मायादेवी)</h3>
                        <p>The Sacred Garden birthplace in timeless Vintage Sepia.</p>
                        <button class="btn-text">Customize this poster →</button>
                    </div>
                </div>
            </div>
        </section>

        <!-- Occasions Showcase -->
        <section class="occasions-section" id="occasions">
            <div class="section-heading">
                <span class="section-kicker" data-i18n="occasions_kicker">CELEBRATE THE MOMENTS</span>
                <h2 class="section-title" data-i18n="occasions_title">Gifts That Mean Everything</h2>
            </div>

            <div class="occasions-grid">
                <div class="occasion-box">
                    <span class="occasion-icon">💍</span>
                    <h3 data-i18n="occ_wedding">Wedding & Anniversary</h3>
                    <p data-i18n="occ_wedding_sub">"Where we met" & "The day we said I do". The ultimate emotional keepsake.</p>
                </div>
                <div class="occasion-box">
                    <span class="occasion-icon">👶</span>
                    <h3 data-i18n="occ_birth">New Baby & Nursery</h3>
                    <p data-i18n="occ_birth_sub">Child's name, Bikram Sambat birth date, weight, and birthplace stars.</p>
                </div>
                <div class="occasion-box">
                    <span class="occasion-icon">🏔️</span>
                    <h3 data-i18n="occ_trek">Trek Completion</h3>
                    <p data-i18n="occ_trek_sub">EBC, Annapurna Circuit, Langtang. Complete with route and highest altitude.</p>
                </div>
                <div class="occasion-box">
                    <span class="occasion-icon">🌏</span>
                    <h3 data-i18n="occ_diaspora">Diaspora Hometown</h3>
                    <p data-i18n="occ_diaspora_sub">Send a piece of home to parents in Nepal or carry your roots to the USA/UK/Australia.</p>
                </div>
            </div>
        </section>

        <!-- The Memoir Journal (SEO & Content) -->
        <section class="journal-section" id="journal">
            <div class="section-heading">
                <span class="section-kicker">THE MEMOIR JOURNAL</span>
                <h2 class="section-title">Stories, Decor Inspiration & Gifting</h2>
            </div>

            <div class="journal-grid">
                <article class="journal-card">
                    <span class="journal-date">12 October 2026</span>
                    <h3>How to Style Map Posters in Modern Nepali Homes</h3>
                    <p>Blending contemporary oak frames with traditional brass decor and Dhaka textile warmth in Kathmandu apartments.</p>
                    <a href="#" class="read-more">Read article →</a>
                </article>
                <article class="journal-card">
                    <span class="journal-date">28 September 2026</span>
                    <h3>The Science of Star Maps: Calculating Nepal's Night Sky</h3>
                    <p>How astronomy engines chart constellations visible from the Himalayas on your anniversary or birth date.</p>
                    <a href="#" class="read-more">Read article →</a>
                </article>
                <article class="journal-card">
                    <span class="journal-date">15 September 2026</span>
                    <h3>Sending Warmth Home: The Diaspora Gift Guide</h3>
                    <p>A step-by-step guide for Nepalis living abroad in the US, UK, Australia, and Gulf to surprise family with local delivery.</p>
                    <a href="#" class="read-more">Read article →</a>
                </article>
            </div>
        </section>
    </main>

    <!-- Cart & Nepal Checkout Drawer -->
    <div class="cart-drawer-overlay" id="cartOverlay">
        <div class="cart-drawer">
            <div class="drawer-header">
                <h3 data-i18n="cart_title">Your Memoir Cart</h3>
                <button class="drawer-close-btn" id="closeCartBtn">✕</button>
            </div>

            <div class="drawer-body" id="cartItemsList">
                <div class="empty-cart-state" id="emptyCartState">
                    <p data-i18n="cart_empty">Your cart is empty. Design your first map poster!</p>
                </div>
            </div>

            <div class="drawer-checkout-form" id="checkoutFormSection" style="display: none;">
                <h4 data-i18n="checkout_heading">Delivery & Payment (Nepal)</h4>
                
                <div class="form-row">
                    <input type="text" id="custName" class="form-input" placeholder="Full Name (नाम)" required>
                    <input type="tel" id="custPhone" class="form-input" placeholder="Phone Number (मोबाइल)" required>
                </div>

                <div class="form-row">
                    <select id="custProvince" class="form-select">
                        <option value="3">Bagmati Province (बागमती प्रदेश)</option>
                        <option value="4">Gandaki Province (गण्डकी प्रदेश)</option>
                        <option value="1">Koshi Province (कोशी प्रदेश)</option>
                        <option value="2">Madhesh Province (मधेश प्रदेश)</option>
                        <option value="5">Lumbini Province (लुम्बिनी प्रदेश)</option>
                        <option value="6">Karnali Province (कर्णाली प्रदेश)</option>
                        <option value="7">Sudurpashchim Province (सुदूरपश्चिम)</option>
                    </select>
                    <input type="text" id="custCity" class="form-input" placeholder="City / Municipality (काठमाडौँ)" value="Kathmandu">
                </div>

                <div class="form-row">
                    <input type="text" id="custTole" class="form-input" placeholder="Ward / Tole / Landmark (उदा. वडा ४, ठमेल)">
                </div>

                <div class="payment-method-group">
                    <label class="control-label" data-i18n="lbl_pay_method">Payment Method</label>
                    <div class="payment-options">
                        <label class="payment-card">
                            <input type="radio" name="payMethod" value="esewa" checked>
                            <span class="pay-label esewa">eSewa Mobile Wallet</span>
                        </label>
                        <label class="payment-card">
                            <input type="radio" name="payMethod" value="khalti">
                            <span class="pay-label khalti">Khalti Digital Wallet</span>
                        </label>
                        <label class="payment-card">
                            <input type="radio" name="payMethod" value="fonepay">
                            <span class="pay-label fonepay">Fonepay QR</span>
                        </label>
                        <label class="payment-card">
                            <input type="radio" name="payMethod" value="cod">
                            <span class="pay-label cod">Cash on Delivery (COD)</span>
                        </label>
                    </div>
                </div>

                <div class="drawer-summary">
                    <div class="summary-line">
                        <span>Subtotal:</span>
                        <span id="summarySubtotal">NPR 0</span>
                    </div>
                    <div class="summary-line">
                        <span>Delivery (Kathmandu Valley):</span>
                        <span id="summaryDelivery">NPR 150</span>
                    </div>
                    <div class="summary-line total">
                        <span>Total (13% VAT Included):</span>
                        <span id="summaryTotal">NPR 0</span>
                    </div>
                </div>

                <button class="btn-primary full-width" id="btnPlaceOrder" data-i18n="btn_confirm_order">
                    Confirm Order & Pay
                </button>
            </div>
        </div>
    </div>

    <!-- Order Success Modal -->
    <div class="modal-overlay" id="orderSuccessModal">
        <div class="modal-card">
            <div class="modal-icon">🎉</div>
            <h2 data-i18n="modal_success_title">Order Placed Successfully!</h2>
            <p id="orderSuccessSub">Your poster is being prepared for museum-grade printing in Kathmandu.</p>
            <div class="order-id-box">
                <span>Order Reference:</span>
                <strong id="displayOrderId">MM-84920</strong>
            </div>
            <p class="modal-note">You will receive an SMS and WhatsApp confirmation with live tracking once dispatched.</p>
            <button class="btn-primary full-width" id="btnCloseSuccessModal">Done & Back to Home</button>
        </div>
    </div>

    <!-- Footer -->
    <footer class="site-footer">
        <div class="footer-container">
            <div class="footer-col brand-col">
                <div class="footer-brand">
                    <span class="brand-name">Memoir <span class="brand-accent">Maps</span></span>
                    <p class="footer-tagline">"Every place has a story. We put yours on the wall."</p>
                </div>
                <p class="footer-desc">
                    Made with pride in Nepal. Museum-quality personalised wall art celebrating the places that shaped our lives.
                </p>
                <div class="footer-badges">
                    <span class="footer-badge">🇳🇵 Made in Nepal</span>
                    <span class="footer-badge">🌱 Eco-Matte Paper</span>
                    <span class="footer-badge">🔒 256-Bit Secure Pay</span>
                </div>
            </div>

            <div class="footer-col">
                <h4>Products</h4>
                <a href="#editor">StreetMap Posters</a>
                <a href="#editor">StarMap Night Sky</a>
                <a href="#editor">Trek Route Maps</a>
                <a href="#editor">Janma Kundali & Birth Art</a>
                <a href="#editor">Handcrafted Wood Frames</a>
            </div>

            <div class="footer-col">
                <h4>Places</h4>
                <a href="#editor" onclick="window.selectPlaceDirect('kathmandu')">Kathmandu Valley</a>
                <a href="#editor" onclick="window.selectPlaceDirect('pokhara')">Pokhara & Phewa</a>
                <a href="#editor" onclick="window.selectPlaceDirect('everest_ebc')">Everest Base Camp</a>
                <a href="#editor" onclick="window.selectPlaceDirect('lumbini')">Lumbini Sacred Garden</a>
                <a href="#editor" onclick="window.selectPlaceDirect('janakpur')">Janakpurdham</a>
            </div>

            <div class="footer-col">
                <h4>Support & Legal</h4>
                <a href="privacy.html">Privacy Policy</a>
                <a href="terms.html">Terms of Service</a>
                <a href="terms.html#refund">Refund & Reprint Policy</a>
                <a href="mailto:hello@memoirmaps.com">hello@memoirmaps.com</a>
                <p class="osm-credit">Map data © OpenStreetMap contributors</p>
            </div>
        </div>

        <div class="footer-bottom">
            <p>© 2026 Memoir Maps. All rights reserved. #YourStoryMapped #MyMemoirMap</p>
        </div>
    </footer>

    <!-- Core Scripts -->
    <script src="../core/nepal_places.json" type="application/json" id="nepalPlacesData"></script>
    <script src="../core/bikram_sambat.js"></script>
    <script src="../core/astronomy_sky.js"></script>
    <script src="script.js"></script>
</body>
</html>
"""

with open(os.path.join(WEB_DIR, "index.html"), "w", encoding="utf-8") as f:
    f.write(index_html.strip() + "\n")
print("Created web/index.html")

# 2. web/styles.css
styles_css = """/* Memoir Maps — Scandinavian-meets-Himalayan Design System */
:root {
    /* 60-30-10 Color Tokens */
    --color-paper: #F7F2E9;       /* 60% Dominant canvas background */
    --color-white: #FFFFFF;       /* Cards & frame mats */
    --color-ink: #1F2A44;         /* 30% Headings, primary pill buttons, deep text */
    --color-mist: #DCE6EC;        /* 30% Dividers, water tint, soft secondary cards */
    --color-clay: #B5482F;        /* 10% Signature Newari brick accent */
    --color-pine: #3E6B5A;        /* 10% Success states & eco badges */
    --color-gold: #D9A441;        /* 10% Decorative stars only */
    --color-charcoal: #2B2B2B;    /* Body text */
    --color-border: #E5DFD4;

    /* Typography */
    --font-heading: 'Fraunces', 'Noto Serif Devanagari', Georgia, serif;
    --font-body: 'Inter', 'Noto Sans Devanagari', -apple-system, sans-serif;
    --font-hand: 'Caveat', 'Kalam', cursive;

    /* Radii & Shadows */
    --radius-sm: 8px;
    --radius-md: 14px;
    --radius-lg: 24px;
    --radius-pill: 9999px;
    --shadow-soft: 0 4px 20px rgba(31, 42, 68, 0.06);
    --shadow-hover: 0 8px 32px rgba(31, 42, 68, 0.12);
    --shadow-frame: 0 16px 48px rgba(31, 42, 68, 0.18);
}

* {
    box-sizing: border-box;
    margin: 0;
    padding: 0;
}

body.memoir-theme {
    background-color: var(--color-paper);
    color: var(--color-charcoal);
    font-family: var(--font-body);
    font-size: 16px;
    line-height: 1.6;
    -webkit-font-smoothing: antialiased;
    overflow-x: hidden;
}

/* Site Header */
.site-header {
    position: sticky;
    top: 0;
    z-index: 1000;
    background: rgba(247, 242, 233, 0.92);
    backdrop-filter: blur(20px);
    -webkit-backdrop-filter: blur(20px);
    border-bottom: 1px solid var(--color-border);
}

.header-inner {
    max-width: 1280px;
    margin: 0 auto;
    padding: 0 24px;
    height: 72px;
    display: flex;
    align-items: center;
    justify-content: space-between;
}

.brand-lockup {
    display: flex;
    align-items: center;
    gap: 12px;
    text-decoration: none;
    color: var(--color-ink);
}

.brand-name {
    font-family: var(--font-heading);
    font-size: 22px;
    font-weight: 700;
    letter-spacing: -0.02em;
    display: block;
    line-height: 1.1;
}

.brand-accent {
    color: var(--color-clay);
}

.brand-sub {
    font-family: 'Noto Sans Devanagari', sans-serif;
    font-size: 11px;
    color: #6C7A89;
    display: block;
}

.nav-links {
    display: flex;
    gap: 28px;
}

.nav-link {
    text-decoration: none;
    color: var(--color-ink);
    font-size: 14px;
    font-weight: 500;
    transition: color 0.2s;
}

.nav-link:hover {
    color: var(--color-clay);
}

.header-actions {
    display: flex;
    align-items: center;
    gap: 16px;
}

.lang-toggle-btn {
    background: var(--color-white);
    border: 1px solid var(--color-border);
    border-radius: var(--radius-pill);
    padding: 6px 14px;
    display: flex;
    align-items: center;
    gap: 6px;
    cursor: pointer;
    font-weight: 600;
    font-size: 13px;
    box-shadow: 0 2px 6px rgba(0,0,0,0.03);
}

.lang-opt.active {
    color: var(--color-clay);
}

.lang-divider {
    color: var(--color-border);
}

.cart-btn {
    position: relative;
    background: var(--color-ink);
    color: var(--color-paper);
    border: none;
    border-radius: var(--radius-pill);
    width: 42px;
    height: 42px;
    display: flex;
    align-items: center;
    justify-content: center;
    cursor: pointer;
    transition: transform 0.2s, background 0.2s;
}

.cart-btn:hover {
    background: #141B2D;
    transform: scale(1.04);
}

.cart-count {
    position: absolute;
    top: -4px;
    right: -4px;
    background: var(--color-clay);
    color: #fff;
    font-size: 11px;
    font-weight: 700;
    border-radius: 50%;
    width: 18px;
    height: 18px;
    display: flex;
    align-items: center;
    justify-content: center;
}

/* Primary & Secondary Buttons */
.btn-primary {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    gap: 8px;
    background: var(--color-ink);
    color: var(--color-paper);
    text-decoration: none;
    padding: 14px 28px;
    border-radius: var(--radius-pill);
    font-weight: 600;
    font-size: 15px;
    border: none;
    cursor: pointer;
    transition: all 0.25s cubic-bezier(0.16, 1, 0.3, 1);
    box-shadow: 0 4px 14px rgba(31, 42, 68, 0.15);
}

.btn-primary:hover {
    background: #121A2C;
    transform: translateY(-2px);
    box-shadow: 0 8px 22px rgba(31, 42, 68, 0.22);
}

.btn-secondary {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    background: transparent;
    color: var(--color-ink);
    text-decoration: none;
    padding: 13px 26px;
    border-radius: var(--radius-pill);
    font-weight: 600;
    font-size: 15px;
    border: 1.5px solid var(--color-ink);
    cursor: pointer;
    transition: all 0.2s;
}

.btn-secondary:hover {
    background: rgba(31, 42, 68, 0.05);
}

.btn-primary.full-width {
    width: 100%;
}

.btn-text {
    background: none;
    border: none;
    color: var(--color-clay);
    font-weight: 600;
    font-size: 14px;
    cursor: pointer;
    padding: 0;
    margin-top: 8px;
}

/* Hero Section */
.hero-section {
    padding: 80px 24px 100px;
    max-width: 1280px;
    margin: 0 auto;
}

.hero-container {
    display: grid;
    grid-template-columns: 1.1fr 0.9fr;
    gap: 60px;
    align-items: center;
}

.hero-badge {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    background: var(--color-white);
    border: 1px solid var(--color-border);
    border-radius: var(--radius-pill);
    padding: 6px 14px;
    font-size: 13px;
    font-weight: 600;
    color: var(--color-ink);
    margin-bottom: 24px;
}

.badge-dot {
    width: 8px;
    height: 8px;
    background: var(--color-pine);
    border-radius: 50%;
}

.hero-title {
    font-family: var(--font-heading);
    font-size: 58px;
    font-weight: 700;
    line-height: 1.08;
    color: var(--color-ink);
    margin-bottom: 20px;
    letter-spacing: -0.03em;
}

.hero-subtitle {
    font-size: 18px;
    line-height: 1.6;
    color: #4A5568;
    margin-bottom: 36px;
    max-width: 540px;
}

.hero-cta-group {
    display: flex;
    gap: 16px;
    margin-bottom: 50px;
}

.hero-stats {
    display: flex;
    align-items: center;
    gap: 28px;
    padding-top: 24px;
    border-top: 1px solid var(--color-border);
}

.stat-item {
    display: flex;
    flex-direction: column;
}

.stat-val {
    font-family: var(--font-heading);
    font-size: 20px;
    font-weight: 700;
    color: var(--color-ink);
}

.stat-lbl {
    font-size: 12px;
    color: #718096;
}

.stat-divider {
    width: 1px;
    height: 32px;
    background: var(--color-border);
}

/* Hero Frame Mockup */
.hero-preview {
    position: relative;
    display: flex;
    justify-content: center;
}

.hero-frame-mockup {
    background: #111;
    padding: 16px;
    border-radius: 6px;
    box-shadow: var(--shadow-frame);
    position: relative;
    transition: transform 0.4s ease;
}

.hero-frame-mockup:hover {
    transform: translateY(-6px);
}

.poster-matte {
    background: #FFF;
    padding: 24px;
    box-shadow: inset 0 0 10px rgba(0,0,0,0.08);
}

#heroPosterCanvas {
    display: block;
    max-width: 100%;
    height: auto;
    background: #FDFBF7;
}

.floating-story-card {
    position: absolute;
    bottom: -24px;
    left: -24px;
    background: var(--color-white);
    padding: 16px 20px;
    border-radius: var(--radius-md);
    box-shadow: var(--shadow-hover);
    border: 1px solid var(--color-border);
    max-width: 240px;
}

.story-tag {
    font-size: 11px;
    font-weight: 700;
    color: var(--color-clay);
    text-transform: uppercase;
    letter-spacing: 0.05em;
    display: block;
    margin-bottom: 4px;
}

.story-quote {
    font-family: var(--font-hand);
    font-size: 17px;
    color: var(--color-ink);
    line-height: 1.3;
}

/* Section Headings */
.section-heading {
    text-align: center;
    max-width: 720px;
    margin: 0 auto 60px;
}

.section-kicker {
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 0.1em;
    color: var(--color-clay);
    text-transform: uppercase;
    display: block;
    margin-bottom: 8px;
}

.section-title {
    font-family: var(--font-heading);
    font-size: 38px;
    font-weight: 700;
    color: var(--color-ink);
    margin-bottom: 12px;
    letter-spacing: -0.02em;
}

.section-sub {
    font-size: 16px;
    color: #64748B;
}

/* Live Editor Studio */
.editor-section {
    padding: 80px 24px;
    max-width: 1320px;
    margin: 0 auto;
}

.editor-layout {
    display: grid;
    grid-template-columns: 460px 1fr;
    gap: 40px;
    background: var(--color-white);
    padding: 36px;
    border-radius: var(--radius-lg);
    box-shadow: var(--shadow-soft);
    border: 1px solid var(--color-border);
}

.editor-controls {
    display: flex;
    flex-direction: column;
    gap: 28px;
}

.control-group {
    display: flex;
    flex-direction: column;
    gap: 10px;
}

.control-label {
    font-size: 13px;
    font-weight: 700;
    color: var(--color-ink);
    text-transform: uppercase;
    letter-spacing: 0.04em;
}

/* Cupertino Segmented Control */
.segmented-control {
    display: flex;
    background: #EAE4D8;
    padding: 4px;
    border-radius: var(--radius-pill);
    gap: 4px;
}

.segment-btn {
    flex: 1;
    background: transparent;
    border: none;
    padding: 8px 12px;
    font-size: 13px;
    font-weight: 600;
    color: #555;
    border-radius: var(--radius-pill);
    cursor: pointer;
    transition: all 0.2s;
}

.segment-btn.active {
    background: var(--color-white);
    color: var(--color-ink);
    box-shadow: 0 2px 6px rgba(0,0,0,0.08);
}

.search-input-wrapper {
    position: relative;
    display: flex;
    align-items: center;
}

.form-input, .form-select, .form-textarea {
    width: 100%;
    padding: 12px 16px;
    border: 1.5px solid var(--color-border);
    border-radius: var(--radius-sm);
    font-family: inherit;
    font-size: 14px;
    background: #FCFAF6;
    color: var(--color-ink);
    outline: none;
    transition: border-color 0.2s;
}

.form-input:focus, .form-select:focus, .form-textarea:focus {
    border-color: var(--color-ink);
    background: #FFF;
}

.input-action-btn {
    position: absolute;
    right: 8px;
    background: none;
    border: none;
    font-size: 18px;
    cursor: pointer;
}

.quick-locations {
    display: flex;
    flex-wrap: wrap;
    gap: 6px;
    margin-top: 6px;
}

.tag-pill {
    background: #F0EAE1;
    border: none;
    border-radius: var(--radius-pill);
    padding: 4px 10px;
    font-size: 12px;
    color: var(--color-ink);
    cursor: pointer;
    transition: background 0.2s;
}

.tag-pill:hover {
    background: #E2D9CC;
}

/* 10 Style Swatches */
.style-grid {
    display: grid;
    grid-template-columns: repeat(5, 1fr);
    gap: 8px;
}

.style-card {
    background: #FAF7F2;
    border: 1.5px solid var(--color-border);
    border-radius: var(--radius-sm);
    padding: 8px 4px;
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 6px;
    cursor: pointer;
    transition: all 0.2s;
}

.style-card span {
    font-size: 10px;
    font-weight: 600;
    text-align: center;
    color: var(--color-ink);
}

.style-swatch {
    width: 24px;
    height: 24px;
    border-radius: 50%;
}

.style-card.active {
    border-color: var(--color-clay);
    box-shadow: 0 0 0 1px var(--color-clay);
    background: #FFF;
}

.input-stack {
    display: flex;
    flex-direction: column;
    gap: 10px;
}

.date-row {
    display: grid;
    grid-template-columns: 1fr 140px;
    gap: 8px;
}

.calendar-mode-toggle {
    display: flex;
    background: #EAE4D8;
    border-radius: var(--radius-sm);
    padding: 2px;
}

.cal-btn {
    flex: 1;
    background: transparent;
    border: none;
    font-size: 11px;
    font-weight: 700;
    cursor: pointer;
    border-radius: 6px;
}

.cal-btn.active {
    background: var(--color-ink);
    color: #fff;
}

.size-frame-grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 10px;
}

.editor-purchase-box {
    margin-top: 10px;
    padding-top: 20px;
    border-top: 1px solid var(--color-border);
    display: flex;
    flex-direction: column;
    gap: 16px;
}

.price-display {
    display: flex;
    justify-content: space-between;
    align-items: baseline;
}

.price-label {
    font-size: 14px;
    color: #64748B;
}

.price-amount {
    font-family: var(--font-heading);
    font-size: 26px;
    font-weight: 700;
    color: var(--color-ink);
}

/* Editor Stage & Canvas */
.editor-stage {
    display: flex;
    flex-direction: column;
    align-items: center;
    background: #F3EFE6;
    border-radius: var(--radius-md);
    padding: 24px;
}

.stage-toolbar {
    width: 100%;
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 20px;
}

.stage-badge {
    display: flex;
    align-items: center;
    gap: 8px;
    font-size: 12px;
    font-weight: 600;
    color: var(--color-pine);
}

.pulse-dot {
    width: 6px;
    height: 6px;
    background: var(--color-pine);
    border-radius: 50%;
}

.stage-actions {
    display: flex;
    gap: 8px;
}

.stage-btn {
    background: var(--color-white);
    border: 1px solid var(--color-border);
    border-radius: var(--radius-pill);
    padding: 6px 12px;
    font-size: 13px;
    font-weight: 600;
    cursor: pointer;
    transition: background 0.2s;
}

.stage-btn:hover {
    background: #F7F2E9;
}

.poster-canvas-viewport {
    width: 100%;
    display: flex;
    justify-content: center;
    overflow: hidden;
    padding: 20px 0;
}

.poster-frame-wrapper {
    background: #111;
    padding: 16px;
    border-radius: 4px;
    box-shadow: var(--shadow-frame);
    transition: transform 0.2s ease;
}

.poster-mat-border {
    background: #FFF;
    padding: 28px;
}

#editorCanvas {
    display: block;
    max-width: 100%;
    height: auto;
    cursor: grab;
    background: #FDFBF7;
}

#editorCanvas:active {
    cursor: grabbing;
}

.canvas-help-text {
    font-size: 12px;
    color: #718096;
    margin-top: 14px;
}

/* Wall Mockup Visualizer */
.mockup-section {
    padding: 80px 24px;
    max-width: 1280px;
    margin: 0 auto;
}

.mockup-stage-card {
    background: var(--color-white);
    border-radius: var(--radius-lg);
    border: 1px solid var(--color-border);
    box-shadow: var(--shadow-soft);
    overflow: hidden;
}

.mockup-room-environment {
    position: relative;
    height: 520px;
    background: linear-gradient(to bottom, #ECE4D8 0%, #D8CEBE 100%);
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
}

.room-artwork {
    z-index: 10;
}

.room-frame {
    padding: 12px;
    border-radius: 4px;
    box-shadow: 0 24px 60px rgba(0,0,0,0.3);
}

.frame-oak {
    background: #9D7446;
    border: 3px solid #825D34;
}

.frame-matte_black {
    background: #151515;
    border: 3px solid #000;
}

.frame-pure_white {
    background: #FAF8F5;
    border: 3px solid #E5E0D5;
}

#mockupCanvas {
    display: block;
    background: #FFF;
}

.room-shelf {
    position: absolute;
    bottom: 0;
    width: 100%;
    height: 90px;
    background: #C4B59F;
    border-top: 12px solid #AD9E88;
    display: flex;
    justify-content: space-around;
    align-items: flex-end;
    padding-bottom: 20px;
    font-size: 32px;
}

.mockup-controls-bar {
    padding: 24px 36px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    background: var(--color-white);
}

.frame-selector {
    display: flex;
    align-items: center;
    gap: 16px;
}

.ctrl-sublabel {
    font-size: 14px;
    font-weight: 600;
    color: var(--color-ink);
}

.frame-pills {
    display: flex;
    gap: 8px;
}

.frame-pill {
    background: #F7F2E9;
    border: 1px solid var(--color-border);
    padding: 8px 16px;
    border-radius: var(--radius-pill);
    font-size: 13px;
    font-weight: 600;
    cursor: pointer;
}

.frame-pill.active {
    background: var(--color-ink);
    color: #fff;
    border-color: var(--color-ink);
}

/* Inspiration Gallery Grid */
.inspiration-section {
    padding: 80px 24px;
    max-width: 1280px;
    margin: 0 auto;
}

.inspiration-grid {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 28px;
}

.inspire-card {
    background: var(--color-white);
    border-radius: var(--radius-md);
    overflow: hidden;
    border: 1px solid var(--color-border);
    box-shadow: var(--shadow-soft);
    transition: transform 0.3s;
    cursor: pointer;
}

.inspire-card:hover {
    transform: translateY(-6px);
    box-shadow: var(--shadow-hover);
}

.inspire-img-wrap {
    background: #FAF7F2;
    padding: 24px;
    display: flex;
    justify-content: center;
}

.inspire-thumb {
    max-width: 100%;
    height: auto;
    box-shadow: 0 8px 24px rgba(0,0,0,0.1);
}

.inspire-info {
    padding: 20px;
}

.inspire-info h3 {
    font-family: var(--font-heading);
    font-size: 18px;
    color: var(--color-ink);
    margin-bottom: 6px;
}

.inspire-info p {
    font-size: 13px;
    color: #64748B;
    line-height: 1.5;
}

/* Occasions Section */
.occasions-section {
    padding: 80px 24px;
    max-width: 1280px;
    margin: 0 auto;
}

.occasions-grid {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 24px;
}

.occasion-box {
    background: var(--color-white);
    padding: 32px 24px;
    border-radius: var(--radius-md);
    border: 1px solid var(--color-border);
    box-shadow: var(--shadow-soft);
}

.occasion-icon {
    font-size: 36px;
    display: block;
    margin-bottom: 16px;
}

.occasion-box h3 {
    font-family: var(--font-heading);
    font-size: 20px;
    color: var(--color-ink);
    margin-bottom: 8px;
}

.occasion-box p {
    font-size: 14px;
    color: #64748B;
}

/* Journal Section */
.journal-section {
    padding: 80px 24px 120px;
    max-width: 1280px;
    margin: 0 auto;
}

.journal-grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 32px;
}

.journal-card {
    background: var(--color-white);
    padding: 32px;
    border-radius: var(--radius-md);
    border: 1px solid var(--color-border);
    box-shadow: var(--shadow-soft);
}

.journal-date {
    font-size: 12px;
    color: var(--color-clay);
    font-weight: 700;
    text-transform: uppercase;
    display: block;
    margin-bottom: 10px;
}

.journal-card h3 {
    font-family: var(--font-heading);
    font-size: 22px;
    color: var(--color-ink);
    margin-bottom: 12px;
    line-height: 1.3;
}

.journal-card p {
    font-size: 14px;
    color: #64748B;
    margin-bottom: 18px;
}

.read-more {
    font-weight: 600;
    font-size: 14px;
    color: var(--color-ink);
    text-decoration: none;
}

/* Cart & Checkout Drawer */
.cart-drawer-overlay {
    position: fixed;
    top: 0; left: 0; right: 0; bottom: 0;
    background: rgba(15, 23, 42, 0.4);
    backdrop-filter: blur(8px);
    z-index: 2000;
    opacity: 0;
    pointer-events: none;
    transition: opacity 0.3s;
}

.cart-drawer-overlay.active {
    opacity: 1;
    pointer-events: auto;
}

.cart-drawer {
    position: absolute;
    top: 0; right: 0; bottom: 0;
    width: 480px;
    max-width: 90vw;
    background: var(--color-paper);
    box-shadow: -8px 0 32px rgba(0,0,0,0.15);
    display: flex;
    flex-direction: column;
    padding: 32px;
    overflow-y: auto;
}

.drawer-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding-bottom: 20px;
    border-bottom: 1px solid var(--color-border);
}

.drawer-header h3 {
    font-family: var(--font-heading);
    font-size: 24px;
    color: var(--color-ink);
}

.drawer-close-btn {
    background: none;
    border: none;
    font-size: 20px;
    cursor: pointer;
}

.drawer-body {
    padding: 24px 0;
    flex: 1;
}

.cart-item-card {
    background: var(--color-white);
    padding: 16px;
    border-radius: var(--radius-sm);
    border: 1px solid var(--color-border);
    margin-bottom: 14px;
    display: flex;
    gap: 16px;
    align-items: center;
}

.cart-item-info h4 {
    font-family: var(--font-heading);
    font-size: 16px;
    color: var(--color-ink);
}

.cart-item-info p {
    font-size: 12px;
    color: #64748B;
}

.drawer-checkout-form {
    border-top: 1px solid var(--color-border);
    padding-top: 20px;
    display: flex;
    flex-direction: column;
    gap: 16px;
}

.form-row {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 10px;
}

.payment-options {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 8px;
    margin-top: 6px;
}

.payment-card {
    display: flex;
    align-items: center;
    gap: 8px;
    background: var(--color-white);
    border: 1px solid var(--color-border);
    border-radius: var(--radius-sm);
    padding: 8px 10px;
    cursor: pointer;
    font-size: 12px;
    font-weight: 600;
}

.drawer-summary {
    background: #EFE8DA;
    padding: 16px;
    border-radius: var(--radius-sm);
    display: flex;
    flex-direction: column;
    gap: 8px;
    font-size: 13px;
}

.summary-line {
    display: flex;
    justify-content: space-between;
}

.summary-line.total {
    font-weight: 700;
    font-size: 15px;
    color: var(--color-ink);
    border-top: 1px solid rgba(0,0,0,0.08);
    padding-top: 8px;
}

/* Modals */
.modal-overlay {
    position: fixed;
    top: 0; left: 0; right: 0; bottom: 0;
    background: rgba(15, 23, 42, 0.5);
    backdrop-filter: blur(6px);
    z-index: 3000;
    display: none;
    align-items: center;
    justify-content: center;
    padding: 20px;
}

.modal-card {
    background: var(--color-white);
    border-radius: var(--radius-lg);
    padding: 40px;
    max-width: 460px;
    width: 100%;
    text-align: center;
    box-shadow: var(--shadow-frame);
}

.modal-icon {
    font-size: 48px;
    margin-bottom: 16px;
}

.modal-card h2 {
    font-family: var(--font-heading);
    font-size: 26px;
    color: var(--color-ink);
    margin-bottom: 10px;
}

.order-id-box {
    background: var(--color-paper);
    padding: 12px;
    border-radius: var(--radius-sm);
    margin: 20px 0;
    display: flex;
    justify-content: space-around;
    font-size: 14px;
}

.order-id-box strong {
    color: var(--color-clay);
}

.modal-note {
    font-size: 13px;
    color: #64748B;
    margin-bottom: 24px;
}

/* Site Footer */
.site-footer {
    background: var(--color-ink);
    color: var(--color-paper);
    padding: 80px 24px 32px;
}

.footer-container {
    max-width: 1280px;
    margin: 0 auto;
    display: grid;
    grid-template-columns: 1.5fr 1fr 1fr 1fr;
    gap: 48px;
    margin-bottom: 60px;
}

.footer-brand .brand-name {
    color: var(--color-paper);
    font-size: 24px;
}

.footer-tagline {
    font-family: var(--font-hand);
    font-size: 18px;
    color: #D9A441;
    margin: 6px 0 14px;
}

.footer-desc {
    font-size: 14px;
    color: #94A3B8;
    line-height: 1.6;
    margin-bottom: 20px;
}

.footer-badges {
    display: flex;
    gap: 8px;
    flex-wrap: wrap;
}

.footer-badge {
    background: rgba(255,255,255,0.08);
    padding: 4px 10px;
    border-radius: var(--radius-pill);
    font-size: 11px;
}

.footer-col h4 {
    font-size: 14px;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    margin-bottom: 20px;
    color: var(--color-paper);
}

.footer-col a {
    display: block;
    color: #94A3B8;
    text-decoration: none;
    font-size: 14px;
    margin-bottom: 10px;
    transition: color 0.2s;
}

.footer-col a:hover {
    color: var(--color-paper);
}

.osm-credit {
    font-size: 11px;
    color: #64748B;
    margin-top: 14px;
}

.footer-bottom {
    max-width: 1280px;
    margin: 0 auto;
    padding-top: 32px;
    border-top: 1px solid rgba(255,255,255,0.1);
    text-align: center;
    font-size: 13px;
    color: #64748B;
}

/* Responsive */
@media (max-width: 1024px) {
    .hero-container {
        grid-template-columns: 1fr;
        text-align: center;
    }
    .hero-subtitle {
        margin: 0 auto 36px;
    }
    .hero-cta-group {
        justify-content: center;
    }
    .hero-stats {
        justify-content: center;
    }
    .editor-layout {
        grid-template-columns: 1fr;
    }
    .inspiration-grid, .occasions-grid {
        grid-template-columns: repeat(2, 1fr);
    }
    .footer-container {
        grid-template-columns: 1fr 1fr;
    }
}

@media (max-width: 640px) {
    .nav-links {
        display: none;
    }
    .hero-title {
        font-size: 40px;
    }
    .inspiration-grid, .occasions-grid, .journal-grid {
        grid-template-columns: 1fr;
    }
    .footer-container {
        grid-template-columns: 1fr;
    }
}
"""

with open(os.path.join(WEB_DIR, "styles.css"), "w", encoding="utf-8") as f:
    f.write(styles_css.strip() + "\n")
print("Created web/styles.css")

# 3. web/script.js
script_js = """/**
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
        coordinates: "27°43'02\" N / 85°19'26\" E",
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
        { id: "kathmandu", nameEn: "Kathmandu", nameNe: "काठमाडौँ", lat: 27.7172, lng: 85.3240, coords: "27°43'02\" N / 85°19'26\" E" },
        { id: "pokhara", nameEn: "Pokhara", nameNe: "पोखरा", lat: 28.2096, lng: 83.9856, coords: "28°12'34\" N / 83°59'08\" E" },
        { id: "everest_ebc", nameEn: "Everest Base Camp", nameNe: "सगरमाथा आधार शिविर", lat: 28.0072, lng: 86.8594, coords: "28°00'26\" N / 86°51'34\" E" },
        { id: "bhaktapur", nameEn: "Bhaktapur", nameNe: "भक्तपुर", lat: 27.6710, lng: 85.4298, coords: "27°40'15\" N / 85°25'47\" E" },
        { id: "lumbini", nameEn: "Lumbini", nameNe: "लुम्बिनी", lat: 27.4839, lng: 83.2760, coords: "27°29'02\" N / 83°16'34\" E" },
        { id: "janakpur", nameEn: "Janakpur", nameNe: "जनकपुर", lat: 26.7271, lng: 85.9406, coords: "26°43'37\" N / 85°56'26\" E" }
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
"""

with open(os.path.join(WEB_DIR, "script.js"), "w", encoding="utf-8") as f:
    f.write(styles_css.strip() if False else script_js.strip() + "\n")
print("Created web/script.js")

# 4. web/privacy.html
privacy_html = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Privacy Policy — Memoir Maps</title>
    <link rel="stylesheet" href="styles.css">
    <style>
        .legal-body { max-width: 820px; margin: 60px auto 100px; padding: 0 24px; line-height: 1.8; color: var(--color-ink); }
        .legal-body h1 { font-family: var(--font-heading); font-size: 42px; margin-bottom: 24px; color: var(--color-ink); }
        .legal-body h2 { font-family: var(--font-heading); font-size: 24px; margin-top: 36px; margin-bottom: 12px; color: var(--color-clay); }
        .legal-body p { margin-bottom: 16px; color: #4A5568; }
        .legal-body ul { margin-left: 20px; margin-bottom: 20px; color: #4A5568; }
        .legal-body li { margin-bottom: 8px; }
    </style>
</head>
<body class="memoir-theme">
    <header class="site-header">
        <div class="header-inner">
            <a href="index.html" class="brand-lockup">
                <span class="brand-name">Memoir <span class="brand-accent">Maps</span></span>
            </a>
            <a href="index.html" class="btn-secondary">← Back to Store</a>
        </div>
    </header>

    <main class="legal-body">
        <h1>Privacy Policy</h1>
        <p><strong>Effective Date: October 13, 2026</strong></p>

        <p>Memoir Maps ("we", "our", or "us") respects your privacy. We create personalized wall art for the moments that matter, and we protect the personal information and memories you entrust to us.</p>

        <h2>1. Information We Collect</h2>
        <ul>
            <li><strong>Poster Configuration Data:</strong> Location coordinates, custom headlines, dates, and personal messages you enter to design your wall art.</li>
            <li><strong>Delivery Information:</strong> Recipient name, mobile phone number, delivery address (Province, District, Municipality, Ward, and Tole) in Nepal or abroad.</li>
            <li><strong>Payment Information:</strong> Transaction identifiers from authorized local payment partners (eSewa, Khalti, Fonepay, ConnectIPS). We never store raw credit card credentials or banking passwords on our servers.</li>
        </ul>

        <h2>2. How We Use Your Data</h2>
        <p>We use your information strictly to generate deterministic, high-resolution print files (300 DPI), print your posters, deliver packages to your doorstep, and provide order status updates via SMS and WhatsApp.</p>

        <h2>3. Third-Party Partners</h2>
        <p>We work exclusively with vetted printing partners in Kathmandu and certified courier delivery services (Pathao, Nepal Can Move, Aramex/DHL) solely for order fulfillment.</p>

        <h2>4. Contact Us</h2>
        <p>If you have any questions or wish to delete your saved designs, please reach out to: <strong>privacy@memoirmaps.com</strong> or WhatsApp <strong>+977-9800000000</strong>.</p>
    </main>
</body>
</html>
"""

with open(os.path.join(WEB_DIR, "privacy.html"), "w", encoding="utf-8") as f:
    f.write(privacy_html.strip() + "\n")
print("Created web/privacy.html")

# 5. web/terms.html
terms_html = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Terms of Service & Refund Policy — Memoir Maps</title>
    <link rel="stylesheet" href="styles.css">
    <style>
        .legal-body { max-width: 820px; margin: 60px auto 100px; padding: 0 24px; line-height: 1.8; color: var(--color-ink); }
        .legal-body h1 { font-family: var(--font-heading); font-size: 42px; margin-bottom: 24px; color: var(--color-ink); }
        .legal-body h2 { font-family: var(--font-heading); font-size: 24px; margin-top: 36px; margin-bottom: 12px; color: var(--color-clay); }
        .legal-body p { margin-bottom: 16px; color: #4A5568; }
        .legal-body ul { margin-left: 20px; margin-bottom: 20px; color: #4A5568; }
        .legal-body li { margin-bottom: 8px; }
    </style>
</head>
<body class="memoir-theme">
    <header class="site-header">
        <div class="header-inner">
            <a href="index.html" class="brand-lockup">
                <span class="brand-name">Memoir <span class="brand-accent">Maps</span></span>
            </a>
            <a href="index.html" class="btn-secondary">← Back to Store</a>
        </div>
    </header>

    <main class="legal-body">
        <h1>Terms of Service & Refund Policy</h1>
        <p><strong>Effective Date: October 13, 2026</strong></p>

        <h2>1. Personalized Print-on-Demand Goods</h2>
        <p>Every Memoir Maps print is individually custom-made to your unique configuration (location coordinates, dates, and text). Because items are personalized, orders cannot be cancelled once they have entered print production.</p>

        <h2 id="refund">2. Reprint & Quality Guarantee</h2>
        <p>We take deep pride in museum-grade print craft. If your print arrives damaged, misprinted, or defective due to transit or manufacturing:</p>
        <ul>
            <li>Take a clear photograph of the defect within 48 hours of delivery.</li>
            <li>Send the photos to <strong>support@memoirmaps.com</strong> or via WhatsApp.</li>
            <li>We will promptly print and dispatch a 100% free reprint to your address.</li>
        </ul>

        <h2>3. Delivery & Cash on Delivery (COD)</h2>
        <p>Kathmandu valley deliveries typically arrive within 24 to 48 hours of print approval. Nationwide courier delivery takes 2 to 5 business days. Cash on Delivery orders require mobile phone confirmation before dispatch.</p>

        <h2>4. OpenStreetMap Attribution</h2>
        <p>Map data is sourced from OpenStreetMap contributors under the Open Database License (ODbL). All map posters include attribution: <em>Map data © OpenStreetMap contributors</em>.</p>
    </main>
</body>
</html>
"""

with open(os.path.join(WEB_DIR, "terms.html"), "w", encoding="utf-8") as f:
    f.write(terms_html.strip() + "\n")
print("Created web/terms.html")

# 6. web/robots.txt & sitemap.xml
with open(os.path.join(WEB_DIR, "robots.txt"), "w", encoding="utf-8") as f:
    f.write("User-agent: *\nAllow: /\nSitemap: https://memoirmaps.com/sitemap.xml\n")

sitemap_xml = """<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url><loc>https://memoirmaps.com/</loc><priority>1.0</priority></url>
  <url><loc>https://memoirmaps.com/privacy.html</loc><priority>0.5</priority></url>
  <url><loc>https://memoirmaps.com/terms.html</loc><priority>0.5</priority></url>
</urlset>
"""
with open(os.path.join(WEB_DIR, "sitemap.xml"), "w", encoding="utf-8") as f:
    f.write(sitemap_xml.strip() + "\n")

print("All Web assets generated successfully!")
