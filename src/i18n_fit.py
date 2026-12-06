# -*- coding: utf-8 -*-
# Fit Studio: text for English and Hindi.

GARMENT_Q = {  # Amazon search terms (English works best for search)
    "kurti_straight": "straight kurti for women", "kurti_aline": "a line kurti for women",
    "anarkali": "anarkali kurta for women", "dress": "fit and flare dress for women",
    "saree": "saree for women", "coord": "co-ord set for women",
}
COLOUR_HEX = ["#8E1B3A", "#0B5A3D", "#1E2A5E", "#D9A21B", "#F4B6A0", "#A8D8C0", "#AFC8E8", "#25232B"]
COLOUR_Q = ["maroon", "bottle green", "navy blue", "mustard", "peach", "mint green", "sky blue", "black"]
SKIN_HEX = ["#F3D2B3", "#E0A97D", "#C68642", "#8D5524"]
GARMENT_IDS = ["kurti_aline", "kurti_straight", "anarkali", "dress", "saree", "coord"]
SHAPE_IDS = ["slim", "average", "curvy", "plus"]

FIT = {
    "en": {
        "nav": "Fit Studio",
        "title": "Fit Studio: Preview Dress Cut and Colour",
        "desc": "Pick a body shape, dress style, colour and length to preview the silhouette on a dummy, get styling tips and find the style on Amazon.in.",
        "label": "Fit Studio", "h1": "Preview the Cut Before You Buy",
        "intro": "Not sure how a cut will look on you? Pick a body shape, a style, a colour and a length, and see the silhouette on a simple dummy. It's an illustration to help you imagine the look, not a try-on of a real product.",
        "lab": {"shape": "Body shape", "g": "Style", "col": "Colour", "len": "Length", "sl": "Sleeves", "skin": "Skin tone"},
        "shapes": ["Slim", "Average", "Curvy", "Plus-size"],
        "garments": ["A-line kurti", "Straight kurti", "Anarkali", "Fit & flare dress", "Saree", "Co-ord set"],
        "colours": ["Maroon", "Bottle green", "Navy", "Mustard", "Peach", "Mint", "Sky blue", "Black"],
        "lens": ["Short", "Mid", "Long"], "sls": ["Sleeveless", "Short", "3/4"],
        "skins": ["Fair", "Light brown", "Medium brown", "Deep brown"],
        "disclaimer": "This is a simple illustration. Real fit depends on the brand's size chart and the fabric. It is not a try-on of any specific product.",
        "buy": "Find this style on Amazon", "tips_h": "Tips for your selection", "stage_label": "Dummy preview",
        "gnotes": {
            "kurti_straight": "Clean, simple lines. Pair with palazzo, straight pants or jeans.",
            "kurti_aline": "Fitted on top and flared below. It suits most body shapes and is easy to move in.",
            "anarkali": "Fitted till the waist and flared below, good for functions. A big flare adds volume, so keep the top simple.",
            "dress": "Defines the waist and flares into a skirt. Check the waist measurement on the size chart.",
            "saree": "The drape works on every shape. Light fabrics like cotton or georgette fall more smoothly than stiff ones.",
            "coord": "A matching top and palazzo gives a ready look. Check the top and bottom sizes separately.",
        },
        "advice": {
            "slim": ("Slim: add shape and volume", ["Layers, ruffles and gathers add dimension.", "A-line and flared cuts add volume at the hip.", "Horizontal stripes and light colours add width.", "A belt or dupatta at the waist adds definition."]),
            "average": ("Average: most cuts work", ["Straight and A-line kurtis both look balanced.", "You can wear most necklines and lengths.", "Choose by occasion and comfort rather than worrying about fit.", "Try one statement element: a print, sleeve or neckline."]),
            "curvy": ("Curvy: define the waist", ["Fit-and-flare and wrap styles show off the waist.", "A-line kurtis skim comfortably over the hip.", "Stretch fabric, or a little extra ease in size, adds comfort.", "V and scoop necklines balance the bust."]),
            "plus": ("Plus-size: comfort and clean lines", ["A-line, anarkali and straight cuts with a little ease look elegant and are easy to move in.", "Vertical prints and solid, deeper colours create long, clean lines.", "Mid to long lengths feel comfortable and balanced.", "Check garment measurements, not just S, M, L, and search 'plus size' to find wider size ranges."]),
        },
        "advice_note": "These are style suggestions, not rules. Wear what you feel good in.",
        "all_h": "Styling tips by body shape",
        "faq_h": "Questions",
        "faq": [("Is this a virtual try-on?", "No. It's a simple illustration that helps you imagine cut, length and colour. For real fit, check the size chart and fabric."),
                ("Which body shape should I pick?", "Pick the closest one. For the right size, take your own measurements first.")],
        "size_link": "Read our guide: how to measure yourself",
        "banner_label": "New", "banner_h": "Fit Studio: preview the cut",
        "banner_p": "Pick a body shape, style and colour to see the silhouette on a dummy, then find it on Amazon.",
        "banner_btn": "Try it", "plus_q": "plus size",
    },
    "hi": {
        "nav": "फिट स्टूडियो",
        "title": "फिट स्टूडियो: ड्रेस का कट और रंग पहले देखें",
        "desc": "बॉडी शेप, ड्रेस स्टाइल, रंग और लंबाई चुनकर डमी पर सिल्हूट देखें, स्टाइलिंग टिप्स पाएँ और वही स्टाइल Amazon.in पर ढूँढें।",
        "label": "फिट स्टूडियो", "h1": "खरीदने से पहले कट देखें",
        "intro": "पक्का नहीं कि कोई कट आप पर कैसा लगेगा? बॉडी शेप, स्टाइल, रंग और लंबाई चुनें और एक साधारण डमी पर सिल्हूट देखें। यह लुक की कल्पना करने में मदद के लिए एक इलस्ट्रेशन है, किसी असली प्रोडक्ट का ट्राई-ऑन नहीं।",
        "lab": {"shape": "बॉडी शेप", "g": "स्टाइल", "col": "रंग", "len": "लंबाई", "sl": "स्लीव्स", "skin": "स्किन टोन"},
        "shapes": ["स्लिम", "एवरेज", "कर्वी", "प्लस-साइज़"],
        "garments": ["A-लाइन कुर्ती", "स्ट्रेट कुर्ती", "अनारकली", "फिट एंड फ्लेयर ड्रेस", "साड़ी", "को-ऑर्ड सेट"],
        "colours": ["मरून", "बॉटल ग्रीन", "नेवी", "मस्टर्ड", "पीच", "मिंट", "स्काई ब्लू", "काला"],
        "lens": ["छोटी", "मीडियम", "लंबी"], "sls": ["बिना बाजू", "छोटी बाजू", "3/4 बाजू"],
        "skins": ["गोरा", "हल्का गेहुँआ", "गेहुँआ", "गहरा साँवला"],
        "disclaimer": "यह सिर्फ़ एक सरल इलस्ट्रेशन है। असली फिट ब्रांड के साइज़ चार्ट और फैब्रिक पर निर्भर करता है। यह किसी खास प्रोडक्ट का ट्राई-ऑन नहीं है।",
        "buy": "यह स्टाइल Amazon पर देखें", "tips_h": "आपके चुनाव के लिए टिप्स", "stage_label": "डमी प्रीव्यू",
        "gnotes": {
            "kurti_straight": "साफ़, सीधी लाइनें। पलाज़ो, स्ट्रेट पैंट या जीन्स के साथ पहनें।",
            "kurti_aline": "ऊपर से फिटेड और नीचे से फैली हुई। ज़्यादातर बॉडी शेप पर अच्छी लगती है और चलने में आसान है।",
            "anarkali": "कमर तक फिटेड और नीचे फैली हुई, फंक्शन के लिए अच्छी। ज़्यादा घेर वॉल्यूम बढ़ाता है, इसलिए ऊपर का हिस्सा सिंपल रखें।",
            "dress": "कमर को उभारती है और नीचे स्कर्ट में फैलती है। साइज़ चार्ट में कमर का नाप ज़रूर देखें।",
            "saree": "साड़ी का ड्रेप हर शेप पर चलता है। कॉटन या जॉर्जेट जैसे हल्के फैब्रिक अकड़ वाले फैब्रिक से ज़्यादा सुंदर गिरते हैं।",
            "coord": "मैचिंग टॉप और पलाज़ो से तैयार लुक मिलता है। टॉप और बॉटम का साइज़ अलग-अलग चेक करें।",
        },
        "advice": {
            "slim": ("स्लिम: शेप और वॉल्यूम जोड़ें", ["लेयर्स, रफल और गैदर्स वॉल्यूम जोड़ते हैं।", "A-लाइन और फ्लेयर्ड कट हिप पर वॉल्यूम देते हैं।", "हॉरिज़ॉन्टल स्ट्राइप और हल्के रंग चौड़ाई का एहसास देते हैं।", "कमर पर बेल्ट या दुपट्टा शेप उभारता है।"]),
            "average": ("एवरेज: ज़्यादातर कट चलते हैं", ["स्ट्रेट और A-लाइन कुर्ती दोनों संतुलित लगती हैं।", "ज़्यादातर नेकलाइन और लंबाई पहन सकती हैं।", "मौके और आराम के हिसाब से चुनें, फिटिंग की ज़्यादा चिंता न करें।", "एक स्टेटमेंट एलिमेंट आज़माएँ: प्रिंट, स्लीव या नेकलाइन।"]),
            "curvy": ("कर्वी: कमर को उभारें", ["फिट-एंड-फ्लेयर और रैप स्टाइल कमर को उभारते हैं।", "A-लाइन कुर्ती हिप पर आराम से गिरती है।", "स्ट्रेच फैब्रिक या साइज़ में थोड़ी ढील आराम बढ़ाती है।", "V और स्कूप नेकलाइन बस्ट को संतुलित करती हैं।"]),
            "plus": ("प्लस-साइज़: आराम और साफ़ लाइनें", ["थोड़ी ढील के साथ A-लाइन, अनारकली और स्ट्रेट कट सुंदर लगते हैं और चलने में आसान हैं।", "वर्टिकल प्रिंट और गहरे सॉलिड रंग लंबी, साफ़ लाइनें बनाते हैं।", "मीडियम से लंबी लंबाई आरामदायक और संतुलित लगती है।", "सिर्फ़ S, M, L नहीं, गारमेंट के नाप देखें, और बड़े साइज़ रेंज के लिए 'plus size' सर्च करें।"]),
        },
        "advice_note": "ये स्टाइल सुझाव हैं, नियम नहीं। वही पहनें जिसमें आप अच्छा महसूस करें।",
        "all_h": "बॉडी शेप के हिसाब से स्टाइलिंग टिप्स",
        "faq_h": "सवाल",
        "faq": [("क्या यह वर्चुअल ट्राई-ऑन है?", "नहीं। यह एक सरल इलस्ट्रेशन है, जो कट, लंबाई और रंग की कल्पना में मदद करता है। असली फिट के लिए साइज़ चार्ट और फैब्रिक देखें।"),
                ("कौन सा बॉडी शेप चुनूँ?", "जो सबसे करीब लगे। सही साइज़ के लिए पहले अपने नाप लें।")],
        "size_link": "हमारी गाइड पढ़ें: अपना साइज़ कैसे नापें",
        "banner_label": "नया", "banner_h": "फिट स्टूडियो: कट पहले देखें",
        "banner_p": "बॉडी शेप, स्टाइल और रंग चुनकर डमी पर सिल्हूट देखें, फिर उसे Amazon पर ढूँढें।",
        "banner_btn": "आज़माएँ", "plus_q": "plus size",
    },
}
