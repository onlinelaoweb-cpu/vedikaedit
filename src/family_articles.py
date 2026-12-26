# -*- coding: utf-8 -*-
# The Vedika Edit: "Family" articles (EN + HI). Same format and rules as articles.py.
# The site stays a women's fashion site: these guides are written for the women who also shop
# for their kids, husband or father. "family": True puts an article on the Family page
# (family.html), adds Family to its breadcrumb and skips the women's Collection picks block.

FAMILY_ARTICLES = [
    {
        "slug": "kids-ethnic-wear-wedding-diwali-republic-day",
        "date": "2026-12-26", "cat": "kurti", "photo": "u-boy-gold-kurta-haldi", "family": True,
        "body_photos": [{"photo": "u-girl-red-lehenga-dandiya", "after": 0}, {"photo": "u-boy-white-kurta-jacket", "after": 1}, {"photo": "u-boy-blue-kurta-sparkler", "after": 2}],
        "links": [("Boys' kurta pajama sets", "लड़कों के कुर्ता पजामा सेट", "boys kurta pajama set"),
                  ("Girls' lehenga choli", "लड़कियों के लहंगा चोली", "girls lehenga choli"),
                  ("Kids' ethnic juttis", "बच्चों की एथनिक जूती", "kids ethnic jutti")],
        "related": ["family-couple-matching-outfits-weddings-festivals", "republic-day-26-january-outfit-ideas-women",
                    "wedding-guest-lehenga-saree-anarkali", "pack-outfits-wedding-trip-winter"],
        "en": {
            "title": "Kids' ethnic wear for weddings, Diwali and Republic Day",
            "label": "Family",
            "desc": "How to pick kurta pajama sets for boys and lehengas for girls that look festive and stay comfortable, with sizing tips and what to check for weddings, Diwali and school.",
            "card": "Kurta pajama for boys, lehenga for girls: festive, comfortable and the right size.",
            "intro": [
                "Most of us buy our children's festive clothes along with our own, and the rules are a little different. A child will sit on the floor, run around the venue, eat with their hands and fall asleep in the car, all in the same outfit.",
                "So the best kids' ethnic wear looks festive in photos and still feels like play clothes. Here is what to look for, occasion by occasion, and how to get the size right when you order online.",
            ],
            "sections": [
                {"h": "Comfort comes first", "bullets": [
                    "Soft inside: Turn the outfit over in the product photos or read the details. A cotton lining at the neck, armholes and waist stops zari and sequins from scratching.",
                    "Easy waist: An elastic or drawstring pajama, salwar or lehenga is easier than hooks and tie-ups, and much easier for quick toilet trips.",
                    "Light fabric: Cotton, cotton silk and soft blends are better than heavy brocade for a long day. Keep the heavy piece for the hour of photos.",
                    "Simple fastenings: Big buttons or a side zip are fine. Tiny hooks and dori ties are hard for a child, and for you in a crowd.",
                    "Length that is safe: A lehenga or pajama should end just above the ankle, so they do not trip on stairs or a stage.",
                ]},
                {"h": "For weddings", "bullets": [
                    "Boys: A kurta pajama with a Nehru jacket works for most functions. The jacket can come off when he gets hot, and the kurta still looks dressed up. Keep a sherwani for a short ceremony, not for the whole evening.",
                    "Girls: A lehenga choli with an elastic waist, or an anarkali or gown, looks festive and is easy to move in. A light dupatta can be pinned, or left out for younger girls.",
                    "Winter weddings: Choose full sleeves where you can, put a thin thermal set underneath, and carry a cardigan or shawl for the evening.",
                    "Long functions: Pack a second, simpler outfit. A spill at dinner is far less stressful when there is a clean kurta in the bag.",
                ]},
                {"h": "For Diwali", "paras": [
                    "Diwali means diyas, candles and often firecrackers, so safety matters as much as colour. Cotton and cotton silk are safer choices than synthetic net and loose, flowing layers.",
                    "Pick fitted or three-quarter sleeves rather than long, wide ones, skip trailing dupattas near the diyas, and put the child in closed footwear for the evening. Bright jewel colours such as yellow, orange, pink and green look lovely in festival photos.",
                ]},
                {"h": "For Republic Day at school", "bullets": [
                    "Read the school's note first. Many schools ask for white, or for saffron, white and green, and some have a fixed dress code for the day.",
                    "A white kurta pajama for boys, or a white kurta with a saffron or green dupatta for girls, covers most requests and can be worn again.",
                    "Late January mornings are cold in much of North India. A thin thermal inside and a plain sweater vest or cardigan keep the look neat.",
                    "A small tricolour badge or a pin on the kurta finishes the look without anything extra to carry.",
                ]},
                {"h": "Getting the size right", "bullets": [
                    "Measure the child, not only their age: Age sizes vary a lot between brands. Check chest, waist and length against the size chart.",
                    "Size up only when it can be adjusted: A pajama can be rolled and an elastic waist forgives a lot, but a kurta that is too long or a choli that is too loose cannot be fixed at home.",
                    "Read the length carefully: A lehenga length that is right for one height will trail on a shorter child.",
                    "Try it on at home a few days before the event, and check the return and exchange window before you remove the tags.",
                ]},
                {"h": "Shoes and small things", "bullets": [
                    "Footwear: Pick soft soles and a velcro or slip-on fit. New juttis can be stiff, so let the child wear them around the house first.",
                    "Hair: Soft hair bands and clips are kinder than sharp pins for a long day.",
                    "Jewellery: For little ones, skip small loose parts. Clip-on earrings and light bangles are easier to manage.",
                ]},
            ],
            "faq": [
                ("What fabric is best for kids' ethnic wear?", "Cotton, cotton silk and soft blends with a cotton lining. They breathe, do not scratch and are easier to wash than heavy brocade."),
                ("Should I buy one size bigger for my child?", "Only if the outfit can be adjusted, such as an elastic waist or a pajama you can roll up. Otherwise go by the size chart for chest and length."),
                ("What should my child wear for Republic Day at school?", "Follow the school's note. White, or saffron, white and green, is the usual request, so a white kurta pajama or a white kurta with a tricolour dupatta works for most schools."),
            ],
        },
        "hi": {
            "title": "शादी, दिवाली और गणतंत्र दिवस के लिए बच्चों के एथनिक कपड़े",
            "label": "परिवार",
            "desc": "लड़कों के लिए कुर्ता पजामा और लड़कियों के लिए लहंगा कैसे चुनें जो त्योहारी लगे और आरामदायक भी रहे, साथ में साइज़ के टिप्स और शादी, दिवाली और स्कूल के लिए क्या देखें।",
            "card": "लड़कों के लिए कुर्ता पजामा, लड़कियों के लिए लहंगा: त्योहारी, आरामदायक और सही साइज़ में।",
            "intro": [
                "हममें से ज़्यादातर लोग बच्चों के त्योहारी कपड़े अपने कपड़ों के साथ ही खरीदते हैं, पर इनके नियम थोड़े अलग हैं। बच्चा उसी आउटफ़िट में ज़मीन पर बैठेगा, पूरी जगह दौड़ेगा, हाथ से खाना खाएगा और गाड़ी में सो भी जाएगा।",
                "इसलिए बच्चों के सबसे अच्छे एथनिक कपड़े वो हैं जो फ़ोटो में त्योहारी लगें और पहनने में खेलने वाले कपड़ों जैसे आरामदायक रहें। यहाँ हर मौके के हिसाब से बताया है कि क्या देखें, और ऑनलाइन ऑर्डर करते समय साइज़ कैसे सही चुनें।",
            ],
            "sections": [
                {"h": "आराम सबसे पहले", "bullets": [
                    "अंदर से मुलायम: प्रोडक्ट की फ़ोटो या जानकारी में अंदर की तरफ़ देखें। गले, बाँह और कमर पर कॉटन की लाइनिंग हो तो ज़री और सीक्विन चुभते नहीं।",
                    "आसान कमर: इलास्टिक या नाड़े वाला पजामा, सलवार या लहंगा हुक और डोरी से आसान है, और जल्दी से बाथरूम जाने में बहुत सुविधा रहती है।",
                    "हल्का कपड़ा: लंबे दिन के लिए भारी ब्रोकेड से कॉटन, कॉटन-सिल्क और मुलायम ब्लेंड बेहतर हैं। भारी पीस सिर्फ़ फ़ोटो वाले घंटे के लिए रखें।",
                    "आसान बटन: बड़े बटन या साइड ज़िप ठीक हैं। छोटे हुक और डोरी बच्चे के लिए मुश्किल हैं, और भीड़ में आपके लिए भी।",
                    "सुरक्षित लंबाई: लहंगा या पजामा टखने से ठीक ऊपर खत्म हो, ताकि सीढ़ी या स्टेज पर पैर न फँसे।",
                ]},
                {"h": "शादी के लिए", "bullets": [
                    "लड़के: नेहरू जैकेट के साथ कुर्ता पजामा ज़्यादातर फ़ंक्शन में चलता है। गर्मी लगे तो जैकेट उतार सकते हैं, और कुर्ता फिर भी सजा हुआ लगता है। शेरवानी पूरी शाम के बजाय छोटी रस्म के लिए रखें।",
                    "लड़कियाँ: इलास्टिक कमर वाला लहंगा चोली, या अनारकली या गाउन त्योहारी लगता है और इसमें घूमना-फिरना आसान है। हल्का दुपट्टा पिन कर सकते हैं, या छोटी बच्चियों के लिए छोड़ सकते हैं।",
                    "सर्दियों की शादी: जहाँ हो सके फुल स्लीव चुनें, नीचे पतला थर्मल सेट पहनाएँ, और शाम के लिए कार्डिगन या शॉल साथ रखें।",
                    "लंबे फ़ंक्शन: एक दूसरा, सादा आउटफ़िट बैग में रखें। खाने के समय कुछ गिर जाए तो साफ़ कुर्ता साथ होने से बहुत राहत रहती है।",
                ]},
                {"h": "दिवाली के लिए", "paras": [
                    "दिवाली पर दीये, मोमबत्तियाँ और अक्सर पटाखे होते हैं, इसलिए रंग जितनी ही ज़रूरी सुरक्षा है। सिंथेटिक नेट और ढीली, लहराती परतों के बजाय कॉटन और कॉटन-सिल्क ज़्यादा सुरक्षित हैं।",
                    "लंबी और चौड़ी आस्तीन के बजाय फ़िटेड या थ्री-फ़ोर्थ आस्तीन चुनें, दीयों के पास लटकता दुपट्टा न रखें, और शाम को बच्चे को बंद जूते पहनाएँ। पीला, नारंगी, गुलाबी और हरा जैसे चटक रंग त्योहार की फ़ोटो में बहुत सुंदर लगते हैं।",
                ]},
                {"h": "स्कूल में गणतंत्र दिवस के लिए", "bullets": [
                    "पहले स्कूल का नोट पढ़ें। कई स्कूल सफ़ेद, या केसरिया, सफ़ेद और हरा रंग कहते हैं, और कुछ में उस दिन का तय ड्रेस कोड होता है।",
                    "लड़कों के लिए सफ़ेद कुर्ता पजामा, या लड़कियों के लिए केसरिया या हरे दुपट्टे के साथ सफ़ेद कुर्ता ज़्यादातर स्कूलों की माँग पूरी करता है और दोबारा भी पहना जा सकता है।",
                    "उत्तर भारत के बड़े हिस्से में जनवरी के आख़िर की सुबह ठंडी होती है। अंदर पतला थर्मल और ऊपर सादी स्वेटर बनियान या कार्डिगन से लुक साफ़-सुथरा रहता है।",
                    "कुर्ते पर छोटा तिरंगा बैज या पिन लुक पूरा कर देता है, और कुछ अलग से संभालना भी नहीं पड़ता।",
                ]},
                {"h": "साइज़ सही कैसे चुनें", "bullets": [
                    "सिर्फ़ उम्र नहीं, बच्चे का नाप लें: अलग-अलग ब्रांड में उम्र वाले साइज़ बहुत बदलते हैं। छाती, कमर और लंबाई साइज़ चार्ट से मिलाएँ।",
                    "बड़ा साइज़ तभी लें जब ठीक किया जा सके: पजामा मोड़ा जा सकता है और इलास्टिक कमर बहुत कुछ संभाल लेती है, पर बहुत लंबा कुर्ता या बहुत ढीली चोली घर पर ठीक नहीं होती।",
                    "लंबाई ध्यान से पढ़ें: एक लंबाई के लिए सही लहंगा छोटे कद के बच्चे पर ज़मीन पर घिसटेगा।",
                    "फ़ंक्शन से कुछ दिन पहले घर पर पहनाकर देखें, और टैग हटाने से पहले रिटर्न और एक्सचेंज की अवधि देख लें।",
                ]},
                {"h": "जूते और छोटी चीज़ें", "bullets": [
                    "फुटवियर: मुलायम तला और वेल्क्रो या आसानी से पहनने वाला फ़िट चुनें। नई जूती सख़्त हो सकती है, इसलिए पहले बच्चे को घर में पहनकर चलने दें।",
                    "बाल: लंबे दिन के लिए नुकीली पिन से मुलायम हेयर बैंड और क्लिप बेहतर हैं।",
                    "ज्वेलरी: छोटे बच्चों के लिए छोटे, ढीले हिस्सों वाली चीज़ें न लें। क्लिप वाले ईयररिंग और हल्की चूड़ियाँ संभालना आसान है।",
                ]},
            ],
            "faq": [
                ("बच्चों के एथनिक कपड़ों के लिए कौन-सा कपड़ा सबसे अच्छा है?", "कॉटन लाइनिंग के साथ कॉटन, कॉटन-सिल्क और मुलायम ब्लेंड। इनमें हवा लगती है, ये चुभते नहीं और भारी ब्रोकेड से धोने में आसान हैं।"),
                ("क्या बच्चे के लिए एक साइज़ बड़ा लेना चाहिए?", "सिर्फ़ तब, जब आउटफ़िट को ठीक किया जा सके, जैसे इलास्टिक कमर या मोड़ने लायक पजामा। वरना छाती और लंबाई के लिए साइज़ चार्ट देखें।"),
                ("स्कूल में गणतंत्र दिवस पर बच्चा क्या पहने?", "स्कूल के नोट के हिसाब से चलें। आम तौर पर सफ़ेद, या केसरिया, सफ़ेद और हरा माँगा जाता है, इसलिए सफ़ेद कुर्ता पजामा या तिरंगे दुपट्टे के साथ सफ़ेद कुर्ता ज़्यादातर स्कूलों में चल जाता है।"),
            ],
        },
    },
    {
        "slug": "family-couple-matching-outfits-weddings-festivals",
        "date": "2026-12-26", "cat": "kurti", "photo": "u-couple-red-gold-river", "family": True,
        "body_photos": [{"photo": "u-couple-red-gold-pool", "after": 2}, {"photo": "u-mehndi-hands-chooda", "after": 3}],
        "links": [("Couple matching ethnic outfits", "कपल मैचिंग एथनिक आउटफ़िट", "couple matching ethnic outfit"),
                  ("Men's kurta pajama sets", "पुरुषों के कुर्ता पजामा सेट", "men kurta pajama set"),
                  ("Family matching kurta sets", "परिवार के लिए मैचिंग कुर्ता सेट", "family matching kurta set")],
        "related": ["kids-ethnic-wear-wedding-diwali-republic-day", "colour-combinations-kurta-dupatta-jewellery",
                    "wedding-guest-lehenga-saree-anarkali", "valentines-day-outfit-ideas-indian-fusion"],
        "en": {
            "title": "Family and couple matching outfits for weddings and festivals",
            "label": "Family",
            "desc": "How to coordinate outfits with your husband and kids for weddings, Karwa Chauth, Diwali and other festivals without looking like a uniform: colours, prints and planning tips.",
            "card": "Coordinate, don't copy: easy ways to match with your husband and kids.",
            "intro": [
                "Coordinated family outfits make wedding and festival photos look lovely, and they are easier to plan than they look. The secret is to share one idea, not to dress everyone in the same fabric from head to toe.",
                "Here are simple ways to match with your husband and children, ideas for weddings, Karwa Chauth and Diwali, and the small checks that stop the colours from clashing when the parcels arrive.",
            ],
            "sections": [
                {"h": "Coordinate, don't copy", "paras": [
                    "When everyone wears the exact same print, the family can look like a uniform, and nobody stands out in photos. Pick one shared element instead: a colour, a print or a fabric, and let each person wear it in their own way.",
                    "For example: you in a maroon saree, your husband in a cream kurta with a maroon Nehru jacket, and the children in cream with a touch of maroon. Everyone looks connected, and everyone looks like themselves.",
                ]},
                {"h": "Five easy ways to match", "bullets": [
                    "Same colour, different shades: Rani pink for you, a softer pink kurta for him, blush for the kids.",
                    "One shared print: Your dupatta or saree border in a print that repeats in his jacket or pocket square.",
                    "One fabric: Everyone in cotton silk, chanderi or velvet, in colours that sit well together.",
                    "Neutrals with one accent: Ivory or beige outfits for all, with one bright colour that repeats, such as a green dupatta and green jacket.",
                    "Ready-made family sets: Some sellers offer matching sets for couples or the whole family. Check each size chart separately, because adult and kids' sizes follow different charts.",
                ]},
                {"h": "For weddings", "bullets": [
                    "Check the theme: Many families pick a colour for each function, such as yellow for Haldi and green for Mehndi. Plan your matching around it.",
                    "Plan by function: A heavier coordinated look for the main ceremony, and something simple and comfortable for the daytime functions.",
                    "Let the kids be comfortable: Match the colour, not the weight. A light cotton silk kurta in the family colour works better for a child than a heavy sherwani.",
                ]},
                {"h": "For Karwa Chauth", "paras": [
                    "Karwa Chauth falls in October or November. Red, maroon and pink are the traditional colours for the woman of the house, often with a saree, suit or lehenga she loves.",
                    "Your husband can match without wearing red: a cream or white kurta with a maroon jacket, or a maroon kurta with a cream pajama. The moonrise is usually watched outdoors, so a shawl or light jacket that goes with both outfits is useful.",
                ]},
                {"h": "Diwali and other festivals", "bullets": [
                    "Diwali: Jewel colours such as maroon, emerald, mustard and royal blue glow in evening photos. Keep children in cotton or cotton silk near the diyas.",
                    "Lohri and winter festivals: Match the warm layer instead, such as shawls or jackets in one colour family.",
                    "Holi: White for everyone is the simplest match, and every outfit can go straight into the wash afterwards.",
                    "Raksha Bandhan and family pujas: A shared colour, such as yellow or pink, is enough. Nobody needs a new full outfit.",
                ]},
                {"h": "Before you order", "bullets": [
                    "Colour names differ between brands. The same 'maroon' can look brown in one shop and wine in another, so look at customer photos where you can.",
                    "If you can, order the matching pieces from one seller, or order early enough to exchange a piece that does not sit well with the rest.",
                    "Let everyone try their outfit on a few days before, together, in daylight. That is when a clash shows.",
                ]},
            ],
            "faq": [
                ("How do we match as a couple without looking too matchy?", "Share one colour or one print, not the whole outfit. For example, her saree border and his jacket in the same colour, with everything else different."),
                ("What should my husband wear for Karwa Chauth to match my red saree?", "A cream or white kurta with a maroon or red Nehru jacket is a classic choice. A maroon kurta with a cream pajama also works."),
                ("Are ready-made family matching sets a good idea?", "They are convenient. Check every size chart separately, read the fabric details and look at customer photos for the real colour."),
            ],
        },
        "hi": {
            "title": "शादी और त्योहारों के लिए परिवार और कपल के मैचिंग आउटफ़िट",
            "label": "परिवार",
            "desc": "शादी, करवा चौथ, दिवाली और दूसरे त्योहारों पर पति और बच्चों के साथ आउटफ़िट कैसे मिलाएँ कि यूनिफ़ॉर्म जैसा न लगे: रंग, प्रिंट और तैयारी के टिप्स।",
            "card": "हूबहू नहीं, तालमेल: पति और बच्चों के साथ मैच करने के आसान तरीके।",
            "intro": [
                "परिवार के तालमेल वाले आउटफ़िट से शादी और त्योहार की फ़ोटो बहुत सुंदर आती हैं, और इनकी तैयारी जितनी लगती है उतनी मुश्किल नहीं। राज़ ये है कि सबको सिर से पैर तक एक ही कपड़ा न पहनाएँ, बल्कि एक चीज़ साझा करें।",
                "यहाँ पति और बच्चों के साथ मैच करने के आसान तरीके हैं, शादी, करवा चौथ और दिवाली के लिए आइडिया हैं, और वो छोटी जाँच है जिससे पार्सल आने पर रंग आपस में टकराते नहीं।",
            ],
            "sections": [
                {"h": "हूबहू नहीं, तालमेल", "paras": [
                    "जब सब बिल्कुल एक जैसा प्रिंट पहनते हैं, तो परिवार यूनिफ़ॉर्म जैसा लग सकता है, और फ़ोटो में कोई अलग नहीं दिखता। इसके बजाय एक साझा चीज़ चुनें: एक रंग, एक प्रिंट या एक कपड़ा, और हर किसी को उसे अपने तरीके से पहनने दें।",
                    "जैसे: आप मैरून साड़ी में, पति मैरून नेहरू जैकेट के साथ क्रीम कुर्ते में, और बच्चे क्रीम में थोड़े मैरून के साथ। सब जुड़े हुए लगते हैं, और हर कोई अपने जैसा भी लगता है।",
                ]},
                {"h": "मैच करने के पाँच आसान तरीके", "bullets": [
                    "एक रंग, अलग शेड: आपके लिए रानी गुलाबी, पति के लिए हल्का गुलाबी कुर्ता, बच्चों के लिए बहुत हल्का गुलाबी।",
                    "एक साझा प्रिंट: आपके दुपट्टे या साड़ी के बॉर्डर का प्रिंट उनकी जैकेट या पॉकेट स्क्वेयर में दोहराया जाए।",
                    "एक कपड़ा: सब कॉटन-सिल्क, चंदेरी या वेलवेट में, ऐसे रंगों में जो साथ में अच्छे लगें।",
                    "न्यूट्रल रंग और एक चटक रंग: सबके लिए आइवरी या बेज आउटफ़िट, और एक चटक रंग जो दोहराया जाए, जैसे हरा दुपट्टा और हरी जैकेट।",
                    "रेडीमेड फ़ैमिली सेट: कुछ सेलर कपल या पूरे परिवार के लिए मैचिंग सेट देते हैं। हर साइज़ चार्ट अलग से देखें, क्योंकि बड़ों और बच्चों के साइज़ अलग चार्ट पर चलते हैं।",
                ]},
                {"h": "शादी के लिए", "bullets": [
                    "थीम देखें: कई परिवार हर फ़ंक्शन का एक रंग तय करते हैं, जैसे हल्दी के लिए पीला और मेहंदी के लिए हरा। अपनी मैचिंग उसी के हिसाब से रखें।",
                    "फ़ंक्शन के हिसाब से तैयारी: मुख्य रस्म के लिए थोड़ा भारी तालमेल वाला लुक, और दिन के फ़ंक्शन के लिए सादा और आरामदायक।",
                    "बच्चों को आराम से रहने दें: रंग मिलाएँ, वज़न नहीं। बच्चे के लिए भारी शेरवानी से परिवार के रंग वाला हल्का कॉटन-सिल्क कुर्ता बेहतर रहता है।",
                ]},
                {"h": "करवा चौथ के लिए", "paras": [
                    "करवा चौथ अक्टूबर या नवंबर में आता है। घर की महिला के लिए लाल, मैरून और गुलाबी पारंपरिक रंग हैं, अक्सर उनकी पसंदीदा साड़ी, सूट या लहंगे के साथ।",
                    "पति बिना लाल पहने भी मैच कर सकते हैं: मैरून जैकेट के साथ क्रीम या सफ़ेद कुर्ता, या क्रीम पजामे के साथ मैरून कुर्ता। चाँद अक्सर बाहर खड़े होकर देखा जाता है, इसलिए दोनों आउटफ़िट से मेल खाती शॉल या हल्की जैकेट काम आती है।",
                ]},
                {"h": "दिवाली और दूसरे त्योहार", "bullets": [
                    "दिवाली: मैरून, पन्ना हरा, सरसों पीला और गहरा नीला जैसे रंग शाम की फ़ोटो में चमकते हैं। दीयों के पास बच्चों को कॉटन या कॉटन-सिल्क में रखें।",
                    "लोहड़ी और सर्दियों के त्योहार: इसके बजाय गर्म लेयर मिलाएँ, जैसे एक ही रंग परिवार की शॉल या जैकेट।",
                    "होली: सबके लिए सफ़ेद सबसे आसान मैच है, और बाद में हर आउटफ़िट सीधे धुलाई में जा सकता है।",
                    "रक्षाबंधन और परिवार की पूजा: पीला या गुलाबी जैसा एक साझा रंग काफ़ी है। किसी को पूरा नया आउटफ़िट नहीं चाहिए।",
                ]},
                {"h": "ऑर्डर करने से पहले", "bullets": [
                    "अलग-अलग ब्रांड में रंगों के नाम अलग होते हैं। एक ही 'मैरून' किसी दुकान में भूरा और किसी में वाइन जैसा दिख सकता है, इसलिए जहाँ हो सके ग्राहकों की फ़ोटो देखें।",
                    "हो सके तो मैचिंग पीस एक ही सेलर से लें, या इतना पहले ऑर्डर करें कि बाकी से मेल न खाने वाला पीस बदल सकें।",
                    "फ़ंक्शन से कुछ दिन पहले सब मिलकर दिन की रोशनी में अपने आउटफ़िट पहनकर देखें। रंगों का टकराव तभी दिखता है।",
                ]},
            ],
            "faq": [
                ("कपल के तौर पर ज़्यादा एक जैसे दिखे बिना कैसे मैच करें?", "पूरा आउटफ़िट नहीं, एक रंग या एक प्रिंट साझा करें। जैसे, उनकी साड़ी का बॉर्डर और पति की जैकेट एक रंग में, बाकी सब अलग।"),
                ("करवा चौथ पर लाल साड़ी से मैच करने के लिए पति क्या पहनें?", "मैरून या लाल नेहरू जैकेट के साथ क्रीम या सफ़ेद कुर्ता एक क्लासिक चुनाव है। क्रीम पजामे के साथ मैरून कुर्ता भी अच्छा लगता है।"),
                ("क्या रेडीमेड फ़ैमिली मैचिंग सेट अच्छा आइडिया है?", "ये सुविधाजनक हैं। हर साइज़ चार्ट अलग से देखें, कपड़े की जानकारी पढ़ें और असली रंग के लिए ग्राहकों की फ़ोटो देखें।"),
            ],
        },
    },
    {
        "slug": "gift-ideas-for-husband-father-under-500-1000-2000",
        "date": "2026-12-26", "cat": "jacket", "photo": "u-mens-accessories-flatlay", "family": True,
        "body_photos": [{"photo": "u-man-wallet-pocket", "after": 1}, {"photo": "u-man-yellow-kurta", "after": 2}, {"photo": "u-man-watch-jacket", "after": 3}, {"photo": "u-green-gift-box", "after": 5}],
        "links": [("Men's leather wallets", "पुरुषों के लेदर वॉलेट", "men leather wallet"),
                  ("Men's analog watches", "पुरुषों की एनालॉग घड़ियाँ", "men analog watch"),
                  ("Men's kurta pajama sets", "पुरुषों के कुर्ता पजामा सेट", "men kurta pajama set")],
        "related": ["gift-ideas-for-women-under-500-1000-2000", "family-couple-matching-outfits-weddings-festivals",
                    "valentines-day-outfit-ideas-indian-fusion", "lohri-makar-sankranti-outfit-ideas"],
        "en": {
            "title": "Gift ideas for your husband or father under ₹500, ₹1,000 and ₹2,000",
            "label": "Family",
            "desc": "Gift ideas for your husband, father or father-in-law at three budgets, for a birthday, anniversary, Lohri, Valentine's Day or Father's Day, and how to pick one he will use.",
            "card": "Simple gifts for him at three budgets, chosen around what he already uses.",
            "intro": [
                "Many men say they do not want anything, and then use a good wallet or a warm sweater every single day. A thoughtful gift for your husband, father or father-in-law does not need a big budget. It needs a look at what he reaches for already.",
                "Below are ideas at three budgets, for a birthday, an anniversary, Lohri, Valentine's Day or Father's Day in June. Each button opens an Amazon search in that price range, so you can compare designs and read reviews. These are general ideas, not tested products.",
            ],
            "sections": [
                {"h": "Start with what he already uses", "paras": [
                    "Notice the things that are worn out: a wallet with a broken stitch, a sweater with thin elbows, a watch strap that has cracked. Replacing something he uses daily is almost always a welcome gift.",
                    "Gifts with no size are the safest: wallets, belts with an adjustable buckle, mufflers, watches and bags. Clothes and footwear work well when you know his size, or when the seller allows an easy exchange.",
                ]},
                {"h": "Under ₹500", "bullets": [
                    "A leather wallet: Pick a slim one if he carries it in a trouser pocket, and check the number of card slots.",
                    "A woollen muffler: A winter gift that suits fathers and husbands alike. Grey, navy and brown go with most jackets.",
                    "A belt: A reversible black and brown belt goes with office trousers and jeans.",
                    "Cotton handkerchiefs: A plain set is small but used every day.",
                    "Socks: A pack of cotton or woollen socks is a practical add-on to a bigger gift.",
                ]},
                {"h": "₹500 to ₹1,000", "bullets": [
                    "A cotton kurta: Useful for pujas, festivals and family functions. White, cream and pastel colours are the easiest to wear again.",
                    "A sleeveless sweater: A favourite with many fathers. It layers over a shirt or kurta without bulk.",
                    "Kolhapuri chappals or juttis: Comfortable with kurta pajama. Check the size chart, because sizes vary between brands.",
                    "A card holder or travel pouch: Handy for office and trips.",
                    "A woollen cap and gloves set: Good for early morning walks in winter.",
                ]},
                {"h": "₹1,000 to ₹2,000", "bullets": [
                    "A men's analog watch: A simple dial and a comfortable strap suit office and family events.",
                    "A Nehru jacket: Dresses up a plain kurta for weddings and festivals, and can be worn over a shirt too.",
                    "A kurta pajama set: A complete outfit for a festival or wedding, if you are sure of his size.",
                    "A men's shawl: A warm, soft shawl in brown, grey or cream is a lovely winter gift for a father.",
                    "An office backpack: A laptop sleeve and a zip pocket on the back make it useful every day.",
                ]},
                {"h": "Gifts for an older father", "bullets": [
                    "Choose comfort over fashion: soft fabrics, slip-on footwear with a good grip, and warm layers.",
                    "Front-open sweaters and cardigans are easier to put on than pullovers.",
                    "A watch with a large, clear dial is easier to read.",
                    "Keep colours close to what he already wears. A familiar style gets used.",
                ]},
                {"h": "Before you order", "bullets": [
                    "Check the return and exchange window, and whether the seller allows a size exchange.",
                    "Order a few days early. Deliveries can take longer around festivals and holidays.",
                    "Read the product details for material, size and what comes in the box.",
                    "If the checkout offers gift wrap or a gift message, you can add it there.",
                ]},
            ],
            "faq": [
                ("What is a safe gift for my husband if I do not know his size?", "A wallet, a muffler, a belt with an adjustable buckle, a watch or a bag. None of these needs a size."),
                ("What can I gift my father who says he needs nothing?", "Replace something he uses every day, such as his wallet, sweater or watch strap, or pick a warm shawl or muffler for winter."),
                ("Is a kurta a good gift for my husband?", "Yes, if you know his size. A plain cotton kurta in white, cream or a pastel colour is easy to wear for pujas, festivals and family functions."),
            ],
        },
        "hi": {
            "title": "पति या पिता के लिए ₹500, ₹1,000 और ₹2,000 तक के तोहफ़े",
            "label": "परिवार",
            "desc": "पति, पिता या ससुर के लिए तीन बजट में तोहफ़ों के आइडिया, जन्मदिन, सालगिरह, लोहड़ी, वैलेंटाइन डे या फ़ादर्स डे के लिए, और ऐसा तोहफ़ा कैसे चुनें जो वो इस्तेमाल करें।",
            "card": "तीन बजट में उनके लिए आसान तोहफ़े, उनकी रोज़ की चीज़ों के हिसाब से।",
            "intro": [
                "कई पुरुष कहते हैं कि उन्हें कुछ नहीं चाहिए, और फिर अच्छा बटुआ या गर्म स्वेटर रोज़ इस्तेमाल करते हैं। पति, पिता या ससुर के लिए सोच-समझकर दिए तोहफ़े के लिए बड़ा बजट ज़रूरी नहीं। बस यह देखना होता है कि वो पहले से क्या इस्तेमाल करते हैं।",
                "नीचे तीन बजट के हिसाब से आइडिया हैं, जन्मदिन, सालगिरह, लोहड़ी, वैलेंटाइन डे या जून में फ़ादर्स डे के लिए। हर बटन उसी दाम की रेंज में अमेज़न सर्च खोलता है, ताकि आप डिज़ाइन देख सकें और रिव्यू पढ़ सकें। ये आम आइडिया हैं, आज़माए हुए प्रोडक्ट नहीं।",
            ],
            "sections": [
                {"h": "पहले देखें कि वो क्या इस्तेमाल करते हैं", "paras": [
                    "घिसी हुई चीज़ों पर ध्यान दें: टूटी सिलाई वाला बटुआ, कोहनी पर पतला हो चुका स्वेटर, या चटका हुआ घड़ी का पट्टा। रोज़ की किसी चीज़ को बदल देना लगभग हमेशा पसंद आने वाला तोहफ़ा है।",
                    "जिन तोहफ़ों में साइज़ नहीं लगता, वो सबसे सुरक्षित हैं: बटुआ, एडजस्ट होने वाले बकल की बेल्ट, मफ़लर, घड़ी और बैग। कपड़े और फुटवियर तब अच्छे रहते हैं जब आपको उनका साइज़ पता हो, या सेलर आसानी से बदलने देता हो।",
                ]},
                {"h": "₹500 तक", "bullets": [
                    "लेदर का बटुआ: अगर वो पैंट की जेब में रखते हैं तो पतला बटुआ चुनें, और कार्ड रखने की जगहें गिन लें।",
                    "ऊनी मफ़लर: सर्दी का तोहफ़ा, जो पिता और पति दोनों पर जँचता है। स्लेटी, नेवी और भूरा ज़्यादातर जैकेट के साथ चलते हैं।",
                    "बेल्ट: दोनों तरफ़ पहनी जाने वाली काली और भूरी बेल्ट ऑफ़िस की पैंट और जींस, दोनों के साथ चलती है।",
                    "कॉटन रूमाल: सादा सेट छोटा है, पर रोज़ काम आता है।",
                    "मोज़े: कॉटन या ऊनी मोज़ों का पैक बड़े तोहफ़े के साथ काम की चीज़ है।",
                ]},
                {"h": "₹500 से ₹1,000", "bullets": [
                    "कॉटन कुर्ता: पूजा, त्योहार और पारिवारिक फ़ंक्शन में काम आता है। सफ़ेद, क्रीम और हल्के रंग दोबारा पहनने में सबसे आसान हैं।",
                    "बिना बाँह का स्वेटर: कई पिताओं का पसंदीदा। शर्ट या कुर्ते के ऊपर बिना भारीपन के पहना जाता है।",
                    "कोल्हापुरी चप्पल या जूती: कुर्ता पजामा के साथ आरामदायक। साइज़ चार्ट देखें, क्योंकि अलग-अलग ब्रांड में साइज़ बदलते हैं।",
                    "कार्ड होल्डर या ट्रैवल पाउच: ऑफ़िस और सफ़र में काम का।",
                    "ऊनी टोपी और दस्ताने का सेट: सर्दी में सुबह की सैर के लिए अच्छा।",
                ]},
                {"h": "₹1,000 से ₹2,000", "bullets": [
                    "पुरुषों की एनालॉग घड़ी: सादा डायल और आरामदायक पट्टा ऑफ़िस और पारिवारिक मौकों, दोनों पर जँचता है।",
                    "नेहरू जैकेट: शादी और त्योहार में सादे कुर्ते को सजा देती है, और शर्ट के ऊपर भी पहनी जा सकती है।",
                    "कुर्ता पजामा सेट: त्योहार या शादी के लिए पूरा आउटफ़िट, अगर उनका साइज़ पक्का पता हो।",
                    "पुरुषों की शॉल: भूरे, स्लेटी या क्रीम रंग की गर्म और मुलायम शॉल पिता के लिए सर्दी का प्यारा तोहफ़ा है।",
                    "ऑफ़िस बैकपैक: लैपटॉप की जगह और पीछे ज़िप वाली जेब हो तो रोज़ काम आता है।",
                ]},
                {"h": "बुज़ुर्ग पिता के लिए तोहफ़े", "bullets": [
                    "फ़ैशन से ज़्यादा आराम चुनें: मुलायम कपड़े, अच्छी पकड़ वाले आसानी से पहनने वाले जूते, और गर्म लेयर।",
                    "आगे से खुलने वाले स्वेटर और कार्डिगन सिर से पहनने वाले स्वेटर से आसान हैं।",
                    "बड़े और साफ़ डायल वाली घड़ी पढ़ना आसान है।",
                    "रंग वैसे ही रखें जो वो पहले से पहनते हैं। जाना-पहचाना स्टाइल इस्तेमाल होता है।",
                ]},
                {"h": "ऑर्डर करने से पहले", "bullets": [
                    "रिटर्न और एक्सचेंज की अवधि देखें, और यह भी कि सेलर साइज़ बदलने देता है या नहीं।",
                    "कुछ दिन पहले ऑर्डर करें। त्योहारों और छुट्टियों के आसपास डिलीवरी में ज़्यादा समय लग सकता है।",
                    "प्रोडक्ट की जानकारी में कपड़ा, साइज़ और डिब्बे में क्या आता है, यह पढ़ लें।",
                    "अगर चेकआउट पर गिफ़्ट रैप या गिफ़्ट मैसेज का विकल्प हो, तो वहीं जोड़ सकते हैं।",
                ]},
            ],
            "faq": [
                ("साइज़ न पता हो तो पति के लिए कौन-सा तोहफ़ा सुरक्षित है?", "बटुआ, मफ़लर, एडजस्ट होने वाले बकल की बेल्ट, घड़ी या बैग। इनमें से किसी में साइज़ नहीं लगता।"),
                ("जो पिता कहते हैं कि उन्हें कुछ नहीं चाहिए, उन्हें क्या दें?", "उनकी रोज़ की कोई चीज़ बदल दें, जैसे बटुआ, स्वेटर या घड़ी का पट्टा, या सर्दी के लिए गर्म शॉल या मफ़लर चुनें।"),
                ("क्या पति के लिए कुर्ता अच्छा तोहफ़ा है?", "हाँ, अगर उनका साइज़ पता हो। सफ़ेद, क्रीम या हल्के रंग का सादा कॉटन कुर्ता पूजा, त्योहार और पारिवारिक फ़ंक्शन में आसानी से पहना जाता है।"),
            ],
        },
    },
]
