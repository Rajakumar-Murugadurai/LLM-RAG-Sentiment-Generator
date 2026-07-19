import streamlit as st
import sys, os

sys.path.insert(0, os.path.dirname(__file__))

st.set_page_config(
    page_title="Indo-Italian Restaurant — Authentic Italian Restaurant",
    page_icon="🍝",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ── Custom CSS ──
st.markdown("""
<style>
    /* Global */
    .block-container { padding-top: 1rem; }
    
    /* Fix sidebar text input visibility */
    [data-testid="stSidebar"] input[type="text"] {
        color: #333 !important;
        background-color: #fff !important;
        border: 1px solid #ccc !important;
    }
    [data-testid="stSidebar"] input[type="text"]::placeholder {
        color: #999 !important;
    }
    
    /* Hero Banner */
    .hero-banner {
        background: linear-gradient(135deg, #1a1a2e 0%, #16213e 50%, #0f3460 100%);
        color: white;
        padding: 60px 40px;
        border-radius: 15px;
        text-align: center;
        margin-bottom: 30px;
        position: relative;
        overflow: hidden;
    }
    .hero-banner::before {
        content: '';
        position: absolute;
        top: 0; left: 0; right: 0; bottom: 0;
        background: url('data:image/svg+xml,<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><circle cx="20" cy="20" r="2" fill="rgba(255,255,255,0.05)"/><circle cx="80" cy="40" r="3" fill="rgba(255,255,255,0.03)"/><circle cx="50" cy="80" r="2" fill="rgba(255,255,255,0.04)"/></svg>');
    }
    .hero-banner h1 { font-size: 3em; margin-bottom: 10px; text-shadow: 2px 2px 4px rgba(0,0,0,0.3); }
    .hero-banner p { font-size: 1.2em; opacity: 0.9; }
    .hero-tagline { font-style: italic; font-size: 1.4em !important; color: #e8c547; }
    
    /* Section Headers */
    .section-header {
        text-align: center;
        padding: 20px 0 10px 0;
        color: #0f3460;
    }
    .section-header h2 { font-size: 2.2em; margin-bottom: 5px; }
    .section-header .underline {
        width: 80px; height: 3px;
        background: #e8c547;
        margin: 10px auto;
        border-radius: 2px;
    }
    
    /* Menu Card */
    .menu-card {
        background: #fefefe;
        border: 1px solid #eee;
        border-radius: 12px;
        padding: 20px;
        margin: 8px 0;
        box-shadow: 0 2px 8px rgba(0,0,0,0.06);
        transition: transform 0.2s;
    }
    .menu-card:hover { transform: translateY(-2px); box-shadow: 0 4px 15px rgba(0,0,0,0.1); }
    .menu-card h4 { color: #0f3460; margin: 0 0 5px 0; }
    .menu-card .price { color: #e8c547; font-weight: bold; font-size: 1.1em; }
    .menu-card .desc { color: #666; font-size: 0.9em; }
    
    /* Testimonial Card */
    .testimonial-card {
        background: linear-gradient(135deg, #f8f9fa, #fff);
        border-left: 4px solid #e8c547;
        border-radius: 10px;
        padding: 20px;
        margin: 10px 0;
        box-shadow: 0 2px 8px rgba(0,0,0,0.05);
    }
    .testimonial-card .quote { font-style: italic; color: #333; font-size: 1em; line-height: 1.6; }
    .testimonial-card .author { color: #0f3460; font-weight: bold; margin-top: 10px; }
    .testimonial-card .stars { color: #e8c547; font-size: 1.2em; }
    
    /* Info Card */
    .info-card {
        background: white;
        border-radius: 12px;
        padding: 25px;
        text-align: center;
        box-shadow: 0 3px 10px rgba(0,0,0,0.08);
        border-top: 4px solid #0f3460;
    }
    .info-card h3 { color: #0f3460; }
    .info-card p { color: #555; }
    
    /* Footer */
    .footer {
        background: #1a1a2e;
        color: #ccc;
        padding: 30px;
        border-radius: 15px;
        text-align: center;
        margin-top: 40px;
    }
    .footer a { color: #e8c547; text-decoration: none; }
    
    /* Sidebar */
    [data-testid="stSidebar"] { background: linear-gradient(180deg, #1a1a2e, #16213e); }
    [data-testid="stSidebar"] * { color: white !important; }
    [data-testid="stSidebar"] .stRadio label { color: white !important; }
</style>
""", unsafe_allow_html=True)

# ── Session State ──
if "role" not in st.session_state:
    st.session_state.role = None
if "messages" not in st.session_state:
    st.session_state.messages = []

# ── Sidebar ──
st.sidebar.markdown("## 🍝 Indo-Italian Restaurant")
st.sidebar.markdown("*Authentic Italian Since 2015*")
st.sidebar.markdown("---")

role = st.sidebar.radio(
    "🔐 Login as:",
    ["👤 Customer", "🔧 Restaurant Admin"],
    index=0 if st.session_state.role != "admin" else 1,
    key="role_radio"
)
st.session_state.role = "admin" if "Admin" in role else "customer"

st.sidebar.markdown("---")

if st.session_state.role == "admin":
    st.sidebar.success("✅ Admin Access")
    section = st.sidebar.radio(
        "📂 Navigate:",
        ["🏠 Home", "🍽️ Our Menu", "💬 Testimonials", "📍 About & Contact",
         "📊 Sentiment Analysis", "✍️ Menu Text Generator"],
        key="nav_admin"
    )
else:
    st.sidebar.info("👤 Welcome, Guest!")
    section = st.sidebar.radio(
        "📂 Navigate:",
        ["🏠 Home", "🍽️ Our Menu", "💬 Testimonials", "📍 About & Contact"],
        key="nav_customer"
    )

st.sidebar.markdown("---")
st.sidebar.markdown("📞 **+91-90000 90000**")
st.sidebar.markdown("📍 **Chennai, TamilNadu**")
st.sidebar.markdown("🕐 **Mon-Sat 11AM-10PM**")


# ══════════════════════════════════════════════════════
# 🏠 HOME PAGE
# ══════════════════════════════════════════════════════
if section == "🏠 Home":
    # Hero Banner
    st.markdown("""
    <div class="hero-banner">
        <h1>🍝 Indo-Italian Restaurant</h1>
        <p class="hero-tagline">"Where Every Meal Tells a Story"</p>
        <p>Authentic Italian Cuisine • Handmade Pasta • Wood-Fired Pizza • Fresh Seafood</p>
        <p>📍 Chennai District, TamilNadu | 📞 +91-90000 90000</p>
    </div>
    """, unsafe_allow_html=True)

    # Welcome Section
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown("""
        <div class="info-card">
            <h3>🕐 Opening Hours</h3>
            <p><strong>Mon-Thu:</strong> 11AM - 9:30PM</p>
            <p><strong>Fri-Sat:</strong> 11AM - 10:30PM</p>
            <p><strong>Sunday:</strong> 12PM - 9PM</p>
            <p>🍸 <em>Happy Hour 4-6PM Weekdays</em></p>
        </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown("""
        <div class="info-card">
            <h3>🌟 Why Choose Us</h3>
            <p>✅ Locally sourced ingredients</p>
            <p>✅ Handmade fresh pasta daily</p>
            <p>✅ Wood-fired oven pizzas</p>
            <p>✅ Award-winning Chef Marco Rossi</p>
        </div>
        """, unsafe_allow_html=True)
    with col3:
        st.markdown("""
        <div class="info-card">
            <h3>📞 Reservations</h3>
            <p>📱 Call: +91-90000 90000</p>
            <p>🌐 indoitalian.com</p>
            <p>👥 Parties up to 20 guests</p>
            <p>🎉 Private dining available</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Signature Dishes Highlight
    st.markdown("""
    <div class="section-header">
        <h2>⭐ Signature Highlights</h2>
        <div class="underline"></div>
    </div>
    """, unsafe_allow_html=True)

    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.markdown("""
        <div class="menu-card">
            <h4>🍄 Truffle Mushroom Risotto</h4>
            <p class="desc">Our signature! Wild mushrooms, black truffle, parmesan</p>
            <p class="price">₹1,999</p>
        </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown("""
        <div class="menu-card">
            <h4>🦞 Lobster Ravioli</h4>
            <p class="desc">Handmade ravioli, lobster, saffron cream sauce</p>
            <p class="price">₹2,399</p>
        </div>
        """, unsafe_allow_html=True)
    with col3:
        st.markdown("""
        <div class="menu-card">
            <h4>🐟 Grilled Branzino</h4>
            <p class="desc">Mediterranean sea bass, lemon herb butter</p>
            <p class="price">₹2,499</p>
        </div>
        """, unsafe_allow_html=True)
    with col4:
        st.markdown("""
        <div class="menu-card">
            <h4>🍰 Classic Tiramisu</h4>
            <p class="desc">Layered Italian coffee dessert, house recipe</p>
            <p class="price">₹849</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Quick Testimonials
    st.markdown("""
    <div class="section-header">
        <h2>💬 What Our Guests Say</h2>
        <div class="underline"></div>
    </div>
    """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown("""
        <div class="testimonial-card">
            <p class="stars">⭐⭐⭐⭐⭐</p>
            <p class="quote">"The Truffle Mushroom Risotto is absolutely divine! Best Italian food in the city."</p>
            <p class="author">— Maria S.</p>
        </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown("""
        <div class="testimonial-card">
            <p class="stars">⭐⭐⭐⭐⭐</p>
            <p class="quote">"Chef Marco's pasta is authentic Florence-quality. The ambiance is romantic and perfect."</p>
            <p class="author">— James R.</p>
        </div>
        """, unsafe_allow_html=True)
    with col3:
        st.markdown("""
        <div class="testimonial-card">
            <p class="stars">⭐⭐⭐⭐⭐</p>
            <p class="quote">"Hosted our anniversary here. Private dining was exceptional. Will definitely return!"</p>
            <p class="author">— Priya K.</p>
        </div>
        """, unsafe_allow_html=True)

    # Footer
    st.markdown("""
    <div class="footer">
        <p><strong>Indo-Italian Restaurant</strong> — Authentic Italian Since 2015</p>
        <p>Chennai District, TamilNadu | +91-90000 90000 | <a href="#">indoitalian.com</a></p>
        <p>Mon-Thu 11AM-9:30PM | Fri-Sat 11AM-10:30PM | Sun 12PM-9PM</p>
        <p style="margin-top:15px; font-size:0.8em;">© 2025 Indo-Italian Restaurant. All rights reserved. | Powered by AI 🤖</p>
    </div>
    """, unsafe_allow_html=True)


# ══════════════════════════════════════════════════════
# 🍽️ OUR MENU
# ══════════════════════════════════════════════════════
elif section == "🍽️ Our Menu":
    st.markdown("""
    <div class="hero-banner" style="padding:30px;">
        <h1>🍽️ Our Menu</h1>
        <p>Handcrafted with love, sourced with care</p>
    </div>
    """, unsafe_allow_html=True)

    menu_data = {
        "🥗 Appetizers": [
            ("Bruschetta Classica", "Toasted bread with fresh tomatoes, basil, garlic, and olive oil", "₹999"),
            ("Calamari Fritti", "Crispy fried calamari with marinara sauce", "₹1,199"),
            ("Caprese Salad", "Fresh mozzarella, heirloom tomatoes, basil, balsamic glaze", "₹1,099"),
            ("Arancini", "Stuffed risotto balls with mozzarella and meat ragù", "₹899"),
            ("Garlic Bread", "Toasted ciabatta with garlic butter and herbs", "₹499"),
            ("Minestrone Soup", "Classic Italian vegetable soup with pasta", "₹599"),
            ("Antipasto Platter", "Cured meats, olives, cheese, pickled vegetables", "₹1,499"),
            ("Mushroom Crostini", "Sautéed wild mushrooms on sourdough with truffle oil", "₹899"),
        ],
        "🍝 Pasta & Risotto": [
            ("Truffle Mushroom Risotto ⭐", "Arborio rice, wild mushrooms, black truffle, parmesan — Signature!", "₹1,999"),
            ("Spaghetti Carbonara", "Guanciale, egg yolk, pecorino romano, black pepper", "₹1,499"),
            ("Penne Arrabbiata 🌱", "Spicy tomato sauce, garlic, red chili flakes — Vegan available", "₹1,299"),
            ("Fettuccine Alfredo", "Creamy parmesan sauce with grilled chicken", "₹1,699"),
            ("Lobster Ravioli", "Handmade ravioli stuffed with lobster in saffron cream", "₹2,399"),
            ("Lasagna Bolognese", "Layers of pasta, beef ragù, béchamel, mozzarella", "₹1,599"),
            ("Gnocchi al Pesto", "Potato gnocchi with fresh basil pesto and pine nuts", "₹1,399"),
            ("Aglio e Olio 🌱", "Garlic, olive oil, chili flakes, parsley — Vegan", "₹1,099"),
            ("Pappardelle Lamb Ragù", "Wide ribbon pasta with slow-cooked lamb", "₹1,899"),
        ],
        "🍕 Pizza": [
            ("Margherita", "San Marzano tomatoes, fresh mozzarella, basil", "₹1,249"),
            ("Quattro Formaggi", "Four cheese blend with truffle oil", "₹1,499"),
            ("Prosciutto e Rucola", "Prosciutto, arugula, shaved parmesan", "₹1,599"),
            ("Vegetariana 🌱", "Grilled vegetables, olives, artichokes — Vegan cheese", "₹1,299"),
            ("Diavola 🌶️", "Spicy salami, mozzarella, chili flakes, fresh basil", "₹1,449"),
            ("BBQ Chicken", "Tandoori chicken, BBQ sauce, red onion, cilantro", "₹1,549"),
            ("Truffle Pizza", "Mozzarella, mushrooms, truffle cream, arugula", "₹1,799"),
            ("Calzone", "Folded pizza with ricotta, ham, mushrooms, mozzarella", "₹1,399"),
        ],
        "🐟 Seafood": [
            ("Grilled Branzino", "Mediterranean sea bass with lemon herb butter", "₹2,499"),
            ("Seafood Linguine", "Shrimp, mussels, clams in white wine garlic sauce", "₹2,199"),
            ("Pan-Seared Salmon", "With roasted vegetables and balsamic reduction", "₹2,099"),
            ("Prawns Fra Diavolo", "Tiger prawns in spicy tomato sauce over linguine", "₹2,299"),
            ("Grilled Octopus", "Chargrilled octopus with chimichurri and potatoes", "₹2,599"),
            ("Fish & Chips Italian", "Beer-battered cod with truffle fries and aioli", "₹1,799"),
        ],
        "🇮🇳🇮🇹 Indo-Italian Fusion": [
            ("Paneer Tikka Pizza", "Tandoori paneer, bell peppers, mint chutney drizzle", "₹1,399"),
            ("Butter Chicken Pasta", "Creamy butter chicken sauce with penne", "₹1,599"),
            ("Masala Arancini", "Risotto balls with spiced potato, tamarind chutney", "₹999"),
            ("Chicken Tikka Calzone", "Tandoori chicken, mozzarella, green chutney", "₹1,499"),
            ("Dal Makhani Risotto 🌱", "Black lentil risotto with tempered spices", "₹1,299"),
            ("Tandoori Salmon", "Tandoori-marinated salmon with saffron risotto", "₹2,399"),
            ("Keema Bolognese", "Indian spiced minced lamb with spaghetti", "₹1,699"),
            ("Malai Broccoli Pizza 🌱", "Creamy malai broccoli, corn, mozzarella", "₹1,349"),
        ],
        "🍰 Desserts": [
            ("Tiramisu", "Classic Italian layered coffee dessert", "₹849"),
            ("Panna Cotta", "Vanilla bean with berry compote", "₹749"),
            ("Cannoli", "Crispy shell filled with sweet ricotta", "₹649"),
            ("Gelato", "Three scoops of house-made gelato", "₹599"),
            ("Chocolate Lava Cake", "Warm molten chocolate cake with vanilla gelato", "₹899"),
            ("Affogato", "Espresso poured over vanilla gelato", "₹549"),
            ("Gulab Jamun Tiramisu", "Indo-Italian fusion — gulab jamun with mascarpone", "₹949"),
            ("Nutella Pizza", "Sweet pizza with Nutella, strawberries, sugar", "₹799"),
        ],
        "☕ Beverages": [
            ("Espresso / Cappuccino", "Freshly brewed Italian coffee", "₹299 / ₹399"),
            ("Italian Sodas", "Refreshing flavored sodas", "₹299"),
            ("House Wine", "Glass / Bottle", "₹849 / ₹3,399"),
            ("Craft Cocktails", "Curated cocktail selection", "₹999–₹1,299"),
            ("Mango Lassi", "Creamy Indian mango yogurt drink", "₹349"),
            ("Fresh Lime Soda", "Sweet or salted", "₹249"),
            ("Masala Chai Latte", "Indian spiced tea latte", "₹349"),
            ("Virgin Mojito", "Refreshing mint and lime mocktail", "₹449"),
        ],
    }

    for category, items in menu_data.items():
        st.markdown(f"### {category}")
        cols = st.columns(len(items) if len(items) <= 4 else 4)
        for i, (name, desc, price) in enumerate(items):
            with cols[i % 4]:
                st.markdown(f"""
                <div class="menu-card">
                    <h4>{name}</h4>
                    <p class="desc">{desc}</p>
                    <p class="price">{price}</p>
                </div>
                """, unsafe_allow_html=True)
        st.markdown("")

    # Dietary Info
    st.markdown("---")
    st.markdown("### 🥗 Dietary Accommodations")
    col1, col2, col3 = st.columns(3)
    col1.markdown("**🌾 Gluten-Free**\n\nGF pasta +₹149\nRisottos naturally GF")
    col2.markdown("**🌱 Vegan**\n\nArrabbiata, Aglio e Olio\nVegetariana Pizza, Sorbet")
    col3.markdown("**🥜 Nut-Free**\n\nMost dishes nut-free\nPesto has pine nuts")
    col1, col2, col3 = st.columns(3)
    col1.markdown("**🥛 Dairy-Free**\n\nMany dishes modifiable\nAsk your server")
    col2.markdown("**🍖 Halal**\n\nChicken & lamb\nare halal-certified")
    col3.markdown("**🙏 Jain**\n\nSelect dishes without\nonion & garlic on request")


# ══════════════════════════════════════════════════════
# 💬 TESTIMONIALS
# ══════════════════════════════════════════════════════
elif section == "💬 Testimonials":
    st.markdown("""
    <div class="hero-banner" style="padding:30px;">
        <h1>💬 Customer Testimonials</h1>
        <p>Hear what our guests have to say</p>
    </div>
    """, unsafe_allow_html=True)

    testimonials = [
        {"name": "Maria S.", "rating": 5, "review": "The Truffle Mushroom Risotto is absolutely divine! We've been coming here every Friday for 3 years. The staff knows us by name. Best Italian food in the entire city!", "date": "March 2026"},
        {"name": "James R.", "rating": 5, "review": "Chef Marco's pasta is authentic Florence-quality. Had the Lobster Ravioli — simply outstanding. The ambiance is romantic and perfect for date night.", "date": "February 2026"},
        {"name": "Priya K.", "rating": 5, "review": "Hosted our 10th anniversary in the private dining room. The custom menu was phenomenal. Every dish was a masterpiece. The staff made us feel so special!", "date": "January 2026"},
        {"name": "David L.", "rating": 4, "review": "Great food overall. The Spaghetti Carbonara was perfectly executed. Service was a bit slow on a Friday evening but the food made up for it. Happy hour deals are fantastic!", "date": "March 2026"},
        {"name": "Sarah M.", "rating": 5, "review": "As a vegan, I'm always worried about options. Indo-Italian Restaurant has amazing vegan choices — the Penne Arrabbiata and Vegetariana pizza with vegan cheese are incredible!", "date": "February 2026"},
        {"name": "Roberto G.", "rating": 5, "review": "Being Italian myself, I'm very particular about authentic cuisine. This place delivers! The Branzino reminded me of restaurants in Naples. Bravo, Chef Marco!", "date": "December 2025"},
        {"name": "Aisha N.", "rating": 5, "review": "Love the Bella Rewards program! Already earned two free desserts. The Tiramisu is heavenly. Also great that they have halal-certified meat options.", "date": "January 2026"},
        {"name": "Tom & Lisa W.", "rating": 4, "review": "Ordered delivery for a family dinner. Food arrived hot within 35 minutes. Eco-friendly packaging was a nice touch. Portions are generous for the price.", "date": "March 2026"},
        {"name": "Emily C.", "rating": 5, "review": "The Caprese Salad and Cannoli were perfection! Staff recommended a wonderful wine pairing. This has become our go-to restaurant for special occasions.", "date": "February 2026"},
    ]

    # Summary stats
    avg_rating = sum(t["rating"] for t in testimonials) / len(testimonials)
    col1, col2, col3 = st.columns(3)
    col1.metric("Average Rating", f"{'⭐' * round(avg_rating)} ({avg_rating:.1f}/5)")
    col2.metric("Total Reviews", f"{len(testimonials)}+")
    col3.metric("5-Star Reviews", f"{sum(1 for t in testimonials if t['rating'] == 5)}")

    st.markdown("---")

    for i in range(0, len(testimonials), 3):
        cols = st.columns(3)
        for j, col in enumerate(cols):
            if i + j < len(testimonials):
                t = testimonials[i + j]
                with col:
                    st.markdown(f"""
                    <div class="testimonial-card">
                        <p class="stars">{"⭐" * t["rating"]}</p>
                        <p class="quote">"{t["review"]}"</p>
                        <p class="author">— {t["name"]} <span style="color:#999; font-weight:normal;">| {t["date"]}</span></p>
                    </div>
                    """, unsafe_allow_html=True)

    # Admin: Sentiment Analysis integration
    if st.session_state.role == "admin":
        st.markdown("---")
        st.markdown("### 📊 Admin: Analyze New Reviews")
        st.info("As an admin, go to **📊 Sentiment Analysis** to analyze customer reviews with AI.")


# ══════════════════════════════════════════════════════
# 📍 ABOUT & CONTACT
# ══════════════════════════════════════════════════════
elif section == "📍 About & Contact":
    st.markdown("""
    <div class="hero-banner" style="padding:30px;">
        <h1>📍 About Us & Contact</h1>
        <p>Our story, our passion, our location</p>
    </div>
    """, unsafe_allow_html=True)

    # About Section
    st.markdown("""
    <div class="section-header">
        <h2>🏛️ Our Story</h2>
        <div class="underline"></div>
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns([2, 1])
    with col1:
        st.markdown("""
        **Indo-Italian Restaurant** was established in **2015** by the **Rossi Family**, bringing the authentic 
        flavors of Florence to TamilNadu.

        Our Head Chef, **Marco Rossi**, trained in Florence and brings over **15 years** of culinary 
        expertise to every dish. Every morning, our kitchen team prepares fresh pasta by hand, 
        selects the finest locally sourced ingredients, and fires up our traditional wood-fired oven.

        We seat **120 guests** across our warm main dining room, charming outdoor patio, and 
        two elegant private dining rooms perfect for celebrations.

        Our mission is simple: **deliver an unforgettable Italian dining experience** with every plate, 
        every glass, and every smile.
        """)
    with col2:
        st.markdown("""
        <div class="info-card">
            <h3>🏆 Awards</h3>
            <p>🥇 Best Italian Restaurant 2024</p>
            <p>🥇 A-Grade Health Rating</p>
            <p>🥇 Top 10 Downtown Dining</p>
            <p>🥇 Chef of the Year — Marco Rossi</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")

    # Contact Section
    st.markdown("""
    <div class="section-header">
        <h2>📞 Contact Us</h2>
        <div class="underline"></div>
    </div>
    """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown("""
        <div class="info-card">
            <h3>📍 Location</h3>
            <p><strong>Chennai District</strong></p>
            <p>TamilNadu</p>
            <p>🅿️ Parking available<br>(validated for diners)</p>
        </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown("""
        <div class="info-card">
            <h3>📞 Get in Touch</h3>
            <p>📱 Phone: <strong>+91-90000 90000</strong></p>
            <p>🌐 www.indoitalian.com</p>
            <p>📧 info@indoitalian.com</p>
        </div>
        """, unsafe_allow_html=True)
    with col3:
        st.markdown("""
        <div class="info-card">
            <h3>🕐 Hours</h3>
            <p><strong>Mon-Thu:</strong> 11AM - 9:30PM</p>
            <p><strong>Fri-Sat:</strong> 11AM - 10:30PM</p>
            <p><strong>Sunday:</strong> 12PM - 9PM</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")

    # Reservation Form
    st.markdown("### 📝 Make a Reservation")
    with st.form("reservation_form"):
        col1, col2 = st.columns(2)
        with col1:
            name = st.text_input("Full Name", placeholder="John Doe")
            email = st.text_input("Email", placeholder="john@example.com")
            phone = st.text_input("Phone", placeholder="+91-90000 00000")
        with col2:
            date = st.date_input("Preferred Date")
            time = st.selectbox("Preferred Time", [
                "11:00 AM", "11:30 AM", "12:00 PM", "12:30 PM", "1:00 PM",
                "5:00 PM", "5:30 PM", "6:00 PM", "6:30 PM", "7:00 PM",
                "7:30 PM", "8:00 PM", "8:30 PM", "9:00 PM"
            ])
            guests = st.number_input("Number of Guests", min_value=1, max_value=20, value=2)
        special = st.text_area("Special Requests", placeholder="Allergies, celebrations, seating preferences...")
        submitted = st.form_submit_button("📩 Submit Reservation", use_container_width=True)
        if submitted and name:
            st.success(f"✅ Thank you, **{name}**! Your reservation request for **{guests} guests** on **{date}** at **{time}** has been submitted. We'll confirm shortly!")

    # Delivery Info
    st.markdown("---")
    st.markdown("### 🚗 Delivery & Takeout")
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("""
        - 📱 Order via phone or website
        - 🛵 Delivery through Swiggy, Zomato & our own service
        - 📍 Within 5-km radius
        - 💰 ₹399 delivery fee (free over ₹3990)
        """)
    with col2:
        st.markdown("""
        - ⏱️ Average delivery: 30-45 minutes
        - ♻️ Eco-friendly packaging
        - 🎁 Gift cards: ₹2,099, ₹3990, ₹8490
        - 💳 Cash, Cards, Apple Pay, Google Pay
        """)


# ══════════════════════════════════════════════════════
# 📊 SENTIMENT ANALYSIS (Admin Only)
# ══════════════════════════════════════════════════════
elif section == "📊 Sentiment Analysis":
    from utils.models import load_sentiment_pipeline

    st.markdown("""
    <div class="hero-banner" style="padding:30px;">
        <h1>📊 Review Sentiment Analysis</h1>
        <p>AI-powered customer feedback analysis</p>
    </div>
    """, unsafe_allow_html=True)

    fine_tuned_path = os.path.join(os.path.dirname(__file__), "fine_tuned_model")
    has_finetuned = os.path.exists(fine_tuned_path) and bool(os.listdir(fine_tuned_path)) if os.path.exists(fine_tuned_path) else False

    st.markdown("#### 🔄 Model Selection")
    model_choice = st.radio("Choose Sentiment Model:", [
        "🌐 Base BERT Multilingual (nlptown/bert-base-multilingual-uncased-sentiment)",
        "🔧 Fine-Tuned DistilBERT (trained on 5,000 Yelp restaurant reviews)"
    ], horizontal=True)
    use_finetuned = "Fine-Tuned" in model_choice
    if use_finetuned and not has_finetuned:
        st.warning("⚠️ Fine-tuned model not yet trained. Using DistilBERT base as preview. Run `python fine_tuning/fine_tune_sentiment.py` for full fine-tuned model.")
    st.info(f"**Active Model:** {model_choice}")

    samples = {
        "😍 Positive": "The pasta was absolutely divine! Best Italian food in the city.",
        "😡 Negative": "Waited 45 minutes for cold food. Never coming back.",
        "😐 Neutral": "Decent food but the service was a bit slow. Ambiance was nice though.",
        "🍣 Great": "The sushi was fresh and the chef was very attentive. Loved it!",
        "💸 Overpriced": "Overpriced for what you get. The portions were tiny.",
    }

    st.markdown("#### 💬 Quick Sample Reviews")
    cols = st.columns(len(samples))
    selected_sample = ""
    for i, (col, (label, text)) in enumerate(zip(cols, samples.items())):
        with col:
            if st.button(label, key=f"sample_{i}", use_container_width=True):
                selected_sample = text

    review = st.text_area("✏️ Enter a customer review:", value=selected_sample, height=100,
                          placeholder="e.g., The food was amazing and arrived quickly!")

    if st.button("🔍 Analyze Sentiment", type="primary", use_container_width=True) and review.strip():
        with st.spinner("Analyzing sentiment..."):
            pipe = load_sentiment_pipeline(use_finetuned)
            result = pipe(review[:512])

        label = result[0]["label"]
        score = result[0]["score"]

        if "star" in label.lower():
            stars = int(label.split()[0])
        elif label.startswith("LABEL_"):
            stars = int(label.split("_")[1]) + 1
        else:
            stars = 3

        st.markdown("### 📈 Results")
        col1, col2, col3 = st.columns(3)
        col1.metric("Rating", "⭐" * stars)
        col2.metric("Stars", f"{stars}/5")
        col3.metric("Confidence", f"{score:.1%}")

        if stars >= 4:
            st.success(f"🟢 **Positive** — {stars} stars ({score:.1%} confidence)")
        elif stars == 3:
            st.warning(f"🟡 **Neutral** — {stars} stars ({score:.1%} confidence)")
        else:
            st.error(f"🔴 **Negative** — {stars} stars ({score:.1%} confidence)")

        try:
            all_results = pipe(review[:512], top_k=5)
            if isinstance(all_results, list) and len(all_results) > 1:
                import pandas as pd
                df = pd.DataFrame(all_results)
                df.columns = ["Label", "Score"]
                st.markdown("#### Distribution")
                st.bar_chart(df.set_index("Label"))
        except Exception:
            pass


# ══════════════════════════════════════════════════════
# ✍️ MENU TEXT GENERATOR (Admin Only)
# ══════════════════════════════════════════════════════
elif section == "✍️ Menu Text Generator":
    from utils.models import load_generation_pipeline

    st.markdown("""
    <div class="hero-banner" style="padding:30px;">
        <h1>✍️ Menu Description Generator</h1>
        <p>AI-powered creative copy for your menu & marketing</p>
    </div>
    """, unsafe_allow_html=True)

    dish_name = st.text_input("🍽️ Dish Name or Prompt",
                              placeholder="e.g., Grilled Salmon with Herbs")

    col1, col2, col3 = st.columns(3)
    max_length = col1.slider("Max Length", 50, 200, 100)
    temperature = col2.slider("Creativity", 0.3, 1.5, 0.8, 0.1)
    top_p = col3.slider("Top-p", 0.5, 1.0, 0.9, 0.05)

    template = st.selectbox("📝 Prompt Template", [
        "Menu Description",
        "Social Media Post",
        "Chef's Special Announcement"
    ])

    template_map = {
        "Menu Description": "Menu item: {dish}. A delightful",
        "Social Media Post": "🍽️ Exciting news from our restaurant! Introducing our new {dish} —",
        "Chef's Special Announcement": "Our chef proudly presents tonight's special: {dish}. This exquisite dish"
    }

    if st.button("✨ Generate Text", type="primary", use_container_width=True) and dish_name.strip():
        prompt = template_map[template].format(dish=dish_name)

        with st.spinner("Generating..."):
            gen = load_generation_pipeline()
            output = gen(prompt, max_length=max_length, temperature=temperature,
                         top_p=top_p, num_return_sequences=3, do_sample=True,
                         pad_token_id=gen.tokenizer.eos_token_id)

        st.markdown("### 📄 Generated Descriptions")
        for i, result in enumerate(output):
            text = result["generated_text"]
            last_period = text.rfind(".")
            if last_period > len(prompt):
                text = text[:last_period + 1]
            st.markdown(f"**Option {i+1}:**")
            st.info(text)


# ══════════════════════════════════════════════════════
# 🤖 AI ASSISTANT — BELLA (Main page chat with animated character)
# ══════════════════════════════════════════════════════
from rag.rag_chain import get_vector_store, answer_query

if "messages" not in st.session_state:
    st.session_state.messages = []

BELLA_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 140" width="100" height="115">
    <ellipse cx="60" cy="55" rx="42" ry="45" fill="#5C3317"/>
    <ellipse cx="60" cy="50" rx="38" ry="38" fill="#8B5E3C"/>
    <circle cx="60" cy="60" r="34" fill="#FFDFC4"/>
    <ellipse cx="60" cy="25" rx="28" ry="20" fill="white" stroke="#ddd" stroke-width="1"/>
    <rect x="32" y="30" width="56" height="8" rx="4" fill="white" stroke="#ddd" stroke-width="1"/>
    <circle cx="60" cy="12" r="5" fill="#e8c547"/>
    <ellipse cx="47" cy="58" rx="5" ry="6" fill="#2c1810"/>
    <ellipse cx="73" cy="58" rx="5" ry="6" fill="#2c1810"/>
    <circle cx="48.5" cy="56" r="2" fill="white"/>
    <circle cx="74.5" cy="56" r="2" fill="white"/>
    <line x1="42" y1="52" x2="40" y2="49" stroke="#2c1810" stroke-width="1.5"/>
    <line x1="45" y1="51" x2="44" y2="48" stroke="#2c1810" stroke-width="1.5"/>
    <line x1="75" y1="51" x2="76" y2="48" stroke="#2c1810" stroke-width="1.5"/>
    <line x1="78" y1="52" x2="80" y2="49" stroke="#2c1810" stroke-width="1.5"/>
    <ellipse cx="38" cy="68" rx="8" ry="5" fill="#FFB6C1" opacity="0.45"/>
    <ellipse cx="82" cy="68" rx="8" ry="5" fill="#FFB6C1" opacity="0.45"/>
    <path d="M 48 72 Q 60 84 72 72" stroke="#e8547c" stroke-width="2.5" fill="none" stroke-linecap="round"/>
    <path d="M 22 50 Q 15 65 25 85" stroke="#5C3317" stroke-width="4" fill="none" stroke-linecap="round"/>
    <path d="M 98 50 Q 105 65 95 85" stroke="#5C3317" stroke-width="4" fill="none" stroke-linecap="round"/>
    <path d="M 35 92 Q 60 88 85 92 L 90 130 Q 60 135 30 130 Z" fill="white" stroke="#ddd" stroke-width="1"/>
    <path d="M 50 95 L 50 120" stroke="#e8c547" stroke-width="2"/>
    <path d="M 70 95 L 70 120" stroke="#e8c547" stroke-width="2"/>
    <circle cx="60" cy="100" r="4" fill="#e8c547"/>
    <path d="M 35 95 Q 20 105 25 118" stroke="#FFDFC4" stroke-width="8" fill="none" stroke-linecap="round"/>
    <path d="M 85 95 Q 100 105 95 118" stroke="#FFDFC4" stroke-width="8" fill="none" stroke-linecap="round"/>
    <rect x="90" y="110" width="4" height="20" rx="2" fill="#8B7355" transform="rotate(15,92,120)"/>
    <ellipse cx="92" cy="108" rx="8" ry="5" fill="#999" transform="rotate(15,92,108)"/>
</svg>"""

# ── Sidebar: Bella avatar + clear chat ──
st.sidebar.markdown("---")
st.sidebar.markdown(f"""
<div style="text-align:center; padding: 8px 0;">
    <div style="display:inline-block; animation: bellaFloat 3s ease-in-out infinite;">
        {BELLA_SVG}
    </div>
    <div style="margin-top:4px;">
        <strong style="color:#e8547c; font-size:1em;">👩‍🍳 Bella</strong><br>
        <span style="font-size:0.75em; color:#666;">AI Assistant • <span style="color:#2ecc71;">● Online</span></span>
    </div>
</div>
<style>
    @keyframes bellaFloat {{
        0%, 100% {{ transform: translateY(0) rotate(-2deg); }}
        50% {{ transform: translateY(-8px) rotate(2deg); }}
    }}
</style>
""", unsafe_allow_html=True)
st.sidebar.caption("💬 Chat with Bella at the bottom of the page!")
if st.sidebar.button("🗑️ Clear Chat", use_container_width=True):
    st.session_state.messages = []
    st.rerun()

# ══════════════════════════════════════════════════════
# 💬 CHAT SECTION (Main page — compact, below all content)
# ══════════════════════════════════════════════════════
st.markdown("---")

# Header with Bella
col_bella, col_header = st.columns([1, 5])
with col_bella:
    st.markdown(f"""
    <div style="text-align:center; animation: bellaFloat 3s ease-in-out infinite;">
        {BELLA_SVG}
    </div>
    """, unsafe_allow_html=True)
with col_header:
    st.markdown("""
    <div style="padding: 10px 0;">
        <h3 style="margin:0; color:#0f3460;">👩‍🍳 Chat with Bella</h3>
        <p style="margin:2px 0; color:#666; font-size:0.9em;">
            <span style="display:inline-block;width:8px;height:8px;background:#2ecc71;border-radius:50%;margin-right:5px;"></span>
            Online — Ask me anything about Indo-Italian Restaurant!
        </p>
        <p style="margin:0; color:#999; font-size:0.8em;">Menu • Prices • Hours • Reservations • Dietary • Delivery • Offers & more</p>
    </div>
    """, unsafe_allow_html=True)

# Chat messages in a compact scrollable container
chat_box = st.container(height=350)
with chat_box:
    if not st.session_state.messages:
        st.session_state.messages = [
            {"role": "assistant", "content": "👋 **Ciao!** I'm **Bella**, your AI assistant at Indo-Italian Restaurant! 🍕🍝\n\nAsk me anything — menu, prices, hours, reservations, dietary options, delivery, offers & more!"}
        ]
    for msg in st.session_state.messages:
        with st.chat_message(msg["role"], avatar="👩‍🍳" if msg["role"] == "assistant" else "🧑"):
            st.markdown(msg["content"])

# Chat input — works perfectly on main page
if prompt := st.chat_input("💬 Ask Bella anything about Indo-Italian Restaurant..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user", avatar="🧑"):
        st.markdown(prompt)

    with st.chat_message("assistant", avatar="👩‍🍳"):
        with st.spinner("Bella is thinking... 🤔"):
            vs = get_vector_store()
            result = answer_query(prompt, vs)
        st.markdown(result['answer'])

    st.session_state.messages.append({
        "role": "assistant",
        "content": result['answer'],
    })
