# The Vedika Edit: "Shop by budget" data.
# Each group = one kind of product, shown with three tagged Amazon search buttons:
#   Budget (under lo), Mid (lo to hi), Premium (above hi).  lo / hi are rupees.
# The buttons are Amazon searches with Amazon's own price filter (rh=p_36, in paise), never a product price.
#   key  : id used by ARTICLE_GROUPS / GUIDE_GROUPS below
#   cat  : Collection category it sits under (kurti saree coord dress jhumka bag jutti jacket)
#   q    : English search words sent to Amazon
import urllib.parse

TAG = "thevedikaedit-21"

GROUPS = [
    # key, cat, q, lo, hi, en name, hi name
    ("daily-kurti", "kurti", "women cotton kurti", 400, 900, "Daily cotton kurti", "रोज़ की कॉटन कुर्ती"),
    ("kurta-set", "kurti", "women kurta set with dupatta", 800, 2000, "Kurta set with dupatta", "दुपट्टे वाला कुर्ता सेट"),
    ("anarkali", "kurti", "women anarkali suit with dupatta", 1000, 2500, "Anarkali suit", "अनारकली सूट"),
    ("patiala", "kurti", "women patiala salwar suit", 800, 2000, "Patiala salwar suit", "पटियाला सलवार सूट"),
    ("sharara-set", "kurti", "women kurta sharara set", 1000, 2500, "Kurta sharara set", "कुर्ता शरारा सेट"),
    ("haldi-set", "kurti", "yellow kurta sharara set women", 1000, 2500, "Yellow set for Haldi", "हल्दी के लिए पीला सेट"),
    ("velvet-kurta", "kurti", "women velvet kurta set", 1200, 3000, "Velvet kurta set", "वेलवेट कुर्ता सेट"),
    ("woollen-kurti", "kurti", "women woollen kurti", 700, 1500, "Woollen kurti", "ऊनी कुर्ती"),
    ("plus-kurti", "kurti", "plus size kurti for women", 500, 1200, "Plus-size kurti", "प्लस साइज़ कुर्ती"),
    ("palazzo", "kurti", "women palazzo pants", 400, 900, "Palazzo and pants for kurti", "कुर्ती के लिए पलाज़ो और पैंट"),
    ("yellow-kurta", "kurti", "yellow kurta set for women", 800, 2000, "Yellow kurta set", "पीला कुर्ता सेट"),
    ("white-kurta", "kurti", "white cotton kurta set for women", 600, 1500, "White cotton kurta set", "सफ़ेद कॉटन कुर्ता सेट"),
    ("dupatta", "kurti", "women dupatta", 300, 800, "Dupatta", "दुपट्टा"),
    ("phulkari", "kurti", "phulkari dupatta for women", 400, 1200, "Phulkari dupatta", "फुलकारी दुपट्टा"),
    ("cotton-saree", "saree", "cotton saree for women daily wear", 700, 1500, "Daily cotton saree", "रोज़ की कॉटन साड़ी"),
    ("rtw-saree", "saree", "ready to wear saree for women", 1000, 2500, "Ready-to-wear saree", "रेडी-टू-वियर साड़ी"),
    ("chiffon-saree", "saree", "chiffon saree for women", 700, 1800, "Chiffon saree", "शिफॉन साड़ी"),
    ("silk-saree", "saree", "banarasi silk saree for women", 1500, 4000, "Banarasi and silk saree", "बनारसी और सिल्क साड़ी"),
    ("yellow-saree", "saree", "mustard yellow saree for women", 800, 2500, "Yellow saree", "पीली साड़ी"),
    ("blouse", "saree", "readymade saree blouse for women", 400, 1000, "Readymade saree blouse", "रेडीमेड साड़ी ब्लाउज़"),
    ("lehenga", "saree", "lehenga choli for women", 1500, 4000, "Lehenga choli", "लहंगा चोली"),
    ("coord", "coord", "women co-ord set", 800, 2000, "Co-ord set", "को-ऑर्ड सेट"),
    ("winter-coord", "coord", "women winter co-ord set", 1000, 2500, "Winter co-ord set", "सर्दियों का को-ऑर्ड सेट"),
    ("night-suit", "coord", "women cotton night suit", 600, 1200, "Night suit", "नाइट सूट"),
    ("party-dress", "dress", "women party wear dress", 800, 2000, "Party dress", "पार्टी ड्रेस"),
    ("velvet-dress", "dress", "women velvet dress", 1000, 2500, "Velvet dress", "वेलवेट ड्रेस"),
    ("casual-dress", "dress", "women midi dress", 600, 1500, "Everyday midi dress", "रोज़ की मिडी ड्रेस"),
    ("oxidised-jhumka", "jhumka", "oxidised jhumka earrings for women", 300, 700, "Oxidised jhumka", "ऑक्सीडाइज़्ड झुमका"),
    ("kundan-jhumka", "jhumka", "gold plated kundan jhumka earrings", 500, 1500, "Gold-tone and kundan jhumka", "गोल्ड-टोन और कुंदन झुमका"),
    ("clip-earrings", "jhumka", "clip on earrings for women without piercing", 300, 700, "Clip-on earrings", "क्लिप वाले ईयररिंग"),
    ("watch", "jhumka", "women analog watch", 1000, 3000, "Women's watch", "महिलाओं की घड़ी"),
    ("tote", "bag", "women office tote bag with zip", 800, 2000, "Office and college tote", "ऑफ़िस और कॉलेज टोट बैग"),
    ("potli", "bag", "potli bag for women wedding", 500, 1200, "Potli and clutch for weddings", "शादी के लिए पोटली और क्लच"),
    ("jutti", "jutti", "women ethnic jutti mojari", 500, 1200, "Jutti and mojari", "जूती और मोजड़ी"),
    ("flats", "jutti", "women flat sandals", 500, 1200, "Flat sandals", "फ्लैट सैंडल"),
    ("boots", "jutti", "women ankle boots", 1000, 2500, "Ankle boots", "एंकल बूट"),
    ("jacket", "jacket", "women winter jacket", 1200, 3000, "Winter jacket", "विंटर जैकेट"),
    ("long-coat", "jacket", "women long coat winter", 1500, 3500, "Long coat", "लॉन्ग कोट"),
    ("shawl", "jacket", "women woollen shawl", 600, 1500, "Shawl and stole", "शॉल और स्टोल"),
    ("cardigan", "jacket", "women woollen cardigan", 700, 1500, "Cardigan", "कार्डिगन"),
    ("shrug", "jacket", "women long shrug", 500, 1200, "Shrug", "श्रग"),
    ("thermals", "jacket", "women thermal top and leggings set", 500, 1000, "Thermal inner wear", "थर्मल इनर वियर"),
    # Family section (shown only on the Family articles, not in the Collection list)
    ("boys-kurta", "kurti", "boys kurta pajama set", 500, 1200, "Boys' kurta pajama set", "लड़कों का कुर्ता पजामा सेट"),
    ("boys-nehru", "jacket", "boys kurta pajama with nehru jacket", 700, 1500, "Boys' kurta with Nehru jacket", "नेहरू जैकेट वाला लड़कों का कुर्ता सेट"),
    ("girls-lehenga", "saree", "girls lehenga choli", 700, 1800, "Girls' lehenga choli", "लड़कियों का लहंगा चोली"),
    ("girls-sharara", "kurti", "girls kurta sharara set", 600, 1500, "Girls' kurta sharara set", "लड़कियों का कुर्ता शरारा सेट"),
    ("kids-jutti", "jutti", "kids ethnic jutti", 300, 800, "Kids' juttis", "बच्चों की जूती"),
    ("men-kurta", "kurti", "men cotton kurta pajama set", 600, 1500, "Men's kurta pajama set", "पुरुषों का कुर्ता पजामा सेट"),
    ("nehru-jacket", "jacket", "men nehru jacket", 800, 2000, "Men's Nehru jacket", "पुरुषों की नेहरू जैकेट"),
]
BY_KEY = {g[0]: g for g in GROUPS}
# Occasion groups shown only on their articles, not in the Collection "Shop by budget" list.
ARTICLE_ONLY = {"phulkari", "yellow-kurta", "white-kurta", "yellow-saree",
                "boys-kurta", "boys-nehru", "girls-lehenga", "girls-sharara", "kids-jutti", "men-kurta", "nehru-jacket"}

# Default groups for an article whose slug is not listed below (by its "cat").
CAT_DEFAULT = {"kurti": ["daily-kurti", "kurta-set"], "saree": ["cotton-saree", "rtw-saree"], "coord": ["coord"],
               "dress": ["party-dress"], "jhumka": ["oxidised-jhumka", "kundan-jhumka"], "bag": ["tote", "potli"],
               "jutti": ["jutti"], "jacket": ["jacket", "shawl"]}

ARTICLE_GROUPS = {
    "kids-ethnic-wear-wedding-diwali-republic-day": ["boys-kurta", "boys-nehru", "girls-lehenga", "girls-sharara", "kids-jutti"],
    "family-couple-matching-outfits-weddings-festivals": ["kurta-set", "men-kurta", "nehru-jacket", "boys-kurta"],
    "basant-panchami-yellow-outfit-ideas": ["yellow-kurta", "yellow-saree", "dupatta"],
    "valentines-day-outfit-ideas-indian-fusion": ["party-dress", "casual-dress", "coord"],
    "holi-white-outfit-guide": ["white-kurta", "palazzo", "flats"],
    "kurti-neckline-sleeve-guide": ["daily-kurti", "kurta-set"],
    "saree-for-beginners": ["rtw-saree", "cotton-saree", "blouse"],
    "wedding-guest-lehenga-saree-anarkali": ["lehenga", "silk-saree", "anarkali"],
    "fabric-guide-cotton-rayon-georgette": ["daily-kurti", "kurta-set"],
    "plain-kurta-set-four-ways": ["kurta-set", "palazzo", "dupatta"],
    "jutti-size-fit-break-in": ["jutti"],
    "wash-store-woollens-at-home": ["cardigan", "shawl"],
    "winter-party-dress-stay-warm": ["party-dress", "velvet-dress", "long-coat"],
    "wedding-bag-potli-clutch-sling": ["potli"],
    "velvet-kurta-set-buying-care": ["velvet-kurta"],
    "wear-heavy-earrings-comfortably": ["kundan-jhumka", "oxidised-jhumka"],
    "mehndi-function-outfit-guide": ["sharara-set", "potli"],
    "warm-saree-winter-wedding": ["silk-saree", "shawl", "blouse"],
    "artificial-jewellery-care-storage": ["kundan-jhumka", "oxidised-jhumka"],
    "office-college-tote-bag-guide": ["tote"],
    "winter-jacket-buying-guide-women": ["jacket", "long-coat"],
    "winter-co-ord-set-guide": ["winter-coord", "coord"],
    "woollen-kurti-buying-guide": ["woollen-kurti"],
    "dress-length-guide-mini-midi-maxi": ["casual-dress", "party-dress"],
    "saree-blouse-fit-neck-sleeve-guide": ["blouse"],
    "jewellery-according-to-neckline": ["kundan-jhumka", "oxidised-jhumka"],
    "haldi-function-outfit-guide": ["haldi-set"],
    "winter-night-suit-fabric-guide": ["night-suit"],
    "winter-office-outfit-layering-women": ["long-coat", "cardigan", "tote"],
    "christmas-new-year-red-outfit-ideas": ["party-dress", "velvet-dress"],
    "winter-sangeet-outfit-easy-to-dance": ["sharara-set", "lehenga"],
    "how-to-style-shawl-with-suit-saree": ["shawl"],
    "winter-footwear-with-ethnic-wear": ["boots", "jutti"],
    "saree-comfort-all-day-wedding": ["rtw-saree", "blouse", "flats"],
    "jhumka-without-piercing": ["clip-earrings"],
    "winter-party-wear-dress-designs": ["party-dress", "velvet-dress"],
    "saree-history-ancient-to-modern": ["cotton-saree", "silk-saree"],
    "lehenga-history-ancient-to-modern": ["lehenga"],
    "get-the-look-bollywood-chiffon-saree": ["chiffon-saree", "blouse"],
    "jutti-mojari-history-ancient-to-modern": ["jutti"],
    "lohri-makar-sankranti-outfit-ideas": ["phulkari", "woollen-kurti", "yellow-kurta", "thermals"],
    "jhumka-history-ancient-to-modern": ["oxidised-jhumka", "kundan-jhumka"],
    "thermals-under-kurti-suit-saree": ["thermals"],
    "dupatta-history-ancient-to-modern": ["dupatta", "kurta-set"],
    "pack-outfits-wedding-trip-winter": ["kurta-set", "shawl", "potli"],
    "banarasi-brocade-history-ancient-to-modern": ["silk-saree"],
    "colour-combinations-kurta-dupatta-jewellery": ["kurta-set", "dupatta"],
    "kashmir-shawl-pashmina-history-ancient-to-modern": ["shawl"],
    "mix-and-match-ethnic-wardrobe-new-year": ["kurta-set", "palazzo"],
    "salwar-kameez-history-ancient-to-modern": ["patiala", "anarkali"],
    "republic-day-26-january-outfit-ideas-women": ["daily-kurti", "kurta-set"],
    "kurta-kurti-history-ancient-to-modern": ["daily-kurti", "kurta-set"],
    "get-the-look-jab-we-met-geet-patiala-kurti": ["patiala"],
}

GUIDE_GROUPS = {
    "wedding-kurta-set-under-2000": ["kurta-set", "anarkali"],
    "college-kurti-under-500": ["daily-kurti"],
    "office-wear-under-4000": ["kurta-set", "tote"],
    "winter-layering-shrug-guide": ["shrug", "cardigan"],
    "how-to-choose-jhumkas": ["oxidised-jhumka", "kundan-jhumka"],
    "saree-under-1000": ["cotton-saree", "rtw-saree"],
    "ethnic-wear-footwear-jutti-sandals": ["jutti", "flats"],
    "co-ord-set-styling": ["coord"],
    "festive-look-under-1500": ["kurta-set", "sharara-set"],
    "party-dress-under-1500": ["party-dress"],
    "wedding-guest-outfit-under-3000": ["lehenga", "anarkali", "silk-saree"],
    "winter-cardigan-sweater-under-1000": ["cardigan"],
    "women-watches-under-2000": ["watch"],
    "cotton-saree-daily-wear-under-1500": ["cotton-saree"],
    "daily-wear-flats-sandals-under-800": ["flats"],
    "kurta-set-with-dupatta-under-1500": ["kurta-set"],
    "haldi-mehendi-outfit-under-1500": ["haldi-set", "sharara-set"],
    "plus-size-kurti-under-1000": ["plus-kurti"],
    "winter-jacket-shawl-under-1500": ["jacket", "shawl"],
    "cotton-night-suit-under-700": ["night-suit"],
    "palazzo-leggings-pants-for-kurti": ["palazzo"],
    "oxidised-jewellery-under-500": ["oxidised-jhumka"],
}

TXT = {
    "en": {"h": "Shop by budget", "p": "Three price levels for each kind of piece. Each button opens an Amazon search filtered to that price range; check the live price, size chart and reviews there.",
           "bands": ("Budget", "Mid-range", "Premium"), "under": "under ₹{a}", "range": "₹{a} to ₹{b}", "over": "₹{a} and up"},
    "hi": {"h": "बजट के हिसाब से खरीदें", "p": "हर तरह के पीस के लिए दाम के तीन स्तर। हर बटन उसी दाम की रेंज वाली अमेज़न सर्च खोलता है; ताज़ा कीमत, साइज़ चार्ट और रिव्यू वहीं देखें।",
           "bands": ("बजट में", "मिड-रेंज", "प्रीमियम"), "under": "₹{a} तक", "range": "₹{a} से ₹{b}", "over": "₹{a} से ऊपर"},
}


def _r(n):
    return f"{n:,}"


def band_links(key):
    """[(band_id, rupee_label_parts, url)] for one group: budget / mid / premium."""
    _, _, q, lo, hi, _, _ = BY_KEY[key]
    out = []
    for bid, rng in (("budget", f"-{lo * 100}"), ("mid", f"{lo * 100}-{hi * 100}"), ("premium", f"{hi * 100}-")):
        url = ("https://www.amazon.in/s?k=" + urllib.parse.quote_plus(q) + "&rh=" + urllib.parse.quote("p_36:" + rng, safe="")
               + "&tag=" + TAG)
        out.append((bid, url))
    return out


def label(key, i, lang):
    _, _, _, lo, hi, _, _ = BY_KEY[key]
    t = TXT[lang]
    price = (t["under"].format(a=_r(lo)), t["range"].format(a=_r(lo), b=_r(hi)), t["over"].format(a=_r(hi)))[i]
    return f"{t['bands'][i]}: {price}"


def groups_for_article(slug, cat):
    keys = ARTICLE_GROUPS.get(slug) or CAT_DEFAULT.get(cat, [])
    for k in keys:
        assert k in BY_KEY, k
    return keys


def groups_for_guide(slug):
    keys = GUIDE_GROUPS.get(slug, [])
    for k in keys:
        assert k in BY_KEY, k
    return keys
