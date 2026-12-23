# What each photo in assets/photos actually shows. photo_img() uses this as the alt text,
# so the alt describes the picture (an illustration), never the linked product.
# "ai": True marks our own AI-generated images; the rest are Unsplash stock photos.
# Add a line here whenever a new photo goes into assets/photos (build.py checks this).
PHOTO_DESC = {
    "banarasi-loom": {"ai": True,
        "en": "Woman in a red and purple Banarasi zari saree seated beside a wooden handloom in a carved palace courtyard",
        "hi": "नक्काशीदार महल के आँगन में लकड़ी के हथकरघे के पास लाल-बैंगनी बनारसी ज़री साड़ी पहने बैठी एक महिला"},
    "dupatta-palace": {"ai": True,
        "en": "Woman in a maroon zari dupatta in a carved sandstone palace courtyard",
        "hi": "नक्काशीदार बलुआ पत्थर के महल के आँगन में मैरून ज़री दुपट्टा ओढ़े एक महिला"},
    "dupatta-table": {"ai": True,
        "en": "Folded Banarasi zari and phulkari dupattas on a carved wooden table",
        "hi": "नक्काशीदार लकड़ी की मेज़ पर तह किए हुए बनारसी ज़री और फुलकारी दुपट्टे"},
    "kurta-sets-table": {"ai": True,
        "en": "Woman in a green embroidered kurta set holding a pink dupatta beside a table of folded kurta sets, juttis and bangles",
        "hi": "तह किए कुर्ता सेट, जूतियों और चूड़ियों वाली मेज़ के पास गुलाबी दुपट्टा लिए हरे कढ़ाई वाले कुर्ता सेट में एक महिला"},
    "cat-bag": {"en": "Woman holding a brown leather handbag", "hi": "भूरे चमड़े का हैंडबैग पकड़े एक महिला"},
    "cat-coord": {"en": "Woman in a black and yellow printed shirt and trousers co-ord set", "hi": "काले-पीले प्रिंट वाले शर्ट और ट्राउज़र को-ऑर्ड सेट में एक महिला"},
    "cat-dress": {"en": "Woman in a long cream satin dress sitting on a sofa", "hi": "सोफ़े पर बैठी, लंबी क्रीम सैटिन ड्रेस पहने एक महिला"},
    "cat-jacket": {"en": "Woman in a blue faux-fur jacket and jeans", "hi": "नीली फ़र वाली जैकेट और जींस पहने एक महिला"},
    "cat-jhumka": {"en": "Woman in a pink saree and gold jewellery touching her jhumka earring", "hi": "गुलाबी साड़ी और सोने के गहनों में अपने झुमके को छूती एक महिला"},
    "cat-jutti": {"en": "Pair of blue embroidered juttis on a white rug", "hi": "सफ़ेद रग पर रखी नीली कढ़ाई वाली जूतियों की जोड़ी"},
    "cat-kurti": {"en": "Woman in a red printed kurta set sitting by a white wall", "hi": "सफ़ेद दीवार के पास बैठी, लाल प्रिंट वाले कुर्ता सेट में एक महिला"},
    "cat-saree": {"en": "Woman in a blue silk saree with a gold border against a red backdrop", "hi": "लाल बैकग्राउंड के सामने सुनहरे बॉर्डर वाली नीली सिल्क साड़ी में एक महिला"},
    "g-clutch": {"en": "Hands holding a silver embellished clutch", "hi": "चाँदी जैसे सजावटी क्लच को पकड़े हुए हाथ"},
    "g-goldjhumka": {"en": "Close-up of a woman wearing a large gold jhumka", "hi": "बड़ा सुनहरा झुमका पहने एक महिला की क्लोज़-अप तस्वीर"},
    "g-haldi": {"en": "Mehndi being applied on a hand, with yellow fabric behind", "hi": "हाथ पर लगती मेहंदी, पीछे पीला कपड़ा"},
    "g-jewellery": {"en": "Woman in black wearing an oxidised silver necklace and earrings", "hi": "काले कपड़ों में ऑक्सीडाइज़्ड चाँदी का हार और झुमके पहने एक महिला"},
    "g-nightwear": {"en": "Woman in a red printed night suit relaxing on a sofa", "hi": "सोफ़े पर आराम करती, लाल प्रिंट वाला नाइट सूट पहने एक महिला"},
    "g-office": {"en": "Smiling woman in a white top and maroon cardigan", "hi": "सफ़ेद टॉप और मैरून कार्डिगन में मुस्कुराती एक महिला"},
    "g-oxidised": {"en": "Close-up of a woman wearing a large oxidised silver earring", "hi": "बड़ा ऑक्सीडाइज़्ड चाँदी का झुमका पहने एक महिला की क्लोज़-अप तस्वीर"},
    "g-redkurti": {"en": "Woman in a red embroidered kurti and black pants outdoors", "hi": "बाहर खड़ी, लाल कढ़ाई वाली कुर्ती और काली पैंट में एक महिला"},
    "g-shopping": {"en": "Women looking through clothes on a rack in a shop", "hi": "दुकान में रैक पर टंगे कपड़े देखती महिलाएँ"},
    "g-wedding": {"en": "Bride in a red dupatta during a wedding ceremony", "hi": "शादी की रस्म के दौरान लाल दुपट्टे में दुल्हन"},
    "g-winter": {"en": "Woman in a black coat and checked shawl outdoors", "hi": "बाहर खड़ी, काले कोट और चेक वाली शॉल में एक महिला"},
    "g-winterparty": {"en": "Woman in a short black velvet dress and boots in a forest", "hi": "जंगल में छोटी काली वेलवेट ड्रेस और बूट पहने एक महिला"},
    "hero1": {"en": "Woman in a red and gold saree with a pink blouse among trees", "hi": "पेड़ों के बीच गुलाबी ब्लाउज़ के साथ लाल-सुनहरी साड़ी में एक महिला"},
    "hero2": {"en": "Woman in a floral printed shirt and trousers set", "hi": "फूलों वाले प्रिंट के शर्ट और ट्राउज़र सेट में एक महिला"},
    "hero3": {"en": "Woman in a pink saree with gold jewellery and a maang tikka", "hi": "गुलाबी साड़ी, सोने के गहनों और माँग टीके में एक महिला"},
    "p-anarkali": {"en": "Two women in navy and maroon embroidered anarkali dresses", "hi": "नेवी और मैरून कढ़ाई वाली अनारकली ड्रेस में दो महिलाएँ"},
    "p-beigesharara": {"en": "Woman in a beige embroidered long jacket outfit in a jewellery shop", "hi": "गहनों की दुकान में बेज कढ़ाई वाले लंबे जैकेट आउटफ़िट में एक महिला"},
    "p-colorsaree": {"en": "Woman in a multicolour printed saree on colourful steps", "hi": "रंगीन सीढ़ियों पर बहुरंगी प्रिंट वाली साड़ी में एक महिला"},
    "p-floralshirt": {"en": "Woman in a pink and navy floral shirt", "hi": "गुलाबी और नेवी फूलों वाली शर्ट में एक महिला"},
    "p-mehndi-bride": {"en": "Bride in a green lehenga showing her mehndi hands", "hi": "हरे लहंगे में अपने मेहंदी वाले हाथ दिखाती दुल्हन"},
    "p-mehndi-friends": {"en": "Bride and friends showing their mehndi hands", "hi": "अपने मेहंदी वाले हाथ दिखाती दुल्हन और सहेलियाँ"},
    "p-mehndi-group": {"en": "Group of women showing mehndi designs on their hands", "hi": "हाथों पर मेहंदी के डिज़ाइन दिखाती महिलाओं का समूह"},
    "p-mehndi-hands": {"en": "Close-up of mehndi on hands against a green and pink outfit", "hi": "हरे-गुलाबी आउटफ़िट के सामने मेहंदी वाले हाथों की क्लोज़-अप तस्वीर"},
    "p-pinkkurta": {"en": "Woman in a pink kurta and printed pants set", "hi": "गुलाबी कुर्ता और प्रिंट वाली पैंट के सेट में एक महिला"},
    "p-pinkpaisley": {"en": "Woman in a pink paisley printed kurta and pants set", "hi": "गुलाबी पेज़ली प्रिंट वाले कुर्ता और पैंट सेट में एक महिला"},
    "p-pinksuit": {"en": "Woman in a pink printed salwar suit sitting on a hillside", "hi": "पहाड़ी पर बैठी, गुलाबी प्रिंट वाले सलवार सूट में एक महिला"},
    "p-redlehenga": {"en": "Woman in a long flowing red gown outdoors", "hi": "बाहर लंबा, लहराता लाल गाउन पहने एक महिला"},
}

ALT_PREFIX = {
    "stock": {"en": "Illustrative photo: ", "hi": "उदाहरण के लिए फ़ोटो: "},
    "ai": {"en": "AI-generated illustrative image: ", "hi": "AI से बनाई गई उदाहरण तस्वीर: "},
}


def photo_alt(name, lang):
    d = PHOTO_DESC[name]
    return ALT_PREFIX["ai" if d.get("ai") else "stock"][lang] + d[lang]
