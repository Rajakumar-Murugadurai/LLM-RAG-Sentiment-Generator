import os
import sys
import re

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from rag.document_loader import load_and_chunk
from rag.vector_store import VectorStore
from utils.models import load_embedding_model, answer_question

KB_DIR = os.path.join(os.path.dirname(__file__), "..", "knowledge_base")


def get_vector_store():
    """Build (or return cached) vector store from knowledge base."""
    embedding_model = load_embedding_model()
    vs = VectorStore(embedding_model)
    chunks = load_and_chunk(KB_DIR)
    vs.build_index(chunks)
    return vs


def format_chunk(text):
    """Format a raw chunk into clean, readable lines."""
    # Split into lines
    lines = text.split("\n")
    formatted_lines = []
    for line in lines:
        line = line.strip()
        if not line:
            continue
        # Skip decorative lines
        if re.match(r'^[=\-]+$', line):
            continue
        # Section headers
        if line.startswith("SECTION"):
            header = re.sub(r'^SECTION \d+:\s*', '', line)
            formatted_lines.append(f"### 📌 {header}")
            continue
        # Menu items (lines starting with -)
        if line.startswith("- "):
            item = line[2:].strip()
            # Format price: bold the price
            item = re.sub(r'— (₹[\d,]+)', r'— **\1**', item)
            # Also handle $ if any remain
            item = re.sub(r'— \$(\d+)', r'— **$\1**', item)
            formatted_lines.append(f"- {item}")
            continue
        # Category headers (e.g., "Appetizers:", "Pasta:")
        if re.match(r'^[A-Z][a-z]+.*:$', line):
            formatted_lines.append(f"\n**{line}**")
            continue
        # Regular text
        formatted_lines.append(line)

    return "\n".join(formatted_lines)


def is_availability_query(question):
    """Check if user is asking about availability of a specific item (not general questions)."""
    q = question.lower().strip().rstrip("?")

    # Exclude general/browsing questions — these are NOT availability checks
    general_patterns = [
        "what's on the menu", "whats on the menu", "what is on the menu",
        "show me the menu", "list the menu", "what do you have",
        "what do you serve", "what do you offer", "what's available",
        "what is available", "what all", "what are the", "what options",
        "what items", "tell me about", "show me", "list all",
        "what desserts", "what pizza", "what pasta", "what appetizers",
        "what seafood", "what beverages", "what drinks",
    ]
    if any(g in q for g in general_patterns):
        return False

    availability_patterns = [
        "available", "do you have ", "do you serve ", "is there ",
        "can i get ", "can i order ", "will be available",
        "do you offer ", "do you sell ", "do you make ",
        "is .* available", "have you got ", "looking for ",
        "want to order ", "i want "
    ]
    return any(p in q for p in availability_patterns if '.' not in p) or \
           any(re.search(p, q) for p in availability_patterns if '.' in p)


def extract_item_name(question):
    """Extract the food/item name from an availability question."""
    q = question.lower().strip().rstrip("?").strip()
    # Remove common question prefixes (longest first)
    prefixes = sorted([
        "is ", "are ", "do you have ", "do you serve ", "do you offer ",
        "can i get ", "can i order ", "will ", "is there ",
        "i want to order ", "i want ", "looking for ",
        "do you sell ", "do you make ", "have you got ",
    ], key=len, reverse=True)
    for prefix in prefixes:
        if q.startswith(prefix):
            q = q[len(prefix):]
            break
    # Remove common suffixes
    for suffix in [" available", " on the menu", " here", " today",
                   " will be available", " be available", " on your menu",
                   " in your menu", " in the menu"]:
        q = q.replace(suffix, "")
    q = q.strip()
    # If extracted name is too short or generic, skip
    if len(q) < 3 or q in ["the", "any", "some", "a", "an", "menu", "food", "dish"]:
        return ""
    return q


def check_item_in_context(item_name, context):
    """Check if a specific item is mentioned in the retrieved context."""
    context_lower = context.lower()
    item_lower = item_name.lower()

    # Direct match
    if item_lower in context_lower:
        return True

    # Check individual words (at least 2 significant words match)
    words = [w for w in item_lower.split() if len(w) > 2]
    if words:
        matches = sum(1 for w in words if w in context_lower)
        if matches >= len(words) * 0.6:
            return True

    return False


import random


def handle_chitchat(question):
    """Handle greetings, small talk, and casual conversation. Returns a response or None."""
    q = question.lower().strip().rstrip("?!.")

    # Greeting patterns
    greetings = ["hi", "hello", "hey", "hola", "ciao", "namaste", "hii", "hiii",
                 "good morning", "good afternoon", "good evening", "good night",
                 "hi bella", "hello bella", "hey bella", "hi there", "hello there"]
    if q in greetings or any(q.startswith(g) for g in greetings):
        responses = [
            "👋 **Ciao!** Welcome to Indo-Italian Restaurant! How can I help you today? 🍕\n\nYou can ask me about our menu, prices, hours, reservations, dietary options, delivery, or anything else!",
            "👋 **Hello there!** I'm Bella, your friendly AI assistant! 😊\n\nI'd love to help you — ask me about our dishes, timings, offers, or anything about the restaurant!",
            "👋 **Hey! Welcome!** So glad you're here! 🍝\n\nFeel free to ask me anything — menu items, prices, vegan options, delivery, reservations — I know it all!",
            "👋 **Namaste!** Welcome to Indo-Italian Restaurant! 🙏🍕\n\nHow can I assist you? I can help with menu, hours, bookings, dietary needs, and more!",
        ]
        return random.choice(responses)

    # How are you
    how_are_you = ["how are you", "how r u", "how are u", "how do you do",
                   "how's it going", "what's up", "wassup", "sup",
                   "how are you doing", "how are you bella", "how r u bella"]
    if q in how_are_you or any(q.startswith(h) for h in how_are_you):
        responses = [
            "😊 I'm doing great, thank you for asking! I'm always happy when I get to help our guests! 🍕\n\nWhat can I do for you today?",
            "😄 I'm wonderful! Just here waiting to help you with anything about Indo-Italian Restaurant! 🍝\n\nAsk me anything!",
            "🥰 Aww, thanks for asking! I'm fantastic — ready to serve you! What would you like to know?",
            "😊 I'm great! Chef Marco just made fresh pasta today, so the kitchen smells amazing! 🍝\n\nHow can I help you?",
        ]
        return random.choice(responses)

    # Thank you / Acknowledgements
    thanks = ["thank you", "thanks", "thank u", "thankyou", "thx", "ty",
              "thanks bella", "thank you bella", "thanks a lot", "much appreciated",
              "great", "ok", "okay", "cool", "nice", "got it", "alright",
              "perfect", "understood", "sure", "fine", "noted", "good",
              "awesome", "wonderful", "ohh", "oh ok", "oh okay", "ooh",
              "i see", "right", "yep", "yup", "yes", "no", "nope",
              "that's all", "that's it", "nothing else", "no more questions"]
    if q in thanks or any(q.startswith(t) for t in thanks):
        responses = [
            "😊 **Glad I could help!** Feel free to ask if you need anything else! 🍕",
            "🥰 **Happy to help!** Don't hesitate to come back anytime! Enjoy your meal! 🍝",
            "😄 **My pleasure!** Hope to see you at Indo-Italian Restaurant soon! 🍕✨",
            "💛 **Anytime!** That's what I'm here for! Let me know if there's anything else! 😊",
        ]
        return random.choice(responses)

    # Goodbye
    bye = ["bye", "goodbye", "see you", "see ya", "later", "bye bella",
           "goodbye bella", "take care", "good night", "gn", "cya"]
    if q in bye or any(q.startswith(b) for b in bye):
        responses = [
            "👋 **Arrivederci!** See you soon at Indo-Italian Restaurant! 🍕🍝\n\nHave a wonderful day! 😊",
            "👋 **Goodbye!** It was lovely chatting with you! Come visit us soon! 🍕✨",
            "😊 **Take care!** We'd love to see you at the restaurant! Ciao! 🇮🇹❤️",
            "👋 **Bye-bye!** Remember — we're always here to help! See you soon! 🍝💛",
        ]
        return random.choice(responses)

    # Who are you / What are you
    identity = ["who are you", "what are you", "what's your name", "whats your name",
                "tell me about yourself", "introduce yourself", "who is bella",
                "what can you do", "what do you do", "help"]
    if q in identity or any(q.startswith(i) for i in identity):
        return ("🤖 I'm **Bella**, the AI assistant for **Indo-Italian Restaurant**! 👩‍🍳\n\n"
                "I can help you with:\n"
                "- 📋 **Menu** — dishes, prices, ingredients\n"
                "- 🕐 **Hours** — opening times, happy hour\n"
                "- 📞 **Reservations** — how to book, private dining\n"
                "- 🥗 **Dietary Options** — vegan, gluten-free, halal, Jain\n"
                "- 🚗 **Delivery** — Swiggy, Zomato, fees\n"
                "- 🎁 **Loyalty Program** — rewards, birthday perks\n"
                "- 💳 **Payment** — UPI, cards, discounts\n\n"
                "Just type your question and I'll find the answer! 😊")

    # Compliments
    compliments = ["you're awesome", "you are awesome", "you're great", "you are great",
                   "good job", "nice", "amazing", "wonderful", "you're the best",
                   "you are the best", "love you", "i like you", "you're cool",
                   "awesome", "brilliant", "fantastic"]
    if q in compliments or any(c in q for c in compliments):
        responses = [
            "🥰 **Aww, thank you so much!** That made my day! You're pretty awesome too! 💛\n\nAnything else I can help with?",
            "😊 **That's so sweet!** I love helping our guests! You're wonderful! 🍕✨\n\nWhat else can I do for you?",
            "💛 **You're too kind!** I'm blushing! 😊 Let me know if you need anything else!",
        ]
        return random.choice(responses)

    # Jokes / Fun
    jokes = ["tell me a joke", "make me laugh", "say something funny", "joke",
             "tell a joke", "funny"]
    if q in jokes or any(j in q for j in jokes):
        responses = [
            "😄 Here's one: *Why did the tomato turn red?*\n\n...Because it saw the salad dressing! 🥗😂\n\nWant to hear about our Caprese Salad? It's ₹1,099! 🍅",
            "😂 *What do you call a fake noodle?*\n\n...An **impasta**! 🍝😄\n\nBut our pasta is 100% real and delicious! Check out our Pasta menu!",
            "🤣 *Why did the pizza maker go broke?*\n\n...Because he kept *cutting corners*! 🍕😄\n\nWe never cut corners — try our Margherita at ₹1,249!",
        ]
        return random.choice(responses)

    # ── Direct factual answers (common questions that RAG may struggle with) ──

    # Location / Address
    location_kw = ["location", "where are you", "address", "located", "where is",
                   "how to reach", "how to find", "directions", "which area",
                   "which city", "where do you", "place", "branch"]
    if any(kw in q for kw in location_kw):
        return ("📍 **Indo-Italian Restaurant** is located at:\n\n"
                "**Chennai District, TamilNadu** 🇮🇳\n\n"
                "- 📞 Phone: **+91-90000 90000**\n"
                "- 🌐 Website: **www.indoitalian.com**\n"
                "- 🅿️ Parking available (validated for diners)\n\n"
                "We're easy to find! Walk-ins welcome, but reservations recommended for weekends. 😊")

    # Hours / Timings
    hours_kw = ["opening hours", "closing time", "timing", "timings", "open time",
                "close time", "what time", "when do you open", "when do you close",
                "working hours", "business hours", "schedule"]
    if any(kw in q for kw in hours_kw):
        return ("🕐 **Our Opening Hours:**\n\n"
                "| Day | Hours |\n"
                "|-----|-------|\n"
                "| **Mon – Thu** | 11:00 AM – 9:30 PM |\n"
                "| **Fri – Sat** | 11:00 AM – 10:30 PM |\n"
                "| **Sunday** | 12:00 PM – 9:00 PM |\n\n"
                "- 🍽️ Lunch: 11:00 AM – 3:00 PM\n"
                "- 🌙 Dinner: 5:00 PM – Close\n"
                "- 🍸 Happy Hour: 4:00 PM – 6:00 PM (Weekdays) — **20% off** appetizers & cocktails!\n\n"
                "⚠️ Closed on Thanksgiving & Christmas Day.")

    # Contact / Phone
    contact_kw = ["phone number", "contact", "call", "phone", "mobile",
                  "how to contact", "reach you", "email", "website"]
    if any(kw in q for kw in contact_kw):
        return ("📞 **Contact Us:**\n\n"
                "- 📱 Phone: **+91-90000 90000**\n"
                "- 🌐 Website: **www.indoitalian.com**\n"
                "- 📧 Email: info@indoitalian.com\n"
                "- 📍 Location: Chennai District, TamilNadu\n\n"
                "For reservations: www.indoitalian.com/reservations or just call us! 😊")

    # Reservation / Booking
    reservation_kw = ["reservation", "book a table", "booking", "reserve", "book table",
                      "how to book", "make a reservation", "table for"]
    if any(kw in q for kw in reservation_kw):
        return ("📝 **How to Make a Reservation:**\n\n"
                "- 🌐 Online: **www.indoitalian.com/reservations**\n"
                "- 📞 Phone: **+91-90000 90000**\n"
                "- 🚶 Walk-ins welcome! (reservations recommended Fri & Sat)\n\n"
                "**Capacity:**\n"
                "- Main dining: up to **20 guests**\n"
                "- Private dining rooms: **10–30 guests** (book 2 weeks ahead, ₹16,999 deposit)\n"
                "- Catering: off-site events (min 25 guests)\n"
                "- Custom menus available 1 week prior 🍽️")

    # Delivery
    delivery_kw = ["delivery", "deliver", "home delivery", "order online",
                   "swiggy", "zomato", "takeout", "takeaway", "take away"]
    if any(kw in q for kw in delivery_kw):
        return ("🚗 **Delivery & Takeout:**\n\n"
                "- 📱 Order via phone or website\n"
                "- 🛵 Available on **Swiggy**, **Zomato** & our own service\n"
                "- 📍 Within **5-km radius**\n"
                "- 💰 Delivery fee: **₹99** (free for orders over ₹2,000)\n"
                "- ⏱️ Average time: **30–45 minutes**\n"
                "- ♻️ Eco-friendly packaging\n\n"
                "📞 Call: +91-90000 90000 or order at www.indoitalian.com")

    # Payment
    payment_kw = ["payment", "pay", "upi", "credit card", "debit card", "cash",
                  "google pay", "phonepe", "how to pay", "payment method",
                  "accept", "gift card"]
    if any(kw in q for kw in payment_kw):
        return ("💳 **Payment Options:**\n\n"
                "- 💵 Cash\n"
                "- 💳 All major credit/debit cards\n"
                "- 📱 **UPI**, **PhonePe**, **Google Pay**\n\n"
                "**Other Info:**\n"
                "- 🎁 Gift cards: ₹2,000 / ₹4,000 / ₹8,500\n"
                "- 💰 18% auto-gratuity for parties of 8+\n"
                "- 🎖️ 10% military & senior discount (with ID)\n"
                "- 🍷 Corkage fee: ₹1,699/bottle")

    # Loyalty Program
    loyalty_kw = ["loyalty", "rewards", "bella rewards", "points", "reward program",
                  "loyalty program", "birthday reward", "earn points"]
    if any(kw in q for kw in loyalty_kw):
        return ("🎁 **Bella Rewards Program:**\n\n"
                "- 💰 Earn **1 point per ₹10** spent\n"
                "- 🏆 100 points = **₹849 reward**\n"
                "- 🎂 Birthday: **Free dessert** during your birthday month!\n"
                "- 🆕 Early access to seasonal menu launches\n\n"
                "📝 Sign up at the restaurant or at **www.indoitalian.com/rewards**")

    # Opinion / Recommendation / Worth it questions
    opinion_kw = ["worth", "should i", "recommend", "good restaurant", "is it good",
                  "how is the food", "how's the food", "how is the restaurant",
                  "is it nice", "do you recommend", "best dish", "what should i order",
                  "what do you suggest", "suggestion", "must try", "popular dish",
                  "famous dish", "speciality", "specialty", "what's special",
                  "why should i", "worth visiting", "worth it", "good food",
                  "how is this place", "review", "rating", "is this restaurant good"]
    if any(kw in q for kw in opinion_kw):
        responses = [
            ("🌟 **Absolutely worth it!** Indo-Italian Restaurant is a premium dining experience! Here's why:\n\n"
             "⭐ **4.8/5 average rating** from our guests\n"
             "👨‍🍳 **Chef Marco Rossi** — trained in Florence, 15+ years experience\n"
             "🏆 **Award-winning** — Best Italian Restaurant 2024\n"
             "🍝 **Fresh handmade pasta** daily\n"
             "🔥 **Wood-fired pizzas** baked to perfection\n\n"
             "🌟 **Must-Try Dishes:**\n"
             "- 🍄 **Truffle Mushroom Risotto** — Our signature! (₹1,999)\n"
             "- 🦞 **Lobster Ravioli** — Handmade with saffron cream (₹2,399)\n"
             "- 🍕 **Paneer Tikka Pizza** — Our famous Indo-Italian fusion (₹1,399)\n"
             "- 🍝 **Butter Chicken Pasta** — Best of both worlds! (₹1,599)\n"
             "- 🍰 **Gulab Jamun Tiramisu** — Fusion dessert you can't miss! (₹949)\n\n"
             "🍸 **Pro Tip:** Visit during Happy Hour (4–6 PM weekdays) for **20% off** appetizers & cocktails!\n\n"
             "📞 Reserve now: **+91-90000 90000** | Walk-ins welcome! 😊"),
            ("🌟 **100% worth it!** Our guests love us — here's what makes us special:\n\n"
             "✅ Authentic Italian + unique **Indo-Italian Fusion** dishes\n"
             "✅ **Locally sourced** fresh ingredients every day\n"
             "✅ Beautiful ambiance — main dining, outdoor patio & private rooms\n"
             "✅ **120 seats** — perfect for dates, family, or celebrations\n"
             "✅ Halal-certified, vegan & gluten-free options available\n\n"
             "🔥 **Top Recommendations:**\n"
             "- **For Pasta Lovers:** Truffle Mushroom Risotto (₹1,999) 🍄\n"
             "- **For Pizza Fans:** Truffle Pizza (₹1,799) or BBQ Chicken Pizza (₹1,549) 🍕\n"
             "- **For Seafood:** Grilled Branzino (₹2,499) 🐟\n"
             "- **For Fusion:** Butter Chicken Pasta (₹1,599) or Dal Makhani Risotto (₹1,299) 🇮🇳🇮🇹\n\n"
             "We'd love to welcome you! 😊"),
        ]
        return random.choice(responses)

    # Pricing / Budget / Cost
    price_kw = ["expensive", "cheap", "affordable", "how much", "price range",
                "budget", "cost", "pricing", "average cost", "per person",
                "how costly", "is it pricey", "value for money"]
    if any(kw in q for kw in price_kw):
        return ("💰 **Price Guide at Indo-Italian Restaurant:**\n\n"
                "| Category | Price Range |\n"
                "|----------|------------|\n"
                "| 🥗 Appetizers | ₹499 – ₹1,499 |\n"
                "| 🍝 Pasta & Risotto | ₹1,099 – ₹2,399 |\n"
                "| 🍕 Pizza | ₹1,249 – ₹1,799 |\n"
                "| 🐟 Seafood | ₹1,799 – ₹2,599 |\n"
                "| 🇮🇳🇮🇹 Indo-Italian Fusion | ₹999 – ₹2,399 |\n"
                "| 🍰 Desserts | ₹549 – ₹949 |\n"
                "| ☕ Beverages | ₹249 – ₹1,299 |\n\n"
                "💡 **Average meal for 2:** ₹2,500 – ₹4,000\n"
                "🍸 **Happy Hour (4-6 PM):** 20% off appetizers & cocktails!\n"
                "🎖️ **10% discount** for military & seniors (with ID)\n"
                "🎁 **Bella Rewards:** Earn points on every order!")

    # Parking
    parking_kw = ["parking", "park", "where to park", "car park", "valet",
                  "two wheeler parking", "bike parking"]
    if any(kw in q for kw in parking_kw):
        return ("🅿️ **Parking Information:**\n\n"
                "Yes! We have parking available for our diners.\n"
                "- 🚗 Car parking in adjacent area (validated for diners)\n"
                "- 🏍️ Two-wheeler parking also available\n\n"
                "📍 Location: Chennai District, TamilNadu\n"
                "📞 Need directions? Call us: **+91-90000 90000**")

    # WiFi
    wifi_kw = ["wifi", "wi-fi", "internet", "free wifi"]
    if any(kw in q for kw in wifi_kw):
        return ("📶 **Yes, we offer complimentary WiFi!**\n\n"
                "Connect to our guest network when you visit.\n"
                "Ask your server for the password. 😊")

    # Kids / Family
    kids_kw = ["kids", "children", "family", "kid friendly", "child",
               "baby", "high chair", "family friendly", "kids menu"]
    if any(kw in q for kw in kids_kw):
        return ("👨‍👩‍👧‍👦 **We're family-friendly!**\n\n"
                "- 🧒 Children are always welcome!\n"
                "- 🍕 Kids love our Margherita Pizza (₹1,249) and Gelato (₹599)\n"
                "- 🪑 High chairs available\n"
                "- 🎂 Birthday celebrations — we provide a free dessert!\n"
                "- 🏡 Outdoor patio is great for families\n\n"
                "We seat 120 guests — perfect for family gatherings! 😊")

    # Dress code
    dress_kw = ["dress code", "what to wear", "formal", "casual dress",
                "attire", "dress up"]
    if any(kw in q for kw in dress_kw):
        return ("👔 **Dress Code:**\n\n"
                "We have a **smart casual** dress code.\n\n"
                "- ✅ Smart casual, semi-formal, or formal attire\n"
                "- ✅ Jeans with a nice top/shirt is fine\n"
                "- ❌ No beachwear, flip-flops, or gym clothes\n\n"
                "Come as you're comfortable — we want you to enjoy your evening! 😊")

    # Private dining / Events / Party
    party_kw = ["birthday", "party", "celebrate", "celebration", "anniversary",
                "private dining", "event", "corporate", "group dining",
                "special occasion", "catering"]
    if any(kw in q for kw in party_kw):
        return ("🎉 **Events & Celebrations:**\n\n"
                "We'd love to host your special occasion!\n\n"
                "- 🎂 **Birthday?** Free dessert with Bella Rewards membership!\n"
                "- 🥂 **Private Dining Rooms:** 10–30 guests\n"
                "  - Book 2 weeks ahead with ₹16,999 deposit\n"
                "- 🍽️ **Custom Menus** available 1 week prior\n"
                "- 🏢 **Corporate Events & Catering:** Min 25 guests\n"
                "- 👥 **Main Dining:** Parties up to 20 guests\n\n"
                "📞 Call to plan your event: **+91-90000 90000**")

    # Vegetarian / Vegan specific
    veg_kw = ["vegetarian", "veg option", "veg food", "veg dishes", "pure veg",
              "no meat", "without meat", "meatless"]
    if any(kw in q for kw in veg_kw):
        return ("🌱 **Vegetarian Options:**\n\n"
                "We have plenty of delicious vegetarian dishes!\n\n"
                "🍝 **Pasta:**\n"
                "- Truffle Mushroom Risotto ⭐ — ₹1,999\n"
                "- Penne Arrabbiata (Vegan) — ₹1,299\n"
                "- Gnocchi al Pesto — ₹1,399\n"
                "- Spaghetti Aglio e Olio (Vegan) — ₹1,099\n\n"
                "🍕 **Pizza:**\n"
                "- Margherita — ₹1,249\n"
                "- Vegetariana (Vegan cheese available) — ₹1,299\n"
                "- Quattro Formaggi — ₹1,499\n\n"
                "🇮🇳🇮🇹 **Indo-Italian Fusion:**\n"
                "- Paneer Tikka Pizza — ₹1,399\n"
                "- Dal Makhani Risotto — ₹1,299\n"
                "- Masala Arancini — ₹999\n"
                "- Malai Broccoli Pizza — ₹1,349\n\n"
                "🍰 All desserts are vegetarian! We also have Jain options (no onion/garlic) on request. 🙏")

    # Spicy food
    spicy_kw = ["spicy", "hot food", "chili", "chilli", "not too spicy",
                "mild", "spice level"]
    if any(kw in q for kw in spicy_kw):
        return ("🌶️ **Spice Levels:**\n\n"
                "We can adjust spice levels for most dishes! Just let your server know.\n\n"
                "🔥 **Spicy dishes we offer:**\n"
                "- Penne Arrabbiata (chili flakes) — ₹1,299\n"
                "- Diavola Pizza (spicy salami) — ₹1,449\n"
                "- Prawns Fra Diavolo (spicy tomato) — ₹2,299\n"
                "- Chicken Tikka Calzone — ₹1,499\n\n"
                "😌 **Mild favorites:**\n"
                "- Fettuccine Alfredo — ₹1,699\n"
                "- Margherita Pizza — ₹1,249\n"
                "- Panna Cotta — ₹749\n\n"
                "Just tell your server your spice preference! 😊")

    # Alcohol / Drinks / Bar
    alcohol_kw = ["alcohol", "beer", "wine list", "cocktail", "bar",
                  "liquor", "drink menu", "whiskey", "vodka", "rum",
                  "mocktail", "non alcoholic"]
    if any(kw in q for kw in alcohol_kw):
        return ("🍷 **Drinks at Indo-Italian Restaurant:**\n\n"
                "**🍸 Craft Cocktails:** ₹999 – ₹1,299\n"
                "**🍷 House Wine:** Glass ₹849 / Bottle ₹3,399\n"
                "**🍺 Beers:** Available on request\n"
                "**🍹 Virgin Mojito:** ₹449\n"
                "**☕ Espresso/Cappuccino:** ₹299/₹399\n"
                "**🥭 Mango Lassi:** ₹349\n"
                "**🍋 Fresh Lime Soda:** ₹249\n"
                "**🍵 Masala Chai Latte:** ₹349\n\n"
                "🍸 **Happy Hour:** 4–6 PM Weekdays — **20% off** cocktails & appetizers!\n"
                "🍷 Corkage fee for outside wine: ₹1,699/bottle")

    # Health & Safety / Hygiene
    hygiene_kw = ["hygiene", "clean", "safe", "health", "fssai",
                  "safety", "sanitize", "covid"]
    if any(kw in q for kw in hygiene_kw):
        return ("🏥 **Health & Safety:**\n\n"
                "Your safety is our top priority!\n\n"
                "- ✅ **A-Grade FSSAI** health inspection rating\n"
                "- 🧑‍🍳 Annual food safety training for all staff\n"
                "- 🌡️ Kitchen temperature logs every 2 hours\n"
                "- 🧴 Hand sanitizer stations at entrance & restrooms\n"
                "- 🏠 Enhanced cleaning & air purification systems\n\n"
                "Dine with confidence! 😊")

    # Discount / Offer / Deal
    discount_kw = ["discount", "offer", "deal", "coupon", "promo",
                   "promotion", "happy hour", "special offer", "combo"]
    if any(kw in q for kw in discount_kw):
        return ("🎯 **Current Offers & Discounts:**\n\n"
                "- 🍸 **Happy Hour:** 4–6 PM Weekdays — **20% off** appetizers & cocktails!\n"
                "- 🎖️ **10% off** for military & senior citizens (with valid ID)\n"
                "- 🚗 **Free delivery** on orders over ₹2,000\n"
                "- 🎁 **Bella Rewards:** Earn 1 point per ₹10 spent → 100 points = ₹849 reward\n"
                "- 🎂 **Birthday Month:** Free dessert for Bella Rewards members!\n\n"
                "📝 Sign up for Bella Rewards at **www.indoitalian.com/rewards**")

    # Allergen / Allergy
    allergy_kw = ["allergy", "allergen", "allergic", "nut allergy",
                  "gluten", "lactose", "intolerant", "celiac"]
    if any(kw in q for kw in allergy_kw):
        return ("⚠️ **Allergen Information:**\n\n"
                "We take allergies very seriously! Please inform your server.\n\n"
                "- 🌾 **Gluten-Free:** GF pasta available (+₹149). All risottos are naturally GF.\n"
                "- 🥜 **Nut-Free:** Most dishes are nut-free. Note: Gnocchi al Pesto has pine nuts.\n"
                "- 🥛 **Dairy-Free:** Several dishes can be modified.\n"
                "- 🌱 **Vegan:** Arrabbiata, Aglio e Olio, Vegetariana Pizza (vegan cheese)\n"
                "- 🍖 **Halal:** Chicken & lamb are halal-certified\n"
                "- 🙏 **Jain:** Select dishes without onion/garlic on request\n\n"
                "⚠️ Cross-contamination risk exists. Full allergen list available on request.")

    # About the chef
    chef_kw = ["chef", "who cooks", "head chef", "chef marco", "marco rossi",
               "cook", "kitchen"]
    if any(kw in q for kw in chef_kw):
        return ("👨‍🍳 **Meet Our Head Chef — Marco Rossi!**\n\n"
                "Chef Marco trained in **Florence, Italy** and brings over **15 years** "
                "of culinary expertise to every dish.\n\n"
                "🏆 Named **Chef of the Year** and leads our talented kitchen team.\n"
                "🍝 Every morning, he prepares **fresh pasta by hand**.\n"
                "🔥 His **wood-fired pizzas** are legendary!\n"
                "🇮🇳🇮🇹 He also created our unique **Indo-Italian Fusion** menu.\n\n"
                "The restaurant is owned by the **Rossi Family**, established in **2015**. 🍕")

    # Capacity / Seating
    seating_kw = ["capacity", "seat", "seating", "how many people",
                  "how big", "size", "accommodate", "outdoor", "patio",
                  "indoor", "table"]
    if any(kw in q for kw in seating_kw):
        return ("🪑 **Seating & Capacity:**\n\n"
                "We seat **120 guests** across:\n\n"
                "- 🏠 **Main Dining Room** — up to 20 guests per party\n"
                "- 🌿 **Outdoor Patio** — charming open-air seating\n"
                "- 🚪 **2 Private Dining Rooms** — 10–30 guests each\n\n"
                "Perfect for dates, family dinners, business meetings, or celebrations!\n"
                "📞 Book now: **+91-90000 90000**")

    return None


def answer_query(question, vector_store=None, k=3):
    """RAG pipeline: handle chitchat first, then retrieve and answer."""

    # ── Handle casual conversation first ──
    chitchat_response = handle_chitchat(question)
    if chitchat_response:
        return {
            "answer": chitchat_response,
            "found": True,
            "sources": [],
            "context_used": ""
        }

    if vector_store is None:
        vector_store = get_vector_store()

    # Retrieve relevant chunks
    results = vector_store.search(question, k=k)

    if not results:
        return {
            "answer": "❌ Sorry, I couldn't find any information about that. Please try asking about our menu, hours, reservations, or policies.",
            "found": False,
            "sources": [],
            "context_used": ""
        }

    context = "\n\n".join([r["text"] for r in results])
    avg_distance = sum(r["distance"] for r in results) / len(results)

    # If chunks are too far (irrelevant), return not found
    if avg_distance > 2.5:
        return {
            "answer": "❌ Sorry, I couldn't find information about that in our knowledge base. Please try rephrasing your question or ask about our menu, hours, reservations, dietary options, or policies.",
            "found": False,
            "sources": [],
            "context_used": context
        }

    # ── Handle availability questions ──
    if is_availability_query(question):
        item_name = extract_item_name(question)
        if item_name and not check_item_in_context(item_name, context):
            return {
                "answer": f"❌ Sorry, **{item_name.title()}** is not available on our menu.\n\nWe are an authentic Italian restaurant. Here's what we offer:\n\n"
                          f"🍝 **Pasta** — Risotto, Carbonara, Arrabbiata, Alfredo, Ravioli\n"
                          f"🍕 **Pizza** — Margherita, Quattro Formaggi, Prosciutto, Vegetariana\n"
                          f"🐟 **Seafood** — Branzino, Linguine, Salmon\n"
                          f"🥗 **Appetizers** — Bruschetta, Calamari, Caprese, Arancini\n"
                          f"🍰 **Desserts** — Tiramisu, Panna Cotta, Cannoli, Gelato\n\n"
                          f"Would you like to know more about any of these?",
                "found": True,
                "sources": [],
                "context_used": context
            }

    # Try extractive QA first for specific factual questions
    qa_result = answer_question(question, context)

    if qa_result["found"] and len(qa_result["answer"]) > 3:
        answer = qa_result["answer"].strip()
        # If answer is short and precise, return it directly
        if len(answer.split()) < 30:
            return {
                "answer": f"**{answer}**",
                "found": True,
                "sources": results,
                "context_used": context
            }

    # For broader questions or when QA fails, format the best chunk nicely
    best_chunk = results[0]["text"]
    formatted = format_chunk(best_chunk)

    # If the formatted result is too short, include second chunk too
    if len(formatted.strip()) < 100 and len(results) > 1:
        formatted += "\n\n" + format_chunk(results[1]["text"])

    return {
        "answer": f"Here's what I found:\n\n{formatted}",
        "found": True,
        "sources": results,
        "context_used": context
    }
