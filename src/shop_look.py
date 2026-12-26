# -*- coding: utf-8 -*-
# The Vedika Edit: "Shop the look" (one full outfit, piece by piece) and gift-guide price tiers.
# Every button is a tagged Amazon SEARCH, never a product price or a claim about a product.
#   item = (role key, EN label, HI label, English search words)
#   role keys: outfit dupatta jewellery footwear bag layer extra
import urllib.parse

TAG = "thevedikaedit-21"

ROLE = {
    "outfit": ("Outfit", "आउटफ़िट"), "dupatta": ("Dupatta", "दुपट्टा"), "jewellery": ("Jewellery", "ज्वेलरी"),
    "footwear": ("Footwear", "फुटवियर"), "bag": ("Bag", "बैग"), "layer": ("Warm layer", "गर्म लेयर"), "extra": ("Also", "साथ में"),
    "jacket": ("Jacket", "जैकेट"), "her": ("For you", "आपके लिए"), "him": ("For him", "उनके लिए"), "kids": ("For the kids", "बच्चों के लिए"),
}

TXT = {
    "en": {"h": "Shop the look", "p": "One complete outfit, piece by piece. Each button opens an Amazon search, so pick the colour and size that suit you."},
    "hi": {"h": "पूरा लुक खरीदें", "p": "एक पूरा आउटफ़िट, एक-एक पीस करके। हर बटन अमेज़न सर्च खोलता है, इसलिए अपने हिसाब से रंग और साइज़ चुनें।"},
}

# key -> (EN look name, HI look name, [items])
LOOKS = {
    "kids-boy": ("A wedding look for a little boy that he can run around in", "शादी के लिए छोटे लड़के का लुक, जिसमें वो दौड़-भाग कर सके", [
        ("outfit", "Cotton silk kurta pajama", "कॉटन-सिल्क कुर्ता पजामा", "boys cotton silk kurta pajama set"),
        ("jacket", "Nehru jacket", "नेहरू जैकेट", "boys nehru jacket"),
        ("footwear", "Soft-sole mojaris", "मुलायम तले की मोजड़ी", "boys ethnic mojari"),
        ("layer", "Thermal inner set for winter", "सर्दी के लिए थर्मल इनर सेट", "kids thermal inner wear set"),
    ]),
    "kids-girl": ("A festive look for a little girl, easy to sit and play in", "छोटी बच्ची का त्योहारी लुक, जिसमें बैठना और खेलना आसान हो", [
        ("outfit", "Lehenga choli with an elastic waist", "इलास्टिक कमर वाला लहंगा चोली", "girls lehenga choli elastic waist"),
        ("footwear", "Soft juttis", "मुलायम जूती", "girls ethnic jutti"),
        ("extra", "Soft hair accessories", "बालों की मुलायम एक्सेसरी", "girls hair accessories set"),
        ("layer", "Light cardigan", "हल्का कार्डिगन", "girls cardigan"),
    ]),
    "couple-festive": ("A coordinated festive look for the family", "परिवार के लिए तालमेल वाला त्योहारी लुक", [
        ("her", "Maroon kurta set with dupatta", "दुपट्टे के साथ मैरून कुर्ता सेट", "maroon kurta set with dupatta women"),
        ("him", "Cream kurta pajama", "क्रीम कुर्ता पजामा", "men cream kurta pajama set"),
        ("him", "Maroon Nehru jacket", "मैरून नेहरू जैकेट", "men maroon nehru jacket"),
        ("kids", "Kids' kurta in maroon", "बच्चों का मैरून कुर्ता", "kids maroon kurta pajama set"),
        ("footwear", "Juttis for you", "आपके लिए जूती", "women ethnic jutti"),
    ]),
    "haldi": ("A yellow Haldi look you can sit and dance in", "हल्दी का पीला लुक, जिसमें आराम से बैठ और नाच सकें", [
        ("outfit", "Yellow kurta sharara set", "पीला कुर्ता शरारा सेट", "yellow kurta sharara set women"),
        ("jewellery", "Floral jewellery set", "फूलों वाला ज्वेलरी सेट", "floral jewellery set for haldi women"),
        ("footwear", "Flat juttis that wipe clean", "फ्लैट जूती", "women flat jutti ethnic"),
        ("bag", "Small potli bag", "छोटा पोटली बैग", "potli bag for women"),
    ]),
    "mehndi": ("A Mehndi look that keeps sleeves away from the henna", "मेहंदी का लुक, जिसमें आस्तीन मेहंदी से दूर रहे", [
        ("outfit", "Green sharara set, short sleeves", "हरा शरारा सेट, छोटी आस्तीन", "green sharara set women short sleeve"),
        ("jewellery", "Oxidised jhumkas", "ऑक्सीडाइज़्ड झुमके", "oxidised jhumka earrings for women"),
        ("footwear", "Slip-on ethnic flats", "बिना हाथ लगाए पहनने वाली फ्लैट चप्पल", "women slip on ethnic flats"),
        ("layer", "Embroidered shawl", "कढ़ाई वाली शॉल", "women embroidered shawl"),
        ("bag", "Potli bag", "पोटली बैग", "potli bag for women wedding"),
    ]),
    "sangeet": ("A Sangeet look that is easy to dance in", "संगीत का लुक, जिसमें नाचना आसान हो", [
        ("outfit", "Ankle-length anarkali", "एंकल-लेंथ अनारकली", "women anarkali gown ankle length"),
        ("jewellery", "Kundan jhumkas", "कुंदन झुमके", "gold plated kundan jhumka earrings"),
        ("footwear", "Block-heel ethnic sandals", "ब्लॉक हील एथनिक सैंडल", "women block heel ethnic sandals"),
        ("layer", "Short ethnic jacket", "छोटी एथनिक जैकेट", "women short ethnic jacket"),
        ("bag", "Potli bag", "पोटली बैग", "potli bag for women wedding"),
    ]),
    "wedding-guest": ("A wedding ceremony look for a guest", "शादी की रस्म में मेहमान के लिए लुक", [
        ("outfit", "Silk-blend saree", "सिल्क-ब्लेंड साड़ी", "silk blend saree for women wedding"),
        ("extra", "Readymade blouse", "रेडीमेड ब्लाउज़", "readymade saree blouse for women"),
        ("jewellery", "Kundan necklace set", "कुंदन नेकलेस सेट", "kundan necklace set with earrings"),
        ("footwear", "Embellished juttis", "सजावटी जूती", "women embellished jutti"),
        ("bag", "Wedding clutch", "शादी के लिए क्लच", "women wedding clutch"),
    ]),
    "lohri": ("A warm Lohri bonfire look", "लोहड़ी के अलाव का गर्म लुक", [
        ("outfit", "Maroon or black salwar suit", "मरून या काला सलवार सूट", "maroon salwar suit women full sleeve"),
        ("dupatta", "Phulkari dupatta", "फुलकारी दुपट्टा", "phulkari dupatta for women"),
        ("layer", "Thermal top and leggings", "थर्मल टॉप और लेगिंग", "women thermal top and leggings set"),
        ("jacket", "Short quilted jacket", "छोटी क्विल्टेड जैकेट", "women quilted jacket short"),
        ("jewellery", "Small jhumkas", "छोटे झुमके", "small jhumka earrings for women"),
        ("footwear", "Closed juttis", "बंद जूती", "women closed toe jutti"),
    ]),
    "sankranti": ("A yellow Makar Sankranti look for the kite day", "मकर संक्रांति पर पतंग वाले दिन का पीला लुक", [
        ("outfit", "Yellow cotton kurta set", "पीला कॉटन कुर्ता सेट", "yellow cotton kurta set for women"),
        ("dupatta", "Green or pink cotton dupatta", "हरा या गुलाबी कॉटन दुपट्टा", "green cotton dupatta for women"),
        ("layer", "Light cardigan", "हल्का कार्डिगन", "women light cardigan"),
        ("jewellery", "Oxidised studs", "ऑक्सीडाइज़्ड स्टड", "oxidised stud earrings for women"),
        ("footwear", "Flat juttis", "फ्लैट जूती", "women flat jutti ethnic"),
        ("extra", "Cotton cap for the terrace", "छत के लिए कॉटन टोपी", "women cotton cap"),
    ]),
    "republic-day": ("A simple Republic Day look in white", "गणतंत्र दिवस का सादा सफ़ेद लुक", [
        ("outfit", "White cotton kurta", "सफ़ेद कॉटन कुर्ता", "white cotton kurta for women"),
        ("dupatta", "Saffron or green dupatta", "केसरिया या हरा दुपट्टा", "saffron cotton dupatta women"),
        ("jewellery", "Small jhumkas", "छोटे झुमके", "small jhumka earrings for women"),
        ("layer", "Cream cardigan", "क्रीम कार्डिगन", "women cream cardigan"),
        ("footwear", "Comfortable juttis", "आरामदायक जूती", "women comfortable jutti"),
    ]),
    "christmas": ("A red party look for Christmas and New Year", "क्रिसमस और नए साल का लाल पार्टी लुक", [
        ("outfit", "Red velvet midi dress", "लाल वेलवेट मिडी ड्रेस", "red velvet midi dress women"),
        ("layer", "Black long coat", "काला लॉन्ग कोट", "women black long coat"),
        ("jewellery", "Gold-tone drop earrings", "गोल्ड-टोन ड्रॉप ईयररिंग", "gold tone drop earrings for women"),
        ("footwear", "Black ankle boots", "काले एंकल बूट", "women black ankle boots"),
        ("bag", "Black sling bag", "काला स्लिंग बैग", "women black sling bag"),
    ]),
    "office-winter": ("A layered winter office look", "सर्दियों में ऑफ़िस का लेयर वाला लुक", [
        ("layer", "Thin thermal top", "पतला थर्मल टॉप", "women thermal top"),
        ("outfit", "Full-sleeve high-neck top", "फुल-स्लीव हाई-नेक टॉप", "women high neck top full sleeve"),
        ("extra", "Straight trousers", "स्ट्रेट ट्राउज़र", "women straight formal trousers"),
        ("layer", "Blazer", "ब्लेज़र", "women blazer"),
        ("bag", "Office tote with zip", "ज़िप वाला ऑफ़िस टोट", "women office tote bag with zip"),
    ]),
    "chiffon-saree": ("The soft, single-colour chiffon saree look", "एक रंग वाली हल्की शिफॉन साड़ी का लुक", [
        ("outfit", "Plain chiffon saree", "प्लेन शिफॉन साड़ी", "plain chiffon saree solid colour"),
        ("extra", "Matching readymade blouse", "मैचिंग रेडीमेड ब्लाउज़", "readymade saree blouse for women"),
        ("extra", "Saree petticoat", "साड़ी पेटीकोट", "saree petticoat for women"),
        ("jewellery", "Small earrings", "छोटे ईयररिंग", "small stud earrings for women"),
        ("layer", "Plain shawl for the evening", "शाम के लिए प्लेन शॉल", "women plain shawl"),
    ]),
    "patiala": ("The bright patiala and short kurti look", "चमकीले पटियाला और छोटी कुर्ती का लुक", [
        ("outfit", "Bright patiala salwar", "चमकीली पटियाला सलवार", "patiala salwar for women"),
        ("extra", "White short kurti", "सफ़ेद छोटी कुर्ती", "white short kurti for women"),
        ("dupatta", "Printed scarf", "प्रिंटेड स्कार्फ़", "printed scarf for women"),
        ("footwear", "Flat juttis", "फ्लैट जूती", "women flat jutti ethnic"),
        ("bag", "Small backpack", "छोटा बैकपैक", "women small backpack"),
    ]),
    "winter-saree": ("A winter wedding saree look", "सर्दियों की शादी में साड़ी का लुक", [
        ("outfit", "Silk-blend saree", "सिल्क-ब्लेंड साड़ी", "silk blend saree for women wedding"),
        ("extra", "Full-sleeve velvet blouse", "फुल-स्लीव वेलवेट ब्लाउज़", "velvet saree blouse full sleeve"),
        ("layer", "Embroidered shawl", "कढ़ाई वाली शॉल", "women embroidered shawl"),
        ("footwear", "Closed juttis", "बंद जूती", "women closed toe jutti"),
        ("bag", "Potli bag", "पोटली बैग", "potli bag for women wedding"),
    ]),
    "winter-party": ("A warm winter party look", "सर्दियों की पार्टी का गर्म लुक", [
        ("outfit", "Velvet midi dress", "वेलवेट मिडी ड्रेस", "women velvet midi dress"),
        ("layer", "Long coat", "लॉन्ग कोट", "women long coat winter"),
        ("extra", "Warm tights", "गर्म टाइट्स", "women winter tights"),
        ("footwear", "Ankle boots", "एंकल बूट", "women ankle boots"),
        ("jewellery", "Statement earrings", "स्टेटमेंट ईयररिंग", "statement earrings for women party"),
    ]),
    "plain-set": ("One plain kurta set, dressed up for a festival", "एक प्लेन कुर्ता सेट, त्योहार के लिए सजाया हुआ", [
        ("outfit", "Plain kurta set", "प्लेन कुर्ता सेट", "plain kurta set women solid colour"),
        ("dupatta", "Embroidered dupatta", "कढ़ाई वाला दुपट्टा", "embroidered dupatta for women"),
        ("jewellery", "Jhumkas", "झुमके", "jhumka earrings for women"),
        ("footwear", "Juttis", "जूती", "women ethnic jutti mojari"),
        ("layer", "Long shrug", "लंबा श्रग", "women long shrug"),
    ]),
    "mustard-set": ("Mustard kurta set with a maroon dupatta", "मैरून दुपट्टे के साथ सरसों रंग का कुर्ता सेट", [
        ("outfit", "Mustard kurta set", "सरसों रंग का कुर्ता सेट", "mustard kurta set for women"),
        ("dupatta", "Maroon dupatta", "मैरून दुपट्टा", "maroon dupatta for women"),
        ("jewellery", "Gold-tone jhumkas", "गोल्ड-टोन झुमके", "gold plated jhumka earrings"),
        ("footwear", "Tan juttis", "टैन रंग की जूती", "women tan jutti"),
    ]),
    "festive": ("An easy festive look", "आसान त्योहारी लुक", [
        ("outfit", "Festive kurta set", "त्योहारी कुर्ता सेट", "festive kurta set with dupatta women"),
        ("jewellery", "Jhumkas", "झुमके", "jhumka earrings for women"),
        ("extra", "Bangles set", "चूड़ियों का सेट", "bangles set for women"),
        ("footwear", "Juttis", "जूती", "women ethnic jutti mojari"),
        ("bag", "Potli bag", "पोटली बैग", "potli bag for women"),
    ]),
    "office": ("A neat everyday office look", "रोज़ ऑफ़िस का साफ़-सुथरा लुक", [
        ("outfit", "Cotton straight kurta set", "कॉटन स्ट्रेट कुर्ता सेट", "cotton straight kurta set women office"),
        ("jewellery", "Small studs", "छोटे स्टड", "small stud earrings for women"),
        ("extra", "Simple analog watch", "सादी एनालॉग घड़ी", "women analog watch"),
        ("footwear", "Closed flats", "बंद फ्लैट", "women closed flat shoes"),
        ("bag", "Office tote with zip", "ज़िप वाला ऑफ़िस टोट", "women office tote bag with zip"),
    ]),
    "party": ("A party dress look", "पार्टी ड्रेस का लुक", [
        ("outfit", "Party wear dress", "पार्टी वियर ड्रेस", "women party wear dress"),
        ("jewellery", "Statement earrings", "स्टेटमेंट ईयररिंग", "statement earrings for women party"),
        ("footwear", "Block-heel sandals", "ब्लॉक हील सैंडल", "women block heel sandals"),
        ("bag", "Small clutch", "छोटा क्लच", "women party clutch"),
        ("layer", "Short jacket for the evening", "शाम के लिए छोटी जैकेट", "women short jacket"),
    ]),
    "basant": ("A yellow Basant Panchami look", "बसंत पंचमी का पीला लुक", [
        ("outfit", "Yellow kurta set", "पीला कुर्ता सेट", "yellow kurta set for women"),
        ("dupatta", "Pink or green dupatta", "गुलाबी या हरा दुपट्टा", "pink dupatta for women"),
        ("jewellery", "Gold-tone jhumkas", "गोल्ड-टोन झुमके", "gold plated jhumka earrings"),
        ("footwear", "Flat juttis", "फ्लैट जूती", "women flat jutti ethnic"),
        ("layer", "Cream shawl for the morning", "सुबह के लिए क्रीम शॉल", "women cream shawl"),
    ]),
    "valentine": ("A relaxed fusion date look", "डेट का आरामदायक फ़्यूज़न लुक", [
        ("outfit", "Red or pink short kurti", "लाल या गुलाबी छोटी कुर्ती", "red short kurti for women"),
        ("extra", "Straight-fit jeans", "स्ट्रेट-फ़िट जींस", "women straight fit jeans"),
        ("layer", "Short denim jacket", "छोटी डेनिम जैकेट", "women denim jacket"),
        ("jewellery", "Statement earrings", "स्टेटमेंट ईयररिंग", "statement earrings for women party"),
        ("bag", "Small sling bag", "छोटा स्लिंग बैग", "women small sling bag"),
    ]),
    "holi": ("A white Holi look that is easy to wash", "होली का सफ़ेद लुक, जो धोने में आसान हो", [
        ("outfit", "White cotton kurta", "सफ़ेद कॉटन कुर्ता", "white cotton kurta for women"),
        ("extra", "Cotton leggings", "कॉटन लेगिंग्स", "cotton leggings for women"),
        ("dupatta", "Bright bandhani dupatta", "चटक बंधनी दुपट्टा", "bandhani dupatta for women"),
        ("footwear", "Flip-flops with grip", "अच्छी पकड़ वाली चप्पल", "women flip flops"),
        ("extra", "Sunglasses", "धूप का चश्मा", "women sunglasses"),
    ]),
}

ARTICLE_LOOKS = {
    "kids-ethnic-wear-wedding-diwali-republic-day": ["kids-boy", "kids-girl"],
    "family-couple-matching-outfits-weddings-festivals": ["couple-festive"],
    "basant-panchami-yellow-outfit-ideas": ["basant"],
    "valentines-day-outfit-ideas-indian-fusion": ["valentine"],
    "holi-white-outfit-guide": ["holi"],
    "haldi-function-outfit-guide": ["haldi"],
    "mehndi-function-outfit-guide": ["mehndi"],
    "winter-sangeet-outfit-easy-to-dance": ["sangeet"],
    "wedding-guest-lehenga-saree-anarkali": ["wedding-guest"],
    "lohri-makar-sankranti-outfit-ideas": ["lohri", "sankranti"],
    "republic-day-26-january-outfit-ideas-women": ["republic-day"],
    "christmas-new-year-red-outfit-ideas": ["christmas"],
    "winter-office-outfit-layering-women": ["office-winter"],
    "get-the-look-bollywood-chiffon-saree": ["chiffon-saree"],
    "get-the-look-jab-we-met-geet-patiala-kurti": ["patiala"],
    "warm-saree-winter-wedding": ["winter-saree"],
    "winter-party-dress-stay-warm": ["winter-party"],
    "winter-party-wear-dress-designs": ["party"],
    "plain-kurta-set-four-ways": ["plain-set"],
    "colour-combinations-kurta-dupatta-jewellery": ["mustard-set"],
    "saree-comfort-all-day-wedding": ["wedding-guest"],
}

GUIDE_LOOKS = {
    "haldi-mehendi-outfit-under-1500": ["haldi"],
    "wedding-guest-outfit-under-3000": ["wedding-guest"],
    "festive-look-under-1500": ["festive"],
    "office-wear-under-4000": ["office"],
    "party-dress-under-1500": ["party"],
    "wedding-kurta-set-under-2000": ["festive"],
}

for _k in list(ARTICLE_LOOKS.values()) + list(GUIDE_LOOKS.values()):
    for _x in _k:
        assert _x in LOOKS, _x


def search_url(q, lo=None, hi=None):
    url = "https://www.amazon.in/s?k=" + urllib.parse.quote_plus(q)
    if lo is not None or hi is not None:
        rng = (str(lo * 100) if lo else "") + "-" + (str(hi * 100) if hi else "")
        url += "&rh=" + urllib.parse.quote("p_36:" + rng, safe="")
    return url + "&tag=" + TAG


# ---------------------------------------------------------------- gift guide tiers
# slug -> list of tiers: (lo rupees or None, hi rupees or None, EN heading, HI heading, [(EN label, HI label, query)])
GIFT_TXT = {
    "en": {"h": "Gift ideas by budget", "p": "Each button opens an Amazon search filtered to that price range. Check the live price, size and reviews there.",
           "under": "Under ₹{b}", "range": "₹{a} to ₹{b}"},
    "hi": {"h": "बजट के हिसाब से तोहफ़े", "p": "हर बटन उसी दाम की रेंज वाली अमेज़न सर्च खोलता है। ताज़ा कीमत, साइज़ और रिव्यू वहीं देखें।",
           "under": "₹{b} तक", "range": "₹{a} से ₹{b}"},
}

GIFTS = {
    "gift-ideas-for-husband-father-under-500-1000-2000": [
        (None, 500, [
            ("Leather wallet", "लेदर का बटुआ", "men leather wallet"),
            ("Woollen muffler", "ऊनी मफ़लर", "men woollen muffler"),
            ("Reversible belt", "दोनों तरफ़ वाली बेल्ट", "men reversible leather belt"),
            ("Cotton handkerchiefs", "कॉटन रूमाल", "men cotton handkerchief set"),
            ("Socks pack", "मोज़ों का पैक", "men socks pack"),
        ]),
        (500, 1000, [
            ("Cotton kurta", "कॉटन कुर्ता", "men cotton kurta"),
            ("Sleeveless sweater", "बिना बाँह का स्वेटर", "men sleeveless sweater"),
            ("Kolhapuri chappals", "कोल्हापुरी चप्पल", "men kolhapuri chappal"),
            ("Card holder", "कार्ड होल्डर", "men leather card holder"),
            ("Woollen cap and gloves", "ऊनी टोपी और दस्ताने", "men woollen cap and gloves set"),
        ]),
        (1000, 2000, [
            ("Men's analog watch", "पुरुषों की एनालॉग घड़ी", "men analog watch"),
            ("Nehru jacket", "नेहरू जैकेट", "men nehru jacket"),
            ("Kurta pajama set", "कुर्ता पजामा सेट", "men kurta pajama set"),
            ("Men's woollen shawl", "पुरुषों की ऊनी शॉल", "men woollen shawl"),
            ("Office backpack", "ऑफ़िस बैकपैक", "men laptop backpack"),
        ]),
    ],
    "gift-ideas-for-women-under-500-1000-2000": [
        (None, 500, [
            ("Oxidised jhumkas", "ऑक्सीडाइज़्ड झुमके", "oxidised jhumka earrings for women"),
            ("Printed stole or dupatta", "प्रिंटेड स्टोल या दुपट्टा", "printed stole for women"),
            ("Potli bag", "पोटली बैग", "potli bag for women"),
            ("Hair accessories set", "बालों की एक्सेसरी का सेट", "hair accessories set for women"),
            ("Jewellery organiser box", "ज्वेलरी रखने का बॉक्स", "jewellery organiser box for women"),
        ]),
        (500, 1000, [
            ("Woollen shawl or stole", "ऊनी शॉल या स्टोल", "women woollen shawl"),
            ("Cotton kurti", "कॉटन कुर्ती", "women cotton kurti"),
            ("Juttis", "जूती", "women ethnic jutti mojari"),
            ("Sling bag", "स्लिंग बैग", "women sling bag"),
            ("Kundan jhumkas", "कुंदन झुमके", "gold plated kundan jhumka earrings"),
        ]),
        (1000, 2000, [
            ("Women's analog watch", "महिलाओं की एनालॉग घड़ी", "women analog watch"),
            ("Kurta set with dupatta", "दुपट्टे वाला कुर्ता सेट", "women kurta set with dupatta"),
            ("Office or college tote", "ऑफ़िस या कॉलेज टोट बैग", "women office tote bag with zip"),
            ("Woollen cardigan", "ऊनी कार्डिगन", "women woollen cardigan"),
            ("Jewellery set with earrings", "ईयररिंग के साथ ज्वेलरी सेट", "jewellery set for women with earrings"),
        ]),
    ],
}


def gift_heading(lo, hi, lang):
    t = GIFT_TXT[lang]
    return t["under"].format(b=f"{hi:,}") if not lo else t["range"].format(a=f"{lo:,}", b=f"{hi:,}")
