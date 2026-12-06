# -*- coding: utf-8 -*-
# Two extra guides (EN + HI) and the Contact page text.
from i18n_guides import S

GUIDES2 = [
    {
        "slug": "how-to-measure-size-for-online-clothes",
        "related": ["online-fashion-shopping-mistakes", "college-kurti-under-500", "co-ord-set-styling"],
        "qs": ["kurti for women", "kurta set for women", "measuring tape for body"],
        "amounts": None, "total": None,
        "en": {
            "h1": "How to Measure Yourself for Online Clothes",
            "desc": "A simple way to take chest, waist, hip and length measurements at home, and match them with a brand's size chart when buying clothes online.",
            "label": "Size guide",
            "card": "Take 4 measurements in 5 minutes and stop guessing sizes.",
            "intro": ["Most online size problems come from guessing. Five minutes with a measuring tape gives you numbers you can compare with any brand's size chart."],
            "sections": [
                S("What you need", paras=["A soft measuring tape and a mirror. Wear thin, close-fitting clothes. Stand straight and breathe normally."]),
                S("The 4 measurements", bullets=[
                    "Chest: Measure around the fullest part of your chest, keeping the tape level across your back.",
                    "Waist: Measure around the narrowest part of your waist, usually just above the navel.",
                    "Hip: Measure around the fullest part of your hips, with your feet together.",
                    "Length: For kurtis, measure from the top of the shoulder down to where you want the hem to end.",
                ]),
                S("Using the size chart", bullets=[
                    "Compare numbers: Match your chest, waist and hip with the chart, not just S, M or L.",
                    "Body or garment size: Some charts list body measurements and others list the garment itself. A garment measurement should be a little bigger than you.",
                    "Between two sizes: Take the bigger size for cotton or a fitted cut, and the smaller one only if the fabric stretches.",
                ]),
                S("A quick shortcut", paras=["Measure a kurti you already own and love. Lay it flat, measure across the chest (double it if the listing gives the full circumference) and compare it with the garment size on the listing."]),
            ],
            "mistakes": [
                "Measuring over thick clothes.",
                "Pulling the tape too tight.",
                "Using old measurements without checking them again.",
            ],
            "links": ["Kurti for women", "Kurta set for women", "Measuring tape"],
            "faq": [
                ("Which measurement matters most?", "For tops and kurtis, chest and hip. For bottoms, waist and hip."),
                ("Should I check the garment size or my body size?", "Both. Your body measurements tell you your size, and the garment measurements on the listing tell you how loose or fitted it will be."),
                ("How often should I measure again?", "Every few months, or whenever your fit changes."),
            ],
        },
        "hi": {
            "h1": "ऑनलाइन कपड़ों के लिए अपना साइज़ कैसे नापें",
            "desc": "घर पर छाती, कमर, हिप और लंबाई नापने का आसान तरीका, और ऑनलाइन कपड़े खरीदते समय उन्हें ब्रांड के साइज़ चार्ट से कैसे मिलाएँ।",
            "label": "साइज़ गाइड",
            "card": "5 मिनट में 4 नाप लें और साइज़ का अंदाज़ा लगाना बंद करें।",
            "intro": ["ऑनलाइन साइज़ की ज़्यादातर दिक्कतें अंदाज़े से आती हैं। इंच टेप के साथ पाँच मिनट लगाने पर आपको वे नाप मिल जाते हैं, जिन्हें आप किसी भी ब्रांड के साइज़ चार्ट से मिला सकती हैं।"],
            "sections": [
                S("क्या चाहिए", paras=["एक नरम इंच टेप और आईना। पतले, फिटिंग वाले कपड़े पहनें। सीधे खड़ी हों और सामान्य साँस लें।"]),
                S("4 नाप", bullets=[
                    "छाती: छाती के सबसे चौड़े हिस्से के चारों ओर नापें, टेप पीठ पर सीधा रहे।",
                    "कमर: कमर के सबसे पतले हिस्से के चारों ओर नापें, आमतौर पर नाभि से थोड़ा ऊपर।",
                    "हिप: हिप के सबसे चौड़े हिस्से के चारों ओर नापें, पैर साथ रखकर।",
                    "लंबाई: कुर्ती के लिए कंधे के ऊपर से वहाँ तक नापें जहाँ तक आप कुर्ती चाहती हैं।",
                ]),
                S("साइज़ चार्ट का इस्तेमाल", bullets=[
                    "नाप मिलाएँ: सिर्फ़ S, M या L नहीं, अपनी छाती, कमर और हिप को चार्ट से मिलाएँ।",
                    "बॉडी या गारमेंट साइज़: कुछ चार्ट में शरीर के नाप होते हैं और कुछ में कपड़े के। कपड़े का नाप आपके नाप से थोड़ा बड़ा होना चाहिए।",
                    "दो साइज़ के बीच में: कॉटन या फिटेड कट के लिए बड़ा साइज़ लें, और छोटा तभी जब फैब्रिक खिंचता हो।",
                ]),
                S("एक आसान शॉर्टकट", paras=["अपनी कोई पसंदीदा कुर्ती नापें। उसे सीधा बिछाकर छाती पर आर-पार नापें (अगर लिस्टिंग में पूरा घेरा दिया है तो दो से गुणा करें) और लिस्टिंग के गारमेंट साइज़ से मिलाएँ।"]),
            ],
            "mistakes": [
                "मोटे कपड़ों के ऊपर नापना।",
                "टेप को बहुत कसकर खींचना।",
                "पुराने नाप बिना दोबारा जाँचे इस्तेमाल करना।",
            ],
            "links": ["महिलाओं की कुर्ती", "महिलाओं का कुर्ता सेट", "इंच टेप"],
            "faq": [
                ("कौन सा नाप सबसे ज़रूरी है?", "टॉप और कुर्ती के लिए छाती और हिप। बॉटम के लिए कमर और हिप।"),
                ("कपड़े का साइज़ देखें या अपना?", "दोनों। आपके नाप से आपका साइज़ पता चलता है, और लिस्टिंग में कपड़े के नाप से पता चलता है कि वह कितना ढीला या फिटेड होगा।"),
                ("कितने समय में दोबारा नापें?", "हर कुछ महीनों में, या जब भी फिटिंग बदले।"),
            ],
        },
    },
    {
        "slug": "party-dress-under-1500",
        "related": ["co-ord-set-styling", "ethnic-wear-footwear-jutti-sandals", "online-fashion-shopping-mistakes"],
        "qs": ["western dress for women party under 1500", "bodycon dress for women party", "block heels for women",
               "clutch bag for women party"],
        "amounts": [900, 300, 300], "total": 1500,
        "en": {
            "h1": "Party Dress Under ₹1,500: How to Choose",
            "desc": "How to choose a party dress under ₹1,500: fabric, lining, fit, length, colours, and how to finish the look with heels and a clutch within budget.",
            "label": "Party guide",
            "card": "Fabric, fit, colours and a full ₹1,500 look.",
            "intro": ["A good party dress doesn't need a big budget, but at ₹1,500 the details matter: fabric, fit and what the photos don't show."],
            "sections": [
                S("What to check", bullets=[
                    "Fabric: Crepe, georgette and satin-blend drape well. Very thin shiny fabric can look cheap and shows every line.",
                    "Lining: Check that the dress is lined. An unlined dress at this price is often see-through.",
                    "Fit: Match your measurements with the size chart. Stretch in the fabric helps in fitted cuts, while A-line cuts are more forgiving at the waist.",
                    "Length: Compare the dress length with the model's height given on the page.",
                ]),
                S("Colours that work", paras=["Black, wine, emerald and navy look rich at any budget. Pastels suit daytime parties. Check real customer photos in reviews, because colours can look different on screen."]),
            ],
            "split": ("A ₹1,500 party look", ["Dress", "Block heels", "Clutch"]),
            "mistakes": [
                "Buying a fitted dress without checking the stretch or size chart.",
                "Choosing a dress with no lining.",
                "Ignoring comfort, when you may be wearing it for hours.",
            ],
            "links": ["Party dress under ₹1,500", "Bodycon dress", "Block heels", "Clutch bag"],
            "faq": [
                ("Can I get a good party dress for ₹1,500?", "Yes, if you check fabric, lining and reviews with customer photos. Skip listings with no real photos."),
                ("What shoes go with a party dress?", "Block heels are more comfortable than pencil heels and work with most dresses."),
                ("How do I avoid a see-through dress?", "Look for 'lined' in the description, and check customer photos in reviews."),
            ],
        },
        "hi": {
            "h1": "₹1,500 के अंदर पार्टी ड्रेस: कैसे चुनें",
            "desc": "₹1,500 के अंदर पार्टी ड्रेस चुनने की गाइड: फैब्रिक, लाइनिंग, फिट, रंग, और हील्स व क्लच के साथ बजट में पूरा लुक।",
            "label": "पार्टी गाइड",
            "card": "फैब्रिक, फिट, रंग और ₹1,500 का पूरा लुक।",
            "intro": ["अच्छी पार्टी ड्रेस के लिए बड़ा बजट ज़रूरी नहीं, पर ₹1,500 में छोटी बातें मायने रखती हैं: फैब्रिक, फिट और वह जो फोटो में नहीं दिखता।"],
            "sections": [
                S("क्या देखें", bullets=[
                    "फैब्रिक: क्रेप, जॉर्जेट और सैटिन-ब्लेंड अच्छे गिरते हैं। बहुत पतला चमकदार फैब्रिक सस्ता लग सकता है और हर लाइन दिखाता है।",
                    "लाइनिंग: देखें कि ड्रेस में लाइनिंग है या नहीं। इस कीमत में बिना लाइनिंग की ड्रेस अक्सर पारदर्शी होती है।",
                    "फिट: अपने नाप को साइज़ चार्ट से मिलाएँ। फिटेड कट में फैब्रिक का स्ट्रेच मदद करता है, जबकि A-लाइन कट में कमर पर थोड़ी छूट रहती है।",
                    "लंबाई: पेज पर लिखी मॉडल की हाइट से ड्रेस की लंबाई मिलाएँ।",
                ]),
                S("कौन से रंग चलते हैं", paras=["काला, वाइन, एमरल्ड और नेवी हर बजट में रिच दिखते हैं। पेस्टल दिन की पार्टी के लिए अच्छे हैं। रिव्यू में ग्राहकों की असली फोटो देखें, क्योंकि स्क्रीन पर रंग अलग दिख सकता है।"]),
            ],
            "split": ("₹1,500 का पार्टी लुक", ["ड्रेस", "ब्लॉक हील्स", "क्लच"]),
            "mistakes": [
                "स्ट्रेच या साइज़ चार्ट देखे बिना फिटेड ड्रेस लेना।",
                "बिना लाइनिंग वाली ड्रेस चुनना।",
                "आराम को अनदेखा करना, जबकि ड्रेस कई घंटे पहननी पड़ सकती है।",
            ],
            "links": ["पार्टी ड्रेस ₹1,500 के अंदर", "बॉडीकॉन ड्रेस", "ब्लॉक हील्स", "क्लच बैग"],
            "faq": [
                ("क्या ₹1,500 में अच्छी पार्टी ड्रेस मिल सकती है?", "हाँ, अगर आप फैब्रिक, लाइनिंग और ग्राहकों की फोटो वाले रिव्यू देखें। जिन लिस्टिंग में असली फोटो न हों उन्हें छोड़ दें।"),
                ("पार्टी ड्रेस के साथ कौन से जूते चलते हैं?", "ब्लॉक हील्स पेंसिल हील से ज़्यादा आरामदायक होती हैं और ज़्यादातर ड्रेस के साथ चलती हैं।"),
                ("ड्रेस पारदर्शी न हो, इसके लिए क्या करें?", "डिस्क्रिप्शन में 'lined' देखें, और रिव्यू में ग्राहकों की फोटो देखें।"),
            ],
        },
    },
]

CONTACT = {
    "en": {
        "title": "Contact",
        "desc": "Contact The Vedika Edit with questions, corrections or suggestions about our guides and links.",
        "paras": [
            ("Get in touch", "For questions, corrections or suggestions, send us an email. We read every message."),
            ("What to include", "If you're writing about a guide, mention its title. If you spotted a wrong price or a broken link, send us the page address."),
            ("What we can't help with", "We don't sell products, so we can't help with orders, returns or delivery. For those, please contact Amazon customer service directly."),
        ],
    },
    "hi": {
        "title": "संपर्क",
        "desc": "गाइड और लिंक के बारे में सवाल, सुधार या सुझाव के लिए द वेदिका एडिट से संपर्क करें।",
        "paras": [
            ("हमसे संपर्क करें", "सवाल, सुधार या सुझाव के लिए हमें ईमेल भेजें। हम हर संदेश पढ़ते हैं।"),
            ("क्या लिखें", "अगर आप किसी गाइड के बारे में लिख रही हैं तो उसका शीर्षक बताएँ। अगर कोई गलत कीमत या टूटा हुआ लिंक दिखे तो हमें पेज का पता भेजें।"),
            ("किसमें हम मदद नहीं कर सकते", "हम प्रोडक्ट नहीं बेचते, इसलिए ऑर्डर, रिटर्न या डिलीवरी में मदद नहीं कर सकते। इसके लिए सीधे Amazon कस्टमर सर्विस से संपर्क करें।"),
        ],
    },
}
