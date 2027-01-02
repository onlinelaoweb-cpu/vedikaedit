# -*- coding: utf-8 -*-
# The Vedika Edit: Journal articles (EN + HI). Plain data; build.py turns it into pages.
#
# Rules for every article (daily writer must follow):
#  - Useful, original styling / buying advice. No filler, no padding.
#  - NO prices, ratings, "best seller" claims. NO fake personal experience ("I wore this").
#  - NO Amazon product photos. Photo = one of our own assets/photos/*.webp.
#  - "cat" is one of: kurti saree coord dress jhumka bag jutti jacket (links to Collection filter).
#  - PHOTOS: always prefer a photo NOT yet used by another article/product (grep "photo" in articles.py + collection.py).
#    Unused, ready: p-mehndi-group, p-mehndi-bride (also used by a product), p-mehndi-hands, p-mehndi-friends
#    (mehndi/haldi/sangeet topics), p-redlehenga (also a product), p-floralshirt (also a product). Never reuse the same photo for two articles.
#  - "links": (EN label, HI label, Amazon search query). Tag is added automatically.
#  - "related": slugs of other articles (optional). "date": ISO publish date.
#  - Optional: "photo_note": "illustrative" (caption for our own images), "og": "photos/<name>-og.jpg" (1200x630 share image),
#    "body_photos": [{"photo", "after": section index, "alt": {"en","hi"}}], per-language "photo_alt".
#
# PINTEREST COMMUNITY GUIDELINES (vedikaedit.in is blocked there; keep the whole site within them):
#  - Original content that adds real value. No thin, repetitive or filler pages.
#  - No surprises: titles, photos and link labels must match where the link actually goes
#    (no price promises such as "under Rs X" on links that open a search).
#  - No deceptive redirects, cloaking, link shorteners to hide destinations, or alternate domains to get round a block.
#  - Keep the affiliate and AI-assistance disclosures accurate.
#  Source: https://policy.pinterest.com/en-gb/community-guidelines

ARTICLES = [
    {
        "slug": "kurti-neckline-sleeve-guide",
        "date": "2026-12-06", "cat": "kurti", "photo": "u-green-embroidered-kurta",
        "links": [("Kurtis with V-neck", "वी-नेक कुर्ती", "v neck kurti for women"),
                  ("Kurtis with three-quarter sleeves", "थ्री-फोर्थ स्लीव कुर्ती", "three quarter sleeve kurti for women"),
                  ("Kurtis with a round neck", "राउंड नेक कुर्ती", "round neck kurti for women")],
        "related": ["fabric-guide-cotton-rayon-georgette", "plain-kurta-set-four-ways"],
        "en": {
            "title": "Kurti neckline and sleeve guide: which design suits you?",
            "label": "Style notes",
            "desc": "Kurti neck designs and sleeve lengths explained: V-neck, round, boat, collar and square, which suits your shoulders and arms, and what to check before you buy.",
            "card": "V-neck, round, collar, boat: which neckline and sleeve works for you.",
            "intro": [
                "Two kurtis in the same fabric can look completely different on you, and the reason is usually the neckline and the sleeves, not the colour. Once you know which shapes balance your frame, choosing gets much faster.",
                "These are general styling rules, not strict ones. If you love a cut, wear it. Use this as a starting point when you are scrolling through hundreds of options.",
            ],
            "sections": [
                {"h": "Necklines, one by one", "bullets": [
                    "V-neck: Lengthens the neck and softens a broad face or fuller upper body. A good all-rounder for office and daily wear.",
                    "Round neck: Clean and easy. It suits most people, but a very high round neck can make a short neck look shorter.",
                    "Boat neck: Sits wide across the collarbone. It looks elegant on narrow shoulders, and can make broad shoulders look broader.",
                    "Mandarin or collar neck: Gives a polished, structured look. Works well with a long neck, and with office outfits.",
                    "Square neck: A modern shape that frames the collarbone. Good for a balanced, defined look.",
                ]},
                {"h": "Sleeves: length matters", "bullets": [
                    "Three-quarter sleeves: The safest choice. They suit almost every arm type and look right in an office, at college and at family events.",
                    "Full sleeves: Good for winter and for anyone who prefers more coverage. Check that the cuff does not feel tight.",
                    "Short sleeves: Cooler in summer. If you are not comfortable with bare upper arms, pick a slightly longer cap sleeve.",
                    "Bell or flared sleeves: Stylish, but they can get in the way while working. Better for outings than for a long day of typing.",
                    "Sleeveless: Best for layering under a jacket or shrug, or for very hot weather.",
                ]},
                {"h": "Check these before you buy", "paras": [
                    "Look at the model photo, but also read the size chart for the shoulder width and the armhole. A neckline that looks perfect on the model can sit very differently on you if the shoulder fit is off.",
                    "Read the customer photos in the reviews if they are available. They show the real fit and colour in normal light, which the studio photo does not.",
                ]},
            ],
            "faq": [
                ("Which neckline is the safest for office?", "A V-neck or a mandarin collar. Both look neat and both are comfortable for a full day."),
                ("Which sleeve length is the most flattering?", "Three-quarter sleeves work for most people and for most occasions, so they are a safe first choice."),
                ("Does the fabric change how a neckline looks?", "Yes. Stiff fabrics hold the shape of a neckline. Soft fabrics like rayon drape and can make the same neckline look relaxed."),
            ],
        },
        "hi": {
            "title": "कुर्ती नेकलाइन और स्लीव गाइड: कौन-सा डिज़ाइन आप पर सूट करेगा",
            "label": "स्टाइल नोट्स",
            "desc": "कंधे, गर्दन और बाजू के हिसाब से कुर्ती की नेकलाइन और स्लीव की लंबाई चुनने की आसान गाइड, और खरीदने से पहले क्या देखें।",
            "card": "वी-नेक, राउंड, कॉलर, बोट: कौन-सी नेकलाइन और स्लीव आपके लिए ठीक है।",
            "intro": [
                "एक ही फैब्रिक की दो कुर्तियाँ आप पर बिल्कुल अलग दिख सकती हैं, और इसकी वजह अक्सर रंग नहीं, नेकलाइन और स्लीव होती है। जब आपको पता हो कि कौन-सी शेप आपके ढाँचे को संतुलित करती है, तो चुनना बहुत आसान हो जाता है।",
                "ये सामान्य स्टाइलिंग सुझाव हैं, कोई सख़्त नियम नहीं। अगर कोई कट आपको पसंद है तो वही पहनिए। सैकड़ों ऑप्शन स्क्रॉल करते समय इसे बस एक शुरुआती सहारा समझिए।",
            ],
            "sections": [
                {"h": "नेकलाइन एक-एक करके", "bullets": [
                    "वी-नेक: गर्दन को लंबा दिखाती है और चौड़े चेहरे या भारी ऊपरी हिस्से को हल्का करती है। ऑफिस और रोज़ के लिए अच्छा ऑलराउंडर।",
                    "राउंड नेक: साफ़-सुथरी और आसान। ज़्यादातर लोगों पर सूट करती है, पर बहुत ऊँची राउंड नेक छोटी गर्दन को और छोटा दिखा सकती है।",
                    "बोट नेक: कॉलरबोन पर चौड़ी बैठती है। पतले कंधों पर सुंदर लगती है, और चौड़े कंधों को और चौड़ा दिखा सकती है।",
                    "मैंडरिन या कॉलर नेक: सलीकेदार और स्ट्रक्चर्ड लुक देती है। लंबी गर्दन पर और ऑफिस आउटफिट के साथ अच्छी लगती है।",
                    "स्क्वेयर नेक: आधुनिक शेप जो कॉलरबोन को फ्रेम करती है। संतुलित, उभरा हुआ लुक देती है।",
                ]},
                {"h": "स्लीव्स: लंबाई मायने रखती है", "bullets": [
                    "थ्री-फोर्थ स्लीव: सबसे सुरक्षित चुनाव। लगभग हर तरह की बाजू पर सूट करती है और ऑफिस, कॉलेज और फैमिली फंक्शन में ठीक लगती है।",
                    "फुल स्लीव: सर्दी के लिए और जो ज़्यादा कवरेज पसंद करते हैं उनके लिए अच्छी। देख लें कि कफ़ तंग न लगे।",
                    "शॉर्ट स्लीव: गर्मी में ठंडक देती है। अगर खुली बाँहें आरामदायक नहीं लगतीं तो थोड़ी लंबी कैप स्लीव चुनें।",
                    "बेल या फ्लेयर्ड स्लीव: स्टाइलिश, पर काम करते समय रास्ते में आ सकती हैं। लंबे टाइपिंग वाले दिन से ज़्यादा आउटिंग के लिए अच्छी।",
                    "स्लीवलेस: जैकेट या श्रग के नीचे लेयरिंग के लिए, या बहुत गर्म मौसम के लिए सबसे अच्छी।",
                ]},
                {"h": "खरीदने से पहले ये देखें", "paras": [
                    "मॉडल की फोटो देखें, पर साथ में कंधे की चौड़ाई और आर्महोल का साइज़ चार्ट भी पढ़ें। मॉडल पर जो नेकलाइन परफ़ेक्ट दिखती है, कंधे की फिटिंग ग़लत हो तो आप पर बहुत अलग बैठ सकती है।",
                    "रिव्यू में ग्राहकों की फोटो हों तो ज़रूर देखें। उनमें असली फिट और रंग सामान्य रोशनी में दिखता है, जो स्टूडियो फोटो में नहीं दिखता।",
                ]},
            ],
            "faq": [
                ("ऑफिस के लिए सबसे सुरक्षित नेकलाइन कौन-सी है?", "वी-नेक या मैंडरिन कॉलर। दोनों साफ़-सुथरी लगती हैं और पूरे दिन आरामदायक रहती हैं।"),
                ("कौन-सी स्लीव लंबाई सबसे अच्छी लगती है?", "थ्री-फोर्थ स्लीव ज़्यादातर लोगों और ज़्यादातर मौकों पर चलती है, इसलिए पहली बार के लिए सुरक्षित चुनाव है।"),
                ("क्या फैब्रिक से नेकलाइन का लुक बदलता है?", "हाँ। कड़क फैब्रिक नेकलाइन की शेप को पकड़कर रखते हैं। रेयॉन जैसे मुलायम फैब्रिक लटकते हैं और वही नेकलाइन ढीली-सी दिख सकती है।"),
            ],
        },
    },
    {
        "slug": "saree-for-beginners",
        "date": "2026-12-06", "cat": "saree", "photo": "p-colorsaree",
        "links": [("Easy-to-drape sarees", "आसान ड्रेप वाली साड़ी", "easy to drape saree for women"),
                  ("Ready-to-wear blouses", "रेडी-टू-वियर ब्लाउज़", "readymade saree blouse for women"),
                  ("Saree petticoats", "साड़ी पेटीकोट", "saree petticoat for women")],
        "related": ["wedding-guest-lehenga-saree-anarkali", "fabric-guide-cotton-rayon-georgette"],
        "en": {
            "title": "Wearing a saree for the first time: a beginner's guide",
            "label": "Style notes",
            "desc": "A first-timer's guide to wearing a saree: which fabric is easiest, what you need to buy with it, how to choose a blouse and petticoat, and common mistakes.",
            "card": "The easiest fabrics, the extras you need, and mistakes to avoid.",
            "intro": [
                "A saree looks hard to wear until you do it a couple of times. The good news is that the fabric you pick makes a big difference, and a few small things you buy with it decide whether the day is comfortable or stressful.",
                "This guide is for anyone wearing a saree for the first time, or wearing one after a long gap.",
            ],
            "sections": [
                {"h": "Start with an easy fabric", "bullets": [
                    "Cotton and cotton-blend: Holds pleats well and does not slip. A very good first saree for daily and office wear.",
                    "Georgette and chiffon: Light and flowy, but slippery. Pinning is needed and they take a little practice.",
                    "Silk and silk-blend: Beautiful for functions, but they are heavy and stiff. Better once you are comfortable.",
                    "Pre-stitched or ready-to-wear sarees: The quickest way to wear a saree without learning the pleats. Good for a first function.",
                ]},
                {"h": "The extras you need", "bullets": [
                    "Petticoat: It decides how the saree sits. Choose one that matches the saree colour, and one that fits snugly at the waist so the saree does not slide down.",
                    "Blouse: A well-fitted blouse matters more than the saree. If the saree comes with an unstitched blouse piece, plan time for a tailor.",
                    "Safety pins: Keep a few. They hold the pleats and the pallu in place.",
                    "Footwear: Wear the footwear you plan to use, while you pleat the saree, so the length is right.",
                ]},
                {"h": "Common first-time mistakes", "paras": [
                    "Buying the saree and leaving the blouse for the last day is the most common mistake. Tailors get busy before festivals and weddings, so stitch the blouse early.",
                    "The second is choosing a heavy saree for a long day. If you will be standing, travelling or walking a lot, pick something light that you can carry comfortably.",
                ]},
            ],
            "faq": [
                ("Which saree is easiest for a beginner?", "A cotton or cotton-blend saree, or a pre-stitched saree. They hold pleats and stay in place."),
                ("Do I need to buy a petticoat separately?", "Usually yes. Most sarees do not include one, so check the listing and buy one in a matching colour."),
                ("How early should I stitch the blouse?", "At least one to two weeks before the event, so there is time for any alterations."),
            ],
        },
        "hi": {
            "title": "पहली बार साड़ी पहन रही हैं? शुरुआती गाइड",
            "label": "स्टाइल नोट्स",
            "desc": "पहली बार साड़ी पहनने की गाइड: कौन-सा फैब्रिक सबसे आसान है, साथ में क्या खरीदना है, ब्लाउज़ और पेटीकोट कैसे चुनें, और आम ग़लतियाँ।",
            "card": "सबसे आसान फैब्रिक, ज़रूरी एक्स्ट्रा चीज़ें और ग़लतियाँ जिनसे बचें।",
            "intro": [
                "साड़ी तब तक मुश्किल लगती है जब तक आप उसे दो-तीन बार पहन नहीं लेते। अच्छी बात ये है कि फैब्रिक का चुनाव बहुत फ़र्क डालता है, और साथ में खरीदी गई कुछ छोटी चीज़ें तय करती हैं कि दिन आरामदायक रहेगा या परेशानी भरा।",
                "ये गाइड उनके लिए है जो पहली बार साड़ी पहन रही हैं, या लंबे अंतराल के बाद पहन रही हैं।",
            ],
            "sections": [
                {"h": "आसान फैब्रिक से शुरू करें", "bullets": [
                    "कॉटन और कॉटन-ब्लेंड: प्लीट्स अच्छी तरह पकड़ता है और फिसलता नहीं। रोज़ और ऑफिस के लिए पहली साड़ी के तौर पर बहुत अच्छा।",
                    "जॉर्जेट और शिफॉन: हल्के और लहराते हुए, पर फिसलने वाले। पिन लगानी पड़ती है और थोड़ी प्रैक्टिस चाहिए।",
                    "सिल्क और सिल्क-ब्लेंड: फंक्शन के लिए सुंदर, पर भारी और कड़क। आराम से पहनना आ जाए तब बेहतर।",
                    "प्री-स्टिच्ड या रेडी-टू-वियर साड़ी: प्लीट्स सीखे बिना साड़ी पहनने का सबसे तेज़ तरीका। पहले फंक्शन के लिए अच्छी।",
                ]},
                {"h": "ज़रूरी एक्स्ट्रा चीज़ें", "bullets": [
                    "पेटीकोट: साड़ी कैसी बैठेगी ये इसी पर निर्भर है। साड़ी के रंग से मिलता और कमर पर कसकर बैठने वाला चुनें, ताकि साड़ी नीचे न सरके।",
                    "ब्लाउज़: साड़ी से ज़्यादा मायने सही फिटिंग वाले ब्लाउज़ के हैं। अगर साड़ी के साथ अनस्टिच्ड ब्लाउज़ पीस आता है तो दर्ज़ी के लिए समय रखें।",
                    "सेफ़्टी पिन: कुछ पिन साथ रखें। ये प्लीट्स और पल्लू को अपनी जगह रखती हैं।",
                    "फुटवियर: जो फुटवियर पहनना है, उसे पहनकर ही प्लीट्स बनाएँ, ताकि लंबाई सही रहे।",
                ]},
                {"h": "पहली बार की आम ग़लतियाँ", "paras": [
                    "साड़ी खरीदकर ब्लाउज़ को आख़िरी दिन के लिए छोड़ देना सबसे आम ग़लती है। त्योहारों और शादियों से पहले दर्ज़ी बहुत व्यस्त होते हैं, इसलिए ब्लाउज़ पहले ही सिलवा लें।",
                    "दूसरी ग़लती है लंबे दिन के लिए भारी साड़ी चुनना। अगर आपको खड़े रहना, सफ़र करना या बहुत चलना है, तो कोई हल्की साड़ी चुनें जिसे आराम से संभाल सकें।",
                ]},
            ],
            "faq": [
                ("शुरुआत करने वाले के लिए कौन-सी साड़ी सबसे आसान है?", "कॉटन या कॉटन-ब्लेंड साड़ी, या प्री-स्टिच्ड साड़ी। ये प्लीट्स पकड़ती हैं और अपनी जगह रहती हैं।"),
                ("क्या पेटीकोट अलग से खरीदना पड़ता है?", "आमतौर पर हाँ। ज़्यादातर साड़ियों के साथ पेटीकोट नहीं आता, इसलिए लिस्टिंग देखें और मैचिंग रंग का खरीद लें।"),
                ("ब्लाउज़ कितने दिन पहले सिलवाना चाहिए?", "कार्यक्रम से कम से कम एक-दो हफ़्ते पहले, ताकि अल्टरेशन के लिए समय रहे।"),
            ],
        },
    },
    {
        "slug": "wedding-guest-lehenga-saree-anarkali",
        "date": "2026-12-06", "cat": "saree", "photo": "p-beigesharara",
        "links": [("Lehenga choli sets", "लहंगा चोली सेट", "lehenga choli set for women wedding"),
                  ("Anarkali suits", "अनारकली सूट", "anarkali suit for women party wear"),
                  ("Party wear sarees", "पार्टी वियर साड़ी", "party wear saree for women")],
        "related": ["saree-for-beginners", "plain-kurta-set-four-ways", "kids-ethnic-wear-wedding-diwali-republic-day", "family-couple-matching-outfits-weddings-festivals"],
        "en": {
            "title": "Lehenga, saree or anarkali: what to wear as a wedding guest",
            "label": "Wedding guide",
            "desc": "How to choose between a lehenga, a saree and an anarkali for a wedding you are attending, based on the event, the weather, comfort and your budget.",
            "card": "A simple way to decide between a lehenga, saree and anarkali.",
            "intro": [
                "When you are invited to a wedding, the first question is what to wear. Lehenga, saree and anarkali are all good choices, and the right one depends on the function, the weather and how comfortable you want to be.",
                "Here is a quick way to decide, without overspending.",
            ],
            "sections": [
                {"h": "Match the outfit to the function", "bullets": [
                    "Haldi or mehendi: Go light and colourful. A cotton or georgette anarkali or a simple lehenga in yellow, green or pastel works well.",
                    "Sangeet or cocktail: This is the place for a statement outfit. A sequin saree, a lehenga with a net dupatta, or a heavier anarkali.",
                    "Wedding ceremony or reception: Richer fabrics and deeper colours. A silk-blend saree or a lehenga with zari work suits it well.",
                    "Day events: Lighter fabrics and softer colours. Heavy embroidery in bright daylight can look overdone.",
                ]},
                {"h": "How to choose between the three", "bullets": [
                    "Lehenga: Feels the most festive. It can be heavy to carry, so check the weight, and whether it is semi-stitched, which needs tailoring.",
                    "Saree: Elegant and easy to adjust for size. Needs a petticoat and a well-fitted blouse, and some practice if you are new to it.",
                    "Anarkali: The most comfortable of the three. Easy to move and sit in, and a good choice if you will be at the venue for many hours.",
                ]},
                {"h": "Budget tips", "paras": [
                    "Spend on the outfit you will wear once at the most important function, and keep the rest of the events simple. You can repeat the same dupatta or jewellery across outfits.",
                    "Check whether the outfit comes stitched or semi-stitched, and whether the blouse is included. These decide your final cost and time, because tailoring takes days.",
                ]},
            ],
            "faq": [
                ("Which is the most comfortable for a long wedding?", "An anarkali is usually the most comfortable. A lightweight saree is a close second if you are used to wearing one."),
                ("What does semi-stitched mean?", "The outfit is partly ready, and you have to get it fitted by a tailor, usually the blouse and the lehenga waist."),
                ("Can I wear the same outfit to two functions?", "Yes. Change the dupatta, jewellery and footwear to make it look different."),
            ],
        },
        "hi": {
            "title": "लहंगा, साड़ी या अनारकली: शादी में मेहमान बनकर क्या पहनें",
            "label": "शादी गाइड",
            "desc": "जिस शादी में आप मेहमान हैं, उसके लिए लहंगा, साड़ी और अनारकली में से कैसे चुनें: फंक्शन, मौसम, आराम और बजट के हिसाब से।",
            "card": "लहंगा, साड़ी और अनारकली में से चुनने का आसान तरीका।",
            "intro": [
                "शादी का न्योता मिलते ही पहला सवाल यही होता है कि क्या पहनें। लहंगा, साड़ी और अनारकली तीनों अच्छे विकल्प हैं, और सही चुनाव फंक्शन, मौसम और आपके आराम पर निर्भर करता है।",
                "ज़्यादा खर्च किए बिना तय करने का एक छोटा तरीका ये रहा।",
            ],
            "sections": [
                {"h": "फंक्शन के हिसाब से आउटफिट चुनें", "bullets": [
                    "हल्दी या मेहंदी: हल्का और रंगीन पहनें। पीले, हरे या पेस्टल रंग में कॉटन या जॉर्जेट अनारकली या सादा लहंगा अच्छा लगता है।",
                    "संगीत या कॉकटेल: यहाँ स्टेटमेंट आउटफिट पहनने की जगह है। सीक्वेन साड़ी, नेट दुपट्टे वाला लहंगा, या भारी अनारकली।",
                    "शादी की रस्म या रिसेप्शन: भारी फैब्रिक और गहरे रंग। सिल्क-ब्लेंड साड़ी या ज़री वर्क वाला लहंगा अच्छा लगता है।",
                    "दिन के कार्यक्रम: हल्के फैब्रिक और नरम रंग। तेज़ धूप में भारी कढ़ाई ज़्यादा लग सकती है।",
                ]},
                {"h": "तीनों में से कैसे चुनें", "bullets": [
                    "लहंगा: सबसे ज़्यादा त्योहारी एहसास देता है। भारी हो सकता है, इसलिए वज़न देखें, और ये भी कि सेमी-स्टिच्ड है या नहीं, क्योंकि उसे सिलवाना पड़ता है।",
                    "साड़ी: सुंदर और साइज़ के हिसाब से आसानी से एडजस्ट होने वाली। पेटीकोट और अच्छी फिटिंग का ब्लाउज़ चाहिए, और नए हों तो थोड़ी प्रैक्टिस।",
                    "अनारकली: तीनों में सबसे आरामदायक। चलने-बैठने में आसान, और अगर कई घंटे वेन्यू पर रहना है तो अच्छा चुनाव।",
                ]},
                {"h": "बजट के सुझाव", "paras": [
                    "सबसे ज़रूरी फंक्शन के आउटफिट पर ज़्यादा खर्च करें जिसे आप सिर्फ़ एक बार पहनेंगी, और बाक़ी कार्यक्रम सादे रखें। एक ही दुपट्टा या ज्वेलरी अलग-अलग आउटफिट के साथ दोहराई जा सकती है।",
                    "देखें कि आउटफिट स्टिच्ड आता है या सेमी-स्टिच्ड, और ब्लाउज़ साथ में है या नहीं। इन्हीं से आपकी अंतिम लागत और समय तय होता है, क्योंकि सिलाई में कई दिन लगते हैं।",
                ]},
            ],
            "faq": [
                ("लंबी शादी के लिए सबसे आरामदायक क्या है?", "आमतौर पर अनारकली सबसे आरामदायक होती है। साड़ी पहनने की आदत हो तो हल्की साड़ी दूसरे नंबर पर है।"),
                ("सेमी-स्टिच्ड का क्या मतलब है?", "आउटफिट आधा तैयार होता है, और उसे दर्ज़ी से फिटिंग करवानी पड़ती है, आमतौर पर ब्लाउज़ और लहंगे की कमर।"),
                ("क्या एक ही आउटफिट दो फंक्शन में पहन सकती हूँ?", "हाँ। दुपट्टा, ज्वेलरी और फुटवियर बदल लें, लुक अलग लगेगा।"),
            ],
        },
    },
    {
        "slug": "fabric-guide-cotton-rayon-georgette",
        "date": "2026-12-06", "cat": "kurti", "photo": "dupatta-table",
        "links": [("Cotton kurtis", "कॉटन कुर्ती", "cotton kurti for women"),
                  ("Rayon kurtis", "रेयॉन कुर्ती", "rayon kurti for women"),
                  ("Georgette kurtis", "जॉर्जेट कुर्ती", "georgette kurti for women")],
        "related": ["kurti-neckline-sleeve-guide", "saree-for-beginners", "holi-white-outfit-guide"],
        "en": {
            "title": "Cotton, rayon or georgette: which fabric for Indian weather",
            "label": "Fabric guide",
            "desc": "A plain-language guide to cotton, rayon, georgette and polyester for kurtis and sets: how they feel, how they wash, and which season they suit.",
            "card": "How each fabric feels, washes and wears, season by season.",
            "intro": [
                "The fabric decides whether a kurti is comfortable at 40 degrees or feels like a mistake by lunchtime. Listings often use confusing names, so here is what the common ones actually mean for you.",
            ],
            "sections": [
                {"h": "The common fabrics", "bullets": [
                    "Cotton: Breathable and easy to wash. Best for summer and daily wear. It can wrinkle, and a first wash can shrink it slightly.",
                    "Rayon: Soft and drapes nicely. It feels cool but it is not as breathable as cotton. It can shrink, so wash it gently and check the care label.",
                    "Georgette: Light and flowy, good for party and festive wear. It can be slippery to stitch and may need a lining.",
                    "Polyester and blends: Resist wrinkles and are easy to maintain, but they hold heat. Better for short wear than for a hot day.",
                    "Linen and linen blends: Very breathable and stylish in summer, but they wrinkle easily.",
                ]},
                {"h": "Match the fabric to the season", "bullets": [
                    "Summer: Cotton and linen first, then rayon. Avoid heavy polyester.",
                    "Monsoon: Quick-drying rayon and polyester blends are practical, as cotton can take long to dry.",
                    "Winter: Cotton-blend with a jacket or shrug on top, or a thicker fabric like a woollen blend, for layering.",
                ]},
                {"h": "How to read a listing", "paras": [
                    "Read the fabric line in the description, not just the title. Words like cotton blend, rayon blend and viscose mean a mix, and the percentage affects how it feels.",
                    "Check the care instructions. A fabric that needs dry cleaning is a poor choice for a kurti you plan to wear every week.",
                ]},
            ],
            "faq": [
                ("Is georgette good for summer?", "It can be, because georgette is light and flowy. But heat comfort depends on the fibre, and many georgette listings are polyester or a blend, which holds heat. For very hot days pick cotton or linen, and if you choose georgette look for a light colour, short or three-quarter sleeves and a listing that names the fibre."),
                ("Georgette and rayon: which is cooler?", "Rayon usually feels cooler and softer against the skin, while georgette is better for a dressy, flowy look. Check the fibre line in both cases, since blends change the feel."),
                ("Which fabric is best for daily office wear?", "Cotton or a cotton blend. It is breathable, easy to wash and comfortable through the day."),
                ("Does cotton shrink?", "It can, especially in the first wash. Size up if you are between sizes, or wash in cold water."),
                ("Is rayon the same as viscose?", "They are closely related. Viscose is a type of rayon, and the terms are often used interchangeably in listings."),
            ],
        },
        "hi": {
            "title": "कॉटन, रेयॉन या जॉर्जेट: भारतीय मौसम के लिए कौन-सा फैब्रिक",
            "label": "फैब्रिक गाइड",
            "desc": "कुर्ती और सेट के लिए कॉटन, रेयॉन, जॉर्जेट और पॉलिएस्टर की आसान गाइड: ये कैसे लगते हैं, कैसे धुलते हैं, और किस मौसम में सूट करते हैं।",
            "card": "हर फैब्रिक का एहसास, धुलाई और मौसम के हिसाब से इस्तेमाल।",
            "intro": [
                "फैब्रिक ही तय करता है कि 40 डिग्री में कुर्ती आरामदायक रहेगी या दोपहर तक ग़लत फ़ैसला लगेगी। लिस्टिंग में नाम अक्सर उलझाने वाले होते हैं, इसलिए यहाँ देखिए कि आम फैब्रिक का आपके लिए असल में क्या मतलब है।",
            ],
            "sections": [
                {"h": "आम फैब्रिक", "bullets": [
                    "कॉटन: हवादार और धोने में आसान। गर्मी और रोज़ के लिए सबसे अच्छा। इसमें सिलवटें पड़ सकती हैं, और पहली धुलाई में थोड़ा सिकुड़ सकता है।",
                    "रेयॉन: मुलायम और अच्छी तरह लटकने वाला। ठंडा लगता है पर कॉटन जितना हवादार नहीं होता। सिकुड़ सकता है, इसलिए हल्के हाथ से धोएँ और केयर लेबल देखें।",
                    "जॉर्जेट: हल्का और लहराता हुआ, पार्टी और त्योहार के लिए अच्छा। सिलाई में फिसलन वाला होता है और अस्तर की ज़रूरत पड़ सकती है।",
                    "पॉलिएस्टर और ब्लेंड: सिलवटें कम पड़ती हैं और रखरखाव आसान है, पर गर्मी रोकते हैं। गर्म दिन से ज़्यादा थोड़ी देर पहनने के लिए ठीक।",
                    "लिनन और लिनन ब्लेंड: बहुत हवादार और गर्मी में स्टाइलिश, पर आसानी से सिलवट पड़ती हैं।",
                ]},
                {"h": "मौसम के हिसाब से फैब्रिक", "bullets": [
                    "गर्मी: पहले कॉटन और लिनन, फिर रेयॉन। भारी पॉलिएस्टर से बचें।",
                    "बारिश: जल्दी सूखने वाले रेयॉन और पॉलिएस्टर ब्लेंड व्यावहारिक हैं, क्योंकि कॉटन को सूखने में समय लग सकता है।",
                    "सर्दी: कॉटन-ब्लेंड के ऊपर जैकेट या श्रग, या ऊनी ब्लेंड जैसा मोटा फैब्रिक, लेयरिंग के लिए।",
                ]},
                {"h": "लिस्टिंग कैसे पढ़ें", "paras": [
                    "सिर्फ़ टाइटल नहीं, डिस्क्रिप्शन में फैब्रिक वाली लाइन पढ़ें। कॉटन ब्लेंड, रेयॉन ब्लेंड और विस्कोस जैसे शब्दों का मतलब मिश्रण होता है, और प्रतिशत से एहसास बदल जाता है।",
                    "केयर इंस्ट्रक्शन देखें। जिस फैब्रिक को ड्राई क्लीनिंग चाहिए, वो उस कुर्ती के लिए ख़राब चुनाव है जिसे आप हर हफ़्ते पहनना चाहती हैं।",
                ]},
            ],
            "faq": [
                ("क्या जॉर्जेट गर्मियों के लिए अच्छा है?", "हो सकता है, क्योंकि जॉर्जेट हल्का और बहता हुआ कपड़ा है। पर गर्मी में आराम रेशे पर निर्भर करता है, और कई जॉर्जेट लिस्टिंग पॉलिएस्टर या ब्लेंड की होती हैं, जो गर्मी रोकती हैं। बहुत गर्म दिनों में कॉटन या लिनन चुनें, और जॉर्जेट लेना हो तो हल्का रंग, छोटी या थ्री-फ़ोर्थ स्लीव और रेशे का नाम बताने वाली लिस्टिंग देखें।"),
                ("जॉर्जेट और रेयॉन में कौन ज़्यादा ठंडा रहता है?", "रेयॉन आमतौर पर त्वचा पर ज़्यादा ठंडा और नरम लगता है, जबकि जॉर्जेट ड्रेसी, बहते हुए लुक के लिए बेहतर है। दोनों में रेशे की लाइन देखें, क्योंकि ब्लेंड से एहसास बदल जाता है।"),
                ("रोज़ ऑफिस के लिए सबसे अच्छा फैब्रिक कौन-सा है?", "कॉटन या कॉटन ब्लेंड। ये हवादार है, धोने में आसान और पूरे दिन आरामदायक।"),
                ("क्या कॉटन सिकुड़ता है?", "हाँ, ख़ासकर पहली धुलाई में। दो साइज़ के बीच हों तो बड़ा साइज़ लें, या ठंडे पानी में धोएँ।"),
                ("क्या रेयॉन और विस्कोस एक ही हैं?", "दोनों बहुत करीब हैं। विस्कोस रेयॉन का ही एक प्रकार है, और लिस्टिंग में दोनों शब्द अक्सर एक-दूसरे की जगह इस्तेमाल होते हैं।"),
            ],
        },
    },
    {
        "slug": "plain-kurta-set-four-ways",
        "date": "2026-12-06", "cat": "coord", "photo": "p-pinkkurta",
        "links": [("Plain kurta sets", "सादे कुर्ता सेट", "plain kurta set for women"),
                  ("Printed dupattas", "प्रिंटेड दुपट्टा", "printed dupatta for women"),
                  ("Juttis for women", "महिलाओं की जूती", "jutti for women")],
        "related": ["kurti-neckline-sleeve-guide", "wedding-guest-lehenga-saree-anarkali"],
        "en": {
            "title": "One plain kurta set, four looks",
            "label": "Style notes",
            "desc": "How to style one plain kurta set four different ways with a dupatta, a jacket, footwear and jewellery, so one outfit works for office, family and festivals.",
            "card": "Office, family lunch, festival and evening, from one plain set.",
            "intro": [
                "A plain kurta set in a solid colour is the most useful thing in a budget wardrobe, because the accessories do the work. Change the dupatta, the footwear and the jewellery, and the same set looks different each time.",
            ],
            "sections": [
                {"h": "Four looks from one set", "bullets": [
                    "Office: Wear it as it is, with flat sandals or closed flats and small studs. Add a light blazer if the office is cold.",
                    "Family lunch: Add a printed or contrast dupatta and a pair of juttis. Light, colourful and comfortable.",
                    "Festival: Add a heavier dupatta with some embroidery, jhumkas and a bindi. Dressed up without a new outfit.",
                    "Evening outing: Skip the dupatta, add a long jacket or a shrug in a contrast colour and statement earrings.",
                ]},
                {"h": "What to buy once, and reuse", "bullets": [
                    "Two or three dupattas in different colours and weights.",
                    "A pair of juttis and a pair of flat sandals.",
                    "One pair of jhumkas and one pair of studs.",
                    "A long shrug or jacket for layering.",
                ]},
                {"h": "Colour tips", "paras": [
                    "Neutral and solid colours like navy, maroon, bottle green or black pair with most dupattas. If the set already has heavy print or embroidery, keep the dupatta plain.",
                    "Choose accessories in one or two shades from the set, rather than many colours at once, so the look feels put together.",
                ]},
            ],
            "faq": [
                ("What colour is the most versatile for a kurta set?", "Deep neutrals like navy, maroon, bottle green or black. They go with most dupattas and jewellery."),
                ("How many dupattas do I need?", "Two or three is enough. Choose one plain, one printed, and one with embroidery."),
                ("Can a plain set look festive?", "Yes. A heavier dupatta, jhumkas and juttis can make it festive."),
            ],
        },
        "hi": {
            "title": "एक सादा कुर्ता सेट, चार लुक",
            "label": "स्टाइल नोट्स",
            "desc": "दुपट्टे, जैकेट, फुटवियर और ज्वेलरी के साथ एक सादे कुर्ता सेट को चार अलग तरीकों से कैसे पहनें, ताकि एक आउटफिट ऑफिस, परिवार और त्योहार में चले।",
            "card": "एक सादे सेट से ऑफिस, फैमिली लंच, त्योहार और शाम के लुक।",
            "intro": [
                "एक रंग का सादा कुर्ता सेट बजट वाली अलमारी की सबसे काम की चीज़ है, क्योंकि असली काम एक्सेसरीज़ करती हैं। दुपट्टा, फुटवियर और ज्वेलरी बदलिए, और वही सेट हर बार अलग दिखता है।",
            ],
            "sections": [
                {"h": "एक सेट से चार लुक", "bullets": [
                    "ऑफिस: जैसा है वैसा पहनें, फ्लैट सैंडल या बंद फ्लैट्स और छोटे स्टड के साथ। ऑफिस ठंडा हो तो हल्का ब्लेज़र जोड़ लें।",
                    "फैमिली लंच: प्रिंटेड या कंट्रास्ट दुपट्टा और जूती जोड़ें। हल्का, रंगीन और आरामदायक।",
                    "त्योहार: कढ़ाई वाला भारी दुपट्टा, झुमके और बिंदी जोड़ें। नया आउटफिट लिए बिना सजा हुआ लुक।",
                    "शाम की आउटिंग: दुपट्टा छोड़ें, कंट्रास्ट रंग का लंबा जैकेट या श्रग और स्टेटमेंट ईयररिंग्स जोड़ें।",
                ]},
                {"h": "एक बार खरीदें, बार-बार इस्तेमाल करें", "bullets": [
                    "अलग-अलग रंग और वज़न के दो-तीन दुपट्टे।",
                    "एक जोड़ी जूती और एक जोड़ी फ्लैट सैंडल।",
                    "एक जोड़ी झुमके और एक जोड़ी स्टड।",
                    "लेयरिंग के लिए एक लंबा श्रग या जैकेट।",
                ]},
                {"h": "रंग के सुझाव", "paras": [
                    "नेवी, मैरून, बोतल हरा या काला जैसे न्यूट्रल और गहरे रंग ज़्यादातर दुपट्टों के साथ जंचते हैं। अगर सेट में पहले से भारी प्रिंट या कढ़ाई है, तो दुपट्टा सादा रखें।",
                    "एक्सेसरीज़ सेट के एक या दो शेड में चुनें, कई रंग एक साथ नहीं, ताकि लुक सधा हुआ लगे।",
                ]},
            ],
            "faq": [
                ("कुर्ता सेट के लिए सबसे बहुमुखी रंग कौन-सा है?", "नेवी, मैरून, बोतल हरा या काला जैसे गहरे न्यूट्रल। ये ज़्यादातर दुपट्टों और ज्वेलरी के साथ चलते हैं।"),
                ("कितने दुपट्टे चाहिए?", "दो-तीन काफ़ी हैं। एक सादा, एक प्रिंटेड और एक कढ़ाई वाला चुनें।"),
                ("क्या सादा सेट त्योहारी लग सकता है?", "हाँ। भारी दुपट्टा, झुमके और जूती उसे त्योहारी बना देते हैं।"),
            ],
        },
    },
    {
        "slug": "jutti-size-fit-break-in",
        "date": "2026-12-07", "cat": "jutti", "photo": "cat-jutti",
        "links": [("Juttis for women", "महिलाओं की जूती", "jutti for women"),
                  ("Cushioned insoles for juttis", "जूती के लिए कुशन इनसोल", "gel insole for women flats"),
                  ("Soft heel-friendly flats", "आरामदायक फ्लैट्स", "soft flats for women")],
        "related": ["plain-kurta-set-four-ways", "wedding-guest-lehenga-saree-anarkali"],
        "en": {
            "title": "Juttis that fit: sizing and breaking them in",
            "label": "Style notes",
            "desc": "How to pick the right jutti size when buying online, what to check in the listing, and simple ways to break new juttis in without painful bites.",
            "card": "Pick the right size online and avoid sore feet on the first wear.",
            "intro": [
                "Juttis go well with kurta sets, sarees and even jeans, but they have a reputation for biting. Most of that comes from a wrong size or from wearing them for a whole function on day one.",
                "A little care while choosing and a few short wears at home make a big difference.",
            ],
            "sections": [
                {"h": "Choosing the size online", "bullets": [
                    "Measure your foot length on paper and compare it with the size chart in the listing, not just the size number you wear in other shoes.",
                    "If your foot is wide or high at the top, go one size up. A jutti has little give across the widest part of the foot.",
                    "Juttis with a closed back need a snug heel but not a tight one. Open-back or slip-on styles are more forgiving.",
                    "Between two sizes, the bigger one is usually safer, because you can add a thin insole if it feels loose.",
                ]},
                {"h": "Check these in the listing", "bullets": [
                    "Material of the sole and the inner lining: a soft lining is kinder to the skin.",
                    "Whether it has a cushioned footbed. Flat, hard soles get tiring on long days.",
                    "Customer photos and reviews that mention fit, since sizing differs between sellers.",
                    "The return or exchange policy, in case the size is off.",
                ]},
                {"h": "Breaking them in", "paras": [
                    "Wear the new pair at home for an hour or two over a few days, with socks if the style allows. This slowly softens the stiff parts.",
                    "Put a small bandage or a gel strip on spots that usually rub, like the back of the heel or the little toe, before a long event. Do not save the first wear for the wedding day.",
                ]},
            ],
            "faq": [
                ("Should I buy a jutti one size bigger?", "If you are between sizes or have wide feet, yes. Check the foot length in the size chart first."),
                ("How do I stop juttis from biting?", "Wear them at home for short spells first, and cover rub-prone spots with a soft bandage."),
                ("Can I wear juttis with western outfits?", "Yes. Plain or lightly embroidered juttis look good with jeans, palazzos and long skirts."),
            ],
        },
        "hi": {
            "title": "सही नाप की जूती: साइज़ कैसे चुनें और कैसे नरम करें",
            "label": "स्टाइल नोट्स",
            "desc": "ऑनलाइन जूती का सही साइज़ कैसे चुनें, लिस्टिंग में क्या देखें, और नई जूती को बिना काटे पहनने लायक बनाने के आसान तरीके।",
            "card": "ऑनलाइन सही साइज़ चुनें और पहली बार में पैर दर्द से बचें।",
            "intro": [
                "जूती कुर्ता सेट, साड़ी और जींस तक के साथ अच्छी लगती है, पर उसकी बदनामी है कि वो काटती है। ज़्यादातर बार वजह ग़लत साइज़ या पहले ही दिन पूरे फंक्शन में पहन लेना होती है।",
                "चुनते समय थोड़ी सावधानी और घर पर कुछ बार छोटे-छोटे समय के लिए पहनना बड़ा फ़र्क डालता है।",
            ],
            "sections": [
                {"h": "ऑनलाइन साइज़ कैसे चुनें", "bullets": [
                    "काग़ज़ पर पैर की लंबाई नापें और लिस्टिंग के साइज़ चार्ट से मिलाएँ, सिर्फ़ दूसरे जूतों के नंबर पर भरोसा न करें।",
                    "पैर चौड़ा हो या ऊपर से ऊँचा हो तो एक साइज़ बड़ा लें। जूती में पैर के सबसे चौड़े हिस्से पर खिंचाव की गुंजाइश कम होती है।",
                    "बंद एड़ी वाली जूती में एड़ी पर पकड़ चाहिए, पर कसाव नहीं। खुली एड़ी या स्लिप-ऑन स्टाइल ज़्यादा आरामदायक रहते हैं।",
                    "दो साइज़ के बीच हों तो बड़ा साइज़ ज़्यादातर सुरक्षित है, क्योंकि ढीलापन लगे तो पतला इनसोल लगाया जा सकता है।",
                ]},
                {"h": "लिस्टिंग में ये देखें", "bullets": [
                    "तलवे और अंदर की लाइनिंग का मटीरियल: मुलायम लाइनिंग त्वचा के लिए बेहतर रहती है।",
                    "कुशन वाला फुटबेड है या नहीं। सपाट और सख़्त तलवा लंबे दिन में थका देता है।",
                    "ग्राहकों की फोटो और रिव्यू जिनमें फिटिंग का ज़िक्र हो, क्योंकि अलग-अलग विक्रेताओं का साइज़ अलग होता है।",
                    "रिटर्न या एक्सचेंज की शर्तें, ताकि साइज़ गड़बड़ निकले तो दिक्कत न हो।",
                ]},
                {"h": "नई जूती को नरम कैसे करें", "paras": [
                    "नई जोड़ी को कुछ दिन घर पर एक-दो घंटे पहनें, स्टाइल इजाज़त दे तो मोज़े के साथ। इससे सख़्त हिस्से धीरे-धीरे नरम होते हैं।",
                    "लंबे कार्यक्रम से पहले एड़ी के पीछे या छोटी उँगली जैसी जगहों पर, जहाँ रगड़ लगती है, छोटी पट्टी या जेल स्ट्रिप लगा लें। पहली बार शादी वाले दिन के लिए न बचाएँ।",
                ]},
            ],
            "faq": [
                ("क्या जूती एक साइज़ बड़ी लेनी चाहिए?", "अगर आप दो साइज़ के बीच हैं या पैर चौड़ा है तो हाँ। पहले साइज़ चार्ट में पैर की लंबाई ज़रूर देखें।"),
                ("जूती काटने से कैसे रोकें?", "पहले घर पर थोड़ी-थोड़ी देर पहनें और रगड़ वाली जगहों पर मुलायम पट्टी लगा लें।"),
                ("क्या जूती वेस्टर्न कपड़ों के साथ पहन सकते हैं?", "हाँ। सादी या हल्की कढ़ाई वाली जूती जींस, पलाज़ो और लंबी स्कर्ट के साथ अच्छी लगती है।"),
            ],
        },
    },
    {
        "slug": "wash-store-woollens-at-home",
        "date": "2026-12-07", "cat": "jacket", "photo": "u-maroon-cardigan",
        "links": [("Woollen wash detergent", "ऊनी कपड़ों का डिटर्जेंट", "woolwash liquid detergent for woollens"),
                  ("Garment storage covers", "कपड़े रखने के कवर", "garment storage cover for clothes"),
                  ("Cardigans for women", "महिलाओं के कार्डिगन", "cardigan for women")],
        "related": ["fabric-guide-cotton-rayon-georgette", "plain-kurta-set-four-ways"],
        "en": {
            "title": "How to wash and store woollens at home",
            "label": "Care guide",
            "desc": "Simple steps to hand wash sweaters, cardigans and shawls at home, dry them without stretching, and store them so they stay soft until next winter.",
            "card": "Hand wash, dry flat and store sweaters and shawls the right way.",
            "intro": [
                "Woollen clothes are an investment even on a small budget, and most damage comes from hot water, wringing and hanging wet pieces. A gentle routine keeps them soft and in shape for several winters.",
                "Always read the care label first. If it says dry clean only, follow that.",
            ],
            "sections": [
                {"h": "Washing step by step", "bullets": [
                    "Use cool or lukewarm water and a mild detergent made for woollens, or a gentle shampoo in a pinch.",
                    "Turn the garment inside out and press it gently in the water. Do not rub or twist.",
                    "Soak for ten to fifteen minutes, then rinse in water of the same temperature until the soap is gone.",
                    "Press out the water with your palms. Do not wring.",
                ]},
                {"h": "Drying without stretching", "bullets": [
                    "Roll the piece in a clean dry towel to absorb extra water.",
                    "Lay it flat on a dry towel or a mesh rack, shaped to its original size.",
                    "Dry in shade with air around it. Direct sun can fade colours and harden the fibre.",
                    "Do not hang a wet sweater, as the weight pulls it out of shape.",
                ]},
                {"h": "Storing until next winter", "paras": [
                    "Make sure each piece is fully dry and clean before storing. Dirt and sweat attract moths.",
                    "Fold them, do not hang, and keep them in a cloth bag or breathable cover with neem leaves or a moth repellent. Avoid sealing damp pieces in plastic.",
                ]},
            ],
            "faq": [
                ("Can I wash a sweater in a washing machine?", "Only if the label allows it. Use a wool or delicate cycle, cold water and a mesh bag. Hand washing is safer."),
                ("Why does my sweater shrink?", "Hot water and rough handling make wool fibres tighten. Cool water and gentle pressing prevent most shrinking."),
                ("How do I remove pilling?", "Use a fabric shaver or a soft comb made for woollens, and go gently on a flat surface."),
            ],
        },
        "hi": {
            "title": "ऊनी कपड़े घर पर कैसे धोएँ और रखें",
            "label": "देखभाल गाइड",
            "desc": "स्वेटर, कार्डिगन और शॉल को घर पर हाथ से धोने, बिना खिंचे सुखाने और अगली सर्दी तक नरम रखने के आसान तरीके।",
            "card": "स्वेटर और शॉल को सही तरीके से धोएँ, सुखाएँ और रखें।",
            "intro": [
                "छोटे बजट में भी ऊनी कपड़े एक निवेश जैसे होते हैं, और ज़्यादातर नुकसान गरम पानी, निचोड़ने और गीले कपड़े टाँगने से होता है। हल्के हाथ की देखभाल इन्हें कई सर्दियों तक नरम और सही शेप में रखती है।",
                "सबसे पहले केयर लेबल पढ़ें। अगर उस पर ड्राई क्लीन लिखा है तो वही करें।",
            ],
            "sections": [
                {"h": "धोने का तरीका, कदम-दर-कदम", "bullets": [
                    "ठंडा या गुनगुना पानी और ऊनी कपड़ों के लिए बना हल्का डिटर्जेंट लें, ज़रूरत पड़े तो हल्का शैम्पू भी चलेगा।",
                    "कपड़े को उलटा करें और पानी में हल्के से दबाएँ। रगड़ें या मरोड़ें नहीं।",
                    "दस-पंद्रह मिनट भिगोएँ, फिर उसी तापमान के पानी में साबुन निकलने तक खँगालें।",
                    "हथेलियों से दबाकर पानी निकालें। निचोड़ें नहीं।",
                ]},
                {"h": "बिना खिंचे सुखाना", "bullets": [
                    "एक साफ़ सूखे तौलिये में लपेटकर बचा हुआ पानी सोख लें।",
                    "उसे सूखे तौलिये या जाली वाले स्टैंड पर सपाट फैलाएँ और असली नाप में सेट कर दें।",
                    "छाँव में हवा लगने वाली जगह पर सुखाएँ। सीधी धूप रंग उड़ा सकती है और रेशे को सख़्त कर देती है।",
                    "गीला स्वेटर टाँगें नहीं, उसका वज़न उसे खींचकर बिगाड़ देता है।",
                ]},
                {"h": "अगली सर्दी तक रखना", "paras": [
                    "रखने से पहले हर कपड़ा पूरी तरह सूखा और साफ़ होना चाहिए। गंदगी और पसीना कीड़ों को बुलाते हैं।",
                    "उन्हें तह करके रखें, टाँगें नहीं, और कपड़े की थैली या हवादार कवर में नीम की पत्तियों या कीड़ा-रोधी गोली के साथ रखें। नमी वाले कपड़े प्लास्टिक में बंद न करें।",
                ]},
            ],
            "faq": [
                ("क्या स्वेटर वॉशिंग मशीन में धो सकते हैं?", "सिर्फ़ तब जब लेबल इजाज़त दे। वूल या डेलिकेट साइकल, ठंडा पानी और जाली वाला बैग इस्तेमाल करें। हाथ से धोना ज़्यादा सुरक्षित है।"),
                ("स्वेटर सिकुड़ क्यों जाता है?", "गरम पानी और रगड़ने से ऊन के रेशे कस जाते हैं। ठंडा पानी और हल्के हाथ से दबाना ज़्यादातर सिकुड़न रोक देता है।"),
                ("गोलियाँ (पिलिंग) कैसे हटाएँ?", "ऊनी कपड़ों के लिए बना फैब्रिक शेवर या मुलायम कंघी इस्तेमाल करें और कपड़ा सपाट रखकर हल्के हाथ से चलाएँ।"),
            ],
        },
    },
    {
        "slug": "winter-party-dress-stay-warm",
        "date": "2026-12-08", "cat": "dress", "photo": "g-winterparty",
        "links": [("Full-sleeve dresses", "फुल स्लीव ड्रेस", "full sleeve party dress for women"),
                  ("Warm stockings", "गरम स्टॉकिंग्स", "winter stockings for women"),
                  ("Long coats for women", "महिलाओं के लंबे कोट", "long coat for women winter")],
        "related": ["wash-store-woollens-at-home", "fabric-guide-cotton-rayon-georgette"],
        "en": {
            "title": "Winter party dress for New Year: look festive and stay warm",
            "label": "Winter guide",
            "desc": "How to choose and layer a dress for Christmas, New Year and winter parties: warm fabrics, sleeves, jackets, stockings and footwear that work together.",
            "card": "Warm fabrics and smart layers for Christmas and New Year parties.",
            "intro": [
                "Christmas and New Year parties come right in the middle of the cold season, and a thin dress that looks lovely in the mirror can feel miserable on a terrace at night. You do not have to hide it under a bulky sweater either.",
                "Plan the dress and the warm layers together, before you order, and the whole look will feel intentional.",
            ],
            "sections": [
                {"h": "Pick a warmer dress to begin with", "bullets": [
                    "Velvet: Looks festive without much extra work and feels warmer than most light party fabrics.",
                    "Knit or sweater dress: Comfortable and warm. Add a belt and statement earrings to make it party-ready.",
                    "Full or long sleeves: They cut down on the layers you need, so the shape of the dress stays visible.",
                    "Midi length: Covers more of the leg than a short dress and is easy to sit and move in.",
                    "Sleeveless or satin slip styles: Keep them if you love them, but plan a warm layer that you will not mind wearing all evening.",
                ]},
                {"h": "Layers that do not spoil the look", "bullets": [
                    "Long coat: The simplest option for travel and outdoor parties. A plain black, camel or maroon one goes with most dresses.",
                    "Cropped jacket or blazer: Works well with a fitted or A-line dress and keeps the waist visible.",
                    "Stockings or warm tights: Choose a skin-tone or black pair. Check the size chart so they do not slip down.",
                    "Thin inner: A fitted thermal top can go under a full-sleeve dress, if the neckline is high enough to hide it.",
                    "Closed footwear: Boots, closed pumps or ballet flats keep your feet warmer than open sandals.",
                ]},
                {"h": "Before you order", "paras": [
                    "Read the fabric and lining details in the description. Two dresses that look alike in photos can be very different in thickness.",
                    "Order early enough to try the full look at home, with the jacket and footwear on. Sit down, raise your arms and walk around, so there is time to exchange the size if something pulls.",
                ]},
            ],
            "faq": [
                ("Which dress fabric is good for a winter party?", "Velvet and thicker knits are practical choices. They look dressed up and are warmer than thin satin or chiffon."),
                ("Can I wear a sleeveless dress in December?", "Yes, with a blazer or long coat. For an outdoor party at night, a full-sleeve dress is more comfortable."),
                ("What footwear goes with a winter dress?", "Boots or closed pumps work well. If you will be standing or dancing for long, choose a low or flat heel."),
            ],
        },
        "hi": {
            "title": "न्यू ईयर पार्टी के लिए विंटर ड्रेस: सजी भी दिखें और ठंड भी न लगे",
            "label": "सर्दी गाइड",
            "desc": "क्रिसमस, न्यू ईयर और सर्दी की पार्टी के लिए ड्रेस कैसे चुनें और लेयर करें: गरम फैब्रिक, स्लीव, जैकेट, स्टॉकिंग्स और फुटवियर।",
            "card": "क्रिसमस और न्यू ईयर पार्टी के लिए गरम फैब्रिक और समझदार लेयरिंग।",
            "intro": [
                "क्रिसमस और न्यू ईयर की पार्टियाँ कड़ाके की सर्दी के बीच आती हैं। शीशे के सामने सुंदर लगने वाली पतली ड्रेस रात में छत पर ठिठुरा सकती है, और उसे मोटे स्वेटर के नीचे छिपाने का भी मन नहीं करता।",
                "ऑर्डर करने से पहले ही ड्रेस और गरम लेयर साथ में सोच लें, तो पूरा लुक सोचा-समझा लगेगा।",
            ],
            "sections": [
                {"h": "शुरुआत थोड़ी गरम ड्रेस से करें", "bullets": [
                    "वेलवेट: बिना ज़्यादा मेहनत के त्योहारी लगता है और ज़्यादातर हल्के पार्टी फैब्रिक से गरम रहता है।",
                    "निट या स्वेटर ड्रेस: आरामदायक और गरम। बेल्ट और स्टेटमेंट ईयररिंग्स जोड़ें, पार्टी लुक तैयार।",
                    "फुल या लंबी स्लीव: ऊपर से कम लेयर लगती हैं, इसलिए ड्रेस की शेप दिखती रहती है।",
                    "मिडी लंबाई: छोटी ड्रेस के मुक़ाबले पैर ज़्यादा ढकते हैं, और बैठना-चलना भी आसान रहता है।",
                    "स्लीवलेस या साटन स्लिप ड्रेस: पसंद है तो ज़रूर पहनें, पर साथ में ऐसी गरम लेयर रखें जिसे पूरी शाम पहने रहने में दिक्कत न हो।",
                ]},
                {"h": "ऐसी लेयर जो लुक न बिगाड़े", "bullets": [
                    "लंबा कोट: सफ़र और खुले में होने वाली पार्टी के लिए सबसे आसान। सादा काला, कैमल या मैरून कोट ज़्यादातर ड्रेस पर जंचता है।",
                    "क्रॉप जैकेट या ब्लेज़र: फिटेड या ए-लाइन ड्रेस के साथ अच्छा लगता है और कमर की शेप दिखती है।",
                    "स्टॉकिंग्स या गरम टाइट्स: स्किन टोन या काला रंग चुनें। साइज़ चार्ट देख लें ताकि नीचे न सरकें।",
                    "पतला इनर: फुल स्लीव ड्रेस के नीचे फिटेड थर्मल टॉप पहन सकती हैं, बशर्ते गला इतना ऊँचा हो कि इनर न दिखे।",
                    "बंद फुटवियर: बूट, बंद पंप्स या बैले फ्लैट्स खुले सैंडल से ज़्यादा गरम रहते हैं।",
                ]},
                {"h": "ऑर्डर करने से पहले", "paras": [
                    "डिस्क्रिप्शन में फैब्रिक और अस्तर की जानकारी पढ़ें। फोटो में एक जैसी दिखने वाली दो ड्रेस की मोटाई में बड़ा फ़र्क हो सकता है।",
                    "इतना पहले मँगवाएँ कि घर पर जैकेट और फुटवियर के साथ पूरा लुक पहनकर देख सकें। बैठें, हाथ ऊपर उठाएँ और थोड़ा चलें, ताकि कहीं खिंचाव लगे तो साइज़ बदलने का समय रहे।",
                ]},
            ],
            "faq": [
                ("सर्दी की पार्टी के लिए कौन-सा फैब्रिक अच्छा है?", "वेलवेट और मोटे निट व्यावहारिक हैं। ये सजे हुए लगते हैं और पतले साटन या शिफॉन से गरम रहते हैं।"),
                ("क्या दिसंबर में स्लीवलेस ड्रेस पहन सकती हूँ?", "हाँ, ब्लेज़र या लंबे कोट के साथ। रात में खुले में पार्टी हो तो फुल स्लीव ड्रेस ज़्यादा आरामदायक रहेगी।"),
                ("सर्दी की ड्रेस के साथ कौन-सा फुटवियर पहनें?", "बूट या बंद पंप्स अच्छे लगते हैं। देर तक खड़े रहना या डांस करना हो तो नीची या फ्लैट हील चुनें।"),
            ],
        },
    },
    {
        "slug": "wedding-bag-potli-clutch-sling",
        "date": "2026-12-08", "cat": "bag", "photo": "g-clutch",
        "links": [("Potli bags", "पोटली बैग", "potli bag for women wedding"),
                  ("Party clutches", "पार्टी क्लच", "party clutch for women"),
                  ("Small sling bags", "छोटे स्लिंग बैग", "small sling bag for women party")],
        "related": ["wedding-guest-lehenga-saree-anarkali", "plain-kurta-set-four-ways"],
        "en": {
            "title": "Potli, clutch or sling: which bag to carry to a wedding",
            "label": "Wedding guide",
            "desc": "How to choose a wedding guest bag: when a potli, clutch or sling works best, which colour to pick, what size you need and what to check before buying.",
            "card": "Choose a wedding bag that holds your phone and matches your outfit.",
            "intro": [
                "The bag is usually the last thing anyone thinks about before a wedding, and then the phone does not fit in it. A good choice is small enough to look neat and roomy enough for what you really carry.",
                "Potli, clutch and sling each suit a different kind of day.",
            ],
            "sections": [
                {"h": "Which one for which day", "bullets": [
                    "Potli: A drawstring pouch that looks natural with lehengas, sarees and anarkalis. It hangs from the wrist, so keep it light.",
                    "Clutch: A structured, polished choice for receptions and cocktail evenings. One with a detachable chain is handy when you need both hands.",
                    "Small sling: The practical pick for long functions, travel between venues and anyone looking after others. Choose a slim chain or an embellished strap so it still looks festive.",
                ]},
                {"h": "Colour and style", "bullets": [
                    "Gold, silver or beige: One bag in these shades can be repeated with many outfits.",
                    "Match the metal: Pick a gold-toned bag with gold jewellery and zari, and silver with silver work.",
                    "Contrast: With a plain outfit, a bright embroidered potli adds colour.",
                    "Keep one thing simple: If the outfit is heavily worked, a plainer bag looks better.",
                ]},
                {"h": "Check the size before you buy", "paras": [
                    "Listing photos can make a bag look bigger than it is. Read the length and height in the description, and mark those measurements on paper next to your phone.",
                    "Also check the opening, the closure and the strap. A potli with a stiff drawstring or a clutch with a narrow mouth is annoying to use all evening. Pack only the essentials: phone, a little cash or a card, lipstick, safety pins and tissues.",
                ]},
            ],
            "faq": [
                ("Which bag goes with a lehenga?", "A potli is the most natural match. An embellished clutch also looks good, especially at a reception."),
                ("Which colour bag is the most versatile for weddings?", "A gold or antique gold bag works with most ethnic outfits. Choose silver if your jewellery is mostly silver-toned."),
                ("Will my phone fit in a potli or clutch?", "Not always. Compare the listed measurements with your phone, including its cover, before ordering."),
            ],
        },
        "hi": {
            "title": "पोटली, क्लच या स्लिंग: शादी में कौन-सा बैग लेकर जाएँ",
            "label": "शादी गाइड",
            "desc": "शादी में मेहमान के लिए बैग कैसे चुनें: पोटली, क्लच या स्लिंग कब ठीक है, कौन-सा रंग लें, कितना साइज़ चाहिए और खरीदने से पहले क्या देखें।",
            "card": "ऐसा बैग चुनें जिसमें फोन आए और आउटफिट से मेल भी खाए।",
            "intro": [
                "शादी की तैयारी में बैग की बारी सबसे आख़िर में आती है, और फिर पता चलता है कि उसमें फोन ही नहीं आ रहा। सही बैग वो है जो दिखने में सुघड़ हो और जिसमें आपकी ज़रूरत का सामान आ जाए।",
                "पोटली, क्लच और स्लिंग, तीनों अलग तरह के मौकों के लिए अच्छे हैं।",
            ],
            "sections": [
                {"h": "किस मौके पर कौन-सा", "bullets": [
                    "पोटली: डोरी वाली थैली जो लहंगे, साड़ी और अनारकली के साथ सहज लगती है। कलाई पर लटकती है, इसलिए हल्की रखें।",
                    "क्लच: रिसेप्शन और कॉकटेल शाम के लिए सलीकेदार चुनाव। निकलने वाली चेन हो तो दोनों हाथ खाली रखने में आसानी रहती है।",
                    "छोटा स्लिंग: लंबे फंक्शन, एक वेन्यू से दूसरे वेन्यू के सफ़र और घर वालों को संभालने वालों के लिए सबसे काम का। पतली चेन या सजी हुई पट्टी वाला लें ताकि त्योहारी लगे।",
                ]},
                {"h": "रंग और स्टाइल", "bullets": [
                    "गोल्ड, सिल्वर या बेज: इन रंगों का एक बैग कई आउटफिट के साथ दोहराया जा सकता है।",
                    "धातु का रंग मिलाएँ: सोने जैसी ज्वेलरी और ज़री के साथ गोल्डन बैग, और चाँदी जैसे काम के साथ सिल्वर।",
                    "कंट्रास्ट: सादे आउटफिट पर चटक कढ़ाई वाली पोटली रंग भर देती है।",
                    "एक चीज़ सादी रखें: आउटफिट पर भारी काम हो तो सादा बैग ज़्यादा अच्छा लगता है।",
                ]},
                {"h": "खरीदने से पहले साइज़ जाँचें", "paras": [
                    "फोटो में बैग असल से बड़ा लग सकता है। डिस्क्रिप्शन में लंबाई और ऊँचाई पढ़ें, और काग़ज़ पर वही नाप बनाकर अपने फोन से मिलाएँ।",
                    "बैग का मुँह, बंद करने का तरीका और पट्टी भी देखें। सख़्त डोरी वाली पोटली या तंग मुँह वाला क्लच पूरी शाम परेशान करता है। साथ में बस ज़रूरी सामान रखें: फोन, थोड़े पैसे या कार्ड, लिपस्टिक, सेफ़्टी पिन और टिश्यू।",
                ]},
            ],
            "faq": [
                ("लहंगे के साथ कौन-सा बैग अच्छा लगता है?", "पोटली सबसे सहज लगती है। सजा हुआ क्लच भी अच्छा है, ख़ासकर रिसेप्शन में।"),
                ("शादियों के लिए सबसे ज़्यादा काम आने वाला रंग कौन-सा है?", "गोल्ड या एंटीक गोल्ड ज़्यादातर पारंपरिक कपड़ों के साथ चलता है। ज्वेलरी ज़्यादातर चाँदी जैसी हो तो सिल्वर लें।"),
                ("क्या पोटली या क्लच में फोन आ जाएगा?", "हर बार नहीं। ऑर्डर से पहले लिस्टिंग का नाप अपने कवर लगे फोन से मिला लें।"),
            ],
        },
    },
    {
        "slug": "velvet-kurta-set-buying-care",
        "date": "2026-12-09", "cat": "kurti", "photo": "p-anarkali",
        "links": [("Velvet kurta sets", "वेलवेट कुर्ता सेट", "velvet kurta set with dupatta for women"),
                  ("Straight velvet kurtis", "स्ट्रेट वेलवेट कुर्ती", "straight velvet kurti for women"),
                  ("Velvet dupattas and stoles", "वेलवेट दुपट्टा और स्टोल", "velvet dupatta for women")],
        "related": ["winter-party-dress-stay-warm", "fabric-guide-cotton-rayon-georgette"],
        "en": {
            "title": "Velvet kurta sets: how to choose, style and care",
            "label": "Winter edit",
            "desc": "Buying a velvet kurta set for a winter wedding or party? How to check the fabric and fit, style it without looking heavy, and care for it so the pile stays soft.",
            "card": "What to check before buying velvet, and how to keep it looking rich.",
            "intro": [
                "Velvet is a winter favourite for a reason: it looks festive even with very little work on it, and it feels warmer than most party fabrics. It can also look bulky or lose its soft finish if you pick or handle it carelessly.",
                "Here is what to check before you order, how to style it and how to look after it.",
            ],
            "sections": [
                {"h": "What to check in the listing", "bullets": [
                    "Fabric blend: Names such as micro velvet or viscose velvet tell you more than the word velvet alone. Read the fabric details, because thickness and drape differ a lot.",
                    "Lining: A lined kurta usually sits more smoothly and clings less to leggings or tights.",
                    "Work: Embroidery on the neckline and cuffs is enough for most functions. Heavy work all over adds weight.",
                    "Size: Velvet may not stretch much. Compare bust, hip and armhole with the size chart, and leave room for a thin warm layer inside.",
                    "Customer photos: Velvet reflects light, so the colour can look different in studio pictures and in a normal room.",
                ]},
                {"h": "Style it without looking heavy", "bullets": [
                    "Straight cuts are the easiest to carry. A very flared velvet kurta adds more volume.",
                    "Pair a velvet kurta with silk-blend or plain trousers so that the whole outfit is not equally thick.",
                    "If the kurta is heavily worked, keep the dupatta light. If the kurta is plain, a bordered or embroidered dupatta can be the highlight.",
                    "Deep shades such as maroon, bottle green and navy are classic choices. For a daytime function, try a softer shade with less work.",
                    "One strong accessory is enough: statement earrings or a heavy necklace, not both.",
                ]},
                {"h": "Care so the pile stays soft", "paras": [
                    "Follow the care label first. Many embroidered velvet pieces are marked dry clean only. If gentle hand washing is allowed, use cold water and mild detergent, and do not wring or scrub.",
                    "Do not press a hot iron on the front, as it can flatten the pile and leave shiny marks. Steam it, or iron on the reverse on low heat with a soft towel underneath, only if the label allows.",
                    "Store it on a broad hanger or loosely folded in a cotton cover. Heavy things stacked on top can leave creases that are hard to remove.",
                ]},
            ],
            "faq": [
                ("Is velvet suitable for a daytime wedding?", "Yes, if you choose a lighter shade and little work. Heavy dark velvet usually looks and feels better at evening functions."),
                ("Will a velvet kurta keep me warm enough?", "It is warmer than georgette or chiffon, but on a cold night you may still want a thermal inner or a shawl."),
                ("Can I wash a velvet kurta at home?", "Only if the care label allows it. When it says dry clean, or the piece has delicate embroidery, do not wash it at home."),
            ],
        },
        "hi": {
            "title": "वेलवेट कुर्ता सेट: कैसे चुनें, पहनें और सँभालें",
            "label": "विंटर एडिट",
            "desc": "सर्दी की शादी या पार्टी के लिए वेलवेट कुर्ता सेट ले रही हैं? फैब्रिक और फिट कैसे जाँचें, भारी दिखे बिना कैसे पहनें और उसकी नरमी कैसे बचाएँ।",
            "card": "वेलवेट खरीदने से पहले क्या देखें और उसकी रौनक कैसे बनाए रखें।",
            "intro": [
                "सर्दियों में वेलवेट यूँ ही पसंद नहीं किया जाता: थोड़े-से काम के साथ भी यह त्योहार वाला लुक देता है और ज़्यादातर पार्टी फैब्रिक से गर्म लगता है। लेकिन ग़लत चुनाव या लापरवाही से यह भारी दिख सकता है या इसकी मुलायम चमक बिगड़ सकती है।",
                "ऑर्डर करने से पहले क्या देखें, इसे कैसे पहनें और कैसे सँभालें, सब यहाँ है।",
            ],
            "sections": [
                {"h": "लिस्टिंग में क्या देखें", "bullets": [
                    "फैब्रिक का प्रकार: सिर्फ़ वेलवेट लिखा होना काफ़ी नहीं। माइक्रो वेलवेट या विस्कोस वेलवेट जैसे नाम और पूरी डिटेल पढ़ें, क्योंकि मोटाई और गिरावट में काफ़ी फ़र्क़ होता है।",
                    "लाइनिंग: अस्तर वाली कुर्ती आमतौर पर साफ़ बैठती है और लेगिंग से कम चिपकती है।",
                    "काम: ज़्यादातर फंक्शन के लिए गले और बाजू पर कढ़ाई काफ़ी है। पूरे कपड़े पर भारी काम वज़न बढ़ाता है।",
                    "साइज़: वेलवेट ज़्यादा खिंचे, यह ज़रूरी नहीं। बस्ट, हिप और आर्महोल को साइज़ चार्ट से मिलाएँ और अंदर पतली गर्म लेयर की जगह रखें।",
                    "ग्राहकों की फोटो: वेलवेट रोशनी को पलटता है, इसलिए स्टूडियो और आम कमरे में रंग अलग लग सकता है।",
                ]},
                {"h": "भारी दिखे बिना कैसे पहनें", "bullets": [
                    "स्ट्रेट कट सँभालना सबसे आसान है। बहुत घेरदार वेलवेट कुर्ती और भरा-भरा दिखाती है।",
                    "कुर्ती के साथ सिल्क ब्लेंड या सादा ट्राउज़र लें, ताकि पूरा आउटफिट एक जैसा मोटा न लगे।",
                    "कुर्ती पर भारी काम हो तो दुपट्टा हल्का रखें। कुर्ती सादी हो तो बॉर्डर या कढ़ाई वाला दुपट्टा जान डाल देता है।",
                    "मैरून, बॉटल ग्रीन और नेवी जैसे गहरे रंग सदाबहार हैं। दिन के फंक्शन के लिए हल्का शेड और कम काम चुनें।",
                    "एक ही चीज़ को उभारें: या तो बड़े झुमके, या भारी हार।",
                ]},
                {"h": "नरमी बनाए रखने के लिए देखभाल", "paras": [
                    "सबसे पहले केयर लेबल मानें। कढ़ाई वाले कई वेलवेट कपड़ों पर सिर्फ़ ड्राई क्लीन लिखा होता है। हाथ से धोने की इजाज़त हो तो ठंडा पानी और हल्का डिटर्जेंट लें, न निचोड़ें और न रगड़ें।",
                    "सामने की तरफ़ गर्म प्रेस न रखें, इससे रोएँ दब जाते हैं और चमकीले निशान पड़ सकते हैं। लेबल इजाज़त दे तो भाप दें, या नीचे मुलायम तौलिया बिछाकर उल्टी तरफ़ से हल्की आँच पर प्रेस करें।",
                    "इसे चौड़े हैंगर पर टाँगें या सूती कवर में ढीला तह करके रखें। ऊपर भारी कपड़े रखने से ऐसी सिलवटें पड़ती हैं जो आसानी से नहीं जातीं।",
                ]},
            ],
            "faq": [
                ("क्या दिन की शादी में वेलवेट पहन सकते हैं?", "हाँ, हल्का शेड और कम काम चुनें। गहरे रंग का भारी वेलवेट आमतौर पर शाम के फंक्शन में बेहतर लगता और महसूस होता है।"),
                ("क्या वेलवेट कुर्ती से ठंड रुक जाएगी?", "यह जॉर्जेट या शिफ़ॉन से गर्म है, पर ठंडी रात में थर्मल इनर या शॉल की ज़रूरत पड़ सकती है।"),
                ("क्या वेलवेट कुर्ती घर पर धो सकते हैं?", "तभी जब केयर लेबल इजाज़त दे। ड्राई क्लीन लिखा हो या कढ़ाई नाज़ुक हो तो घर पर न धोएँ।"),
            ],
        },
    },
    {
        "slug": "wear-heavy-earrings-comfortably",
        "date": "2026-12-09", "cat": "jhumka", "photo": "hero3",
        "links": [("Lightweight jhumkas", "हल्के झुमके", "lightweight jhumka earrings for women"),
                  ("Earring support chains", "कान चेन (सहारा)", "ear chain support for heavy earrings"),
                  ("Earring support patches", "ईयरलोब सपोर्ट पैच", "earlobe support patches for heavy earrings")],
        "related": ["wedding-guest-lehenga-saree-anarkali", "wedding-bag-potli-clutch-sling"],
        "en": {
            "title": "Wear heavy earrings without ear pain: chains, patches, tips",
            "label": "Jewellery notes",
            "desc": "How to wear heavy earrings and jhumkas without pain: ear chains, earlobe support patches, wider backs, and how to plan a long wedding day comfortably.",
            "card": "Ear chains, support patches and timing: comfort for a long function.",
            "intro": [
                "Big jhumkas and chandbalis look lovely in photos, but after a few hours the earlobe can start to ache and the earring begins to droop. The fix is mostly about sharing the weight and not wearing them longer than needed.",
                "These tips are for healthy piercings. Do not hang heavy earrings on a torn, swollen or infected earlobe.",
            ],
            "sections": [
                {"h": "Choose a lighter pair that looks big", "bullets": [
                    "Check the weight and length in the listing, not only the photo.",
                    "Hollow, filigree or cut-work designs can look large while weighing less than solid ones.",
                    "A wide stud top spreads the pressure better than a thin hook.",
                    "Fewer hanging beads and layers usually means less pull.",
                ]},
                {"h": "Share the weight", "bullets": [
                    "Ear chain or sahara: It hooks from the earring into your hair and takes some of the load. Match its colour to the earring.",
                    "Support patches: Small clear stickers on the back of the earlobe. Test one on your skin first, and skip them if they cause irritation.",
                    "Larger backs: A wide silicone or disc back keeps the earring upright instead of tipping forward.",
                    "Firm screw or push backs: Make sure they are secure but not pressing tight.",
                ]},
                {"h": "Plan the day", "paras": [
                    "Wear the pair at home for a short while before the function. If it already hurts, it will not get better after three hours.",
                    "Put the heavy pair on just before the main ritual or photos, and carry light studs in your bag to change into later.",
                    "Take them off at once if you feel sharp pain, burning or see redness or bleeding. If it does not settle, or the piercing hole looks stretched or torn, see a doctor.",
                ]},
            ],
            "faq": [
                ("Do ear chains really help?", "They can take some weight off the earlobe when fixed firmly into the hair. A loose chain only hangs there and does not help much."),
                ("My earrings tilt forward. What should I do?", "Try a wider back or a support patch. A very heavy hanging part with a tiny top will tilt more easily."),
                ("Can I sleep in my jhumkas?", "It is better not to. They can snag on the pillow or hair and pull the earlobe."),
            ],
        },
        "hi": {
            "title": "भारी झुमके बिना कान दर्द के कैसे पहनें: चेन, पैच और टिप्स",
            "label": "ज्वेलरी नोट्स",
            "desc": "शादी में भारी झुमकों से कान दुखते हैं? कान चेन, सपोर्ट पैच और अच्छे पेंच से वज़न बाँटने के आसान तरीके, और झुमके कब उतार देने चाहिए।",
            "card": "कान चेन, सपोर्ट पैच और सही टाइमिंग: लंबे फंक्शन में भी आराम।",
            "intro": [
                "बड़े झुमके और चाँदबालियाँ फोटो में कमाल लगती हैं, पर कुछ घंटों बाद कान की लौ दुखने लगती है और झुमका लटक जाता है। हल यही है कि वज़न बाँटा जाए और उन्हें ज़रूरत से ज़्यादा देर न पहना जाए।",
                "ये सुझाव स्वस्थ छेद वाले कानों के लिए हैं। कटी, सूजी या पकी हुई लौ में भारी झुमके न पहनें।",
            ],
            "sections": [
                {"h": "ऐसी जोड़ी चुनें जो बड़ी दिखे पर हल्की हो", "bullets": [
                    "सिर्फ़ फोटो नहीं, लिस्टिंग में वज़न और लंबाई भी देखें।",
                    "खोखले, जालीदार या कट-वर्क डिज़ाइन बड़े दिखते हैं पर ठोस झुमकों से हल्के हो सकते हैं।",
                    "पतले हुक की जगह चौड़ा टॉप दबाव को बेहतर बाँटता है।",
                    "लटकन और परतें जितनी कम, खिंचाव आमतौर पर उतना कम।",
                ]},
                {"h": "वज़न बाँटें", "bullets": [
                    "कान चेन या सहारा: झुमके से बालों में अटकती है और कुछ भार सँभाल लेती है। रंग झुमके से मिलता हुआ लें।",
                    "सपोर्ट पैच: कान की लौ के पीछे लगने वाले छोटे पारदर्शी स्टिकर। पहले त्वचा पर आज़माएँ, जलन हो तो न लगाएँ।",
                    "बड़े पेंच: चौड़ा सिलिकॉन या गोल पेंच झुमके को आगे झुकने से रोकता है।",
                    "पेंच कसा हुआ हो ताकि झुमका गिरे नहीं, पर इतना भी नहीं कि लौ दबे।",
                ]},
                {"h": "दिन की योजना बनाएँ", "paras": [
                    "फंक्शन से पहले घर पर थोड़ी देर पहनकर देखें। अगर तभी दुख रहा है तो तीन घंटे बाद आराम नहीं मिलने वाला।",
                    "भारी जोड़ी मुख्य रस्म या फोटो से ठीक पहले पहनें, और बाद में बदलने के लिए बैग में हल्के टॉप्स रखें।",
                    "तेज़ दर्द, जलन, लाली या ख़ून दिखे तो तुरंत उतार दें। आराम न आए, या छेद खिंचा या कटा लगे, तो डॉक्टर को दिखाएँ।",
                ]},
            ],
            "faq": [
                ("क्या कान चेन से सच में फ़र्क़ पड़ता है?", "बालों में अच्छी तरह अटकी हो तो लौ का कुछ वज़न कम कर सकती है। ढीली चेन बस लटकती रहती है और ख़ास मदद नहीं करती।"),
                ("मेरे झुमके आगे झुक जाते हैं, क्या करूँ?", "चौड़ा पेंच या सपोर्ट पैच आज़माएँ। छोटे टॉप के साथ बहुत भारी लटकन जल्दी झुकती है।"),
                ("क्या झुमके पहनकर सो सकते हैं?", "न सोएँ तो बेहतर है। वे तकिए या बालों में फँसकर लौ को खींच सकते हैं।"),
            ],
        },
    },
    {
        "slug": "mehndi-function-outfit-guide",
        "date": "2026-12-10", "cat": "coord", "photo": "p-mehndi-group",
        "links": [("Sharara sets", "शरारा सेट", "sharara set for women mehndi function"),
                  ("Sleeveless kurta sets", "स्लीवलेस कुर्ता सेट", "sleeveless kurta palazzo set for women"),
                  ("Printed co-ord sets", "प्रिंटेड को-ऑर्ड सेट", "printed ethnic co ord set for women")],
        "related": ["wedding-guest-lehenga-saree-anarkali", "wear-heavy-earrings-comfortably"],
        "en": {
            "title": "What to wear to a mehndi function",
            "label": "Wedding guide",
            "desc": "Choosing a mehndi function outfit: sleeves that stay clear of wet henna, easy bottoms, colours that forgive stains, and what to wear in a winter wedding season.",
            "card": "Sleeves, colours and comfort for the day your hands are busy.",
            "intro": [
                "A mehndi function is different from the rest of a wedding. You may sit for a long time with wet henna on both hands, unable to fix a dupatta or pull up a sleeve.",
                "So the best outfit is the one that looks cheerful and needs almost no adjusting once the cone comes out.",
            ],
            "sections": [
                {"h": "Start with the sleeves", "bullets": [
                    "Sleeveless, short or elbow sleeves keep fabric away from the henna. If you plan mehndi up the arm, check where the sleeve ends.",
                    "Avoid bell sleeves, long loose cuffs and dangling tassels near the wrist. They can drag through wet paste.",
                    "If you want full sleeves for warmth, choose a jacket or shawl that someone can easily put on or take off for you.",
                    "Remove tight bangles and rings before the application starts.",
                ]},
                {"h": "Choose an outfit you can sit in", "bullets": [
                    "Sharara or palazzo set: Roomy, festive and easy to sit in on a low seat or floor cushion.",
                    "Co-ord set or short kurta with wide trousers: Light to manage, with little fabric to hold up.",
                    "Anarkali or long dress: Comfortable, but check that the hem does not trail where you walk.",
                    "Dupatta: Pin it at the shoulder before you start, so it does not slide onto your hands.",
                ]},
                {"h": "Colours, stains and footwear", "paras": [
                    "Green, yellow, orange and bright pink are popular for mehndi. Prints and deeper shades hide a small henna mark better than plain white or pale pastel. Keep your most delicate outfit for another function.",
                    "Wear footwear you can slip on without using your hands. In December, an evening or open-air function can turn cold, so keep a warm layer ready before your hands are covered.",
                ]},
            ],
            "faq": [
                ("Can I wear a saree to a mehndi function?", "Yes, if you are comfortable in one. Pin the pleats and pallu firmly before the henna is applied, because you will not be able to fix them for a while."),
                ("Which colour is safest if I am worried about stains?", "A deeper green, mustard, rust or a busy print. Small marks show much less on these than on light plain fabric."),
                ("Should I wear jewellery to a mehndi?", "Light earrings and a maang tikka are enough. Leave hand jewellery off until the henna is dry and removed."),
            ],
        },
        "hi": {
            "title": "मेहंदी की रस्म में क्या पहनें",
            "label": "शादी गाइड",
            "desc": "मेहंदी फंक्शन का आउटफिट कैसे चुनें: गीली मेहंदी से बची रहने वाली स्लीव, आरामदायक बॉटम, दाग छिपाने वाले रंग और सर्दी के लिए सुझाव।",
            "card": "जब दोनों हाथ मेहंदी में हों, तब काम आने वाली स्लीव, रंग और आराम।",
            "intro": [
                "मेहंदी की रस्म शादी के बाक़ी फंक्शन से अलग होती है। हो सकता है आप देर तक दोनों हाथों में गीली मेहंदी लगाकर बैठी रहें, और न दुपट्टा ठीक कर पाएँ, न आस्तीन ऊपर चढ़ा पाएँ।",
                "इसलिए सबसे अच्छा आउटफिट वही है जो खिला-खिला दिखे और कोन चलने के बाद जिसे सँभालना न पड़े।",
            ],
            "sections": [
                {"h": "सबसे पहले आस्तीन देखें", "bullets": [
                    "स्लीवलेस, छोटी या कोहनी तक की स्लीव मेहंदी से दूर रहती है। बाँह तक मेहंदी लगवानी हो तो देख लें कि आस्तीन कहाँ ख़त्म होती है।",
                    "कलाई के पास बेल स्लीव, ढीले कफ़ और लटकन वाले डिज़ाइन से बचें। ये गीली मेहंदी में लग सकते हैं।",
                    "गर्मी के लिए फुल कवरेज चाहिए तो ऐसी जैकेट या शॉल रखें जिसे कोई और आसानी से पहना या उतार सके।",
                    "मेहंदी शुरू होने से पहले कसी हुई चूड़ियाँ और अंगूठियाँ उतार दें।",
                ]},
                {"h": "ऐसा आउटफिट जिसमें आराम से बैठ सकें", "bullets": [
                    "शरारा या पलाज़ो सेट: खुला-खुला, त्योहारी और नीची गद्दी पर बैठने में आसान।",
                    "को-ऑर्ड सेट या छोटी कुर्ती के साथ चौड़ी पैंट: हल्का, और उठाकर सँभालने लायक कपड़ा बहुत कम।",
                    "अनारकली या लंबी ड्रेस: आरामदायक, बस देख लें कि घेर ज़मीन पर न घिसटे।",
                    "दुपट्टा: शुरू में ही कंधे पर पिन कर लें, ताकि सरककर हाथों पर न आए।",
                ]},
                {"h": "रंग, दाग और फुटवियर", "paras": [
                    "मेहंदी में हरा, पीला, नारंगी और चटक गुलाबी खूब पहने जाते हैं। प्रिंट और गहरे शेड पर मेहंदी का छोटा निशान सादे सफ़ेद या हल्के पेस्टल के मुक़ाबले कम दिखता है। अपना सबसे नाज़ुक कपड़ा किसी और फंक्शन के लिए रखें।",
                    "ऐसा फुटवियर पहनें जो बिना हाथ लगाए पैर में आ जाए। दिसंबर में शाम या खुले में होने वाला फंक्शन ठंडा हो सकता है, इसलिए हाथों पर मेहंदी लगने से पहले गरम लेयर पास रख लें।",
                ]},
            ],
            "faq": [
                ("क्या मेहंदी फंक्शन में साड़ी पहन सकते हैं?", "हाँ, अगर आपको साड़ी में आराम रहता है। मेहंदी लगने से पहले प्लीट्स और पल्लू अच्छी तरह पिन कर लें, क्योंकि कुछ देर तक आप उन्हें ठीक नहीं कर पाएँगी।"),
                ("दाग का डर हो तो कौन-सा रंग पहनें?", "गहरा हरा, मस्टर्ड, रस्ट या घना प्रिंट। हल्के सादे कपड़े के मुक़ाबले इन पर छोटे निशान बहुत कम दिखते हैं।"),
                ("मेहंदी में कौन-सी ज्वेलरी पहनें?", "हल्के झुमके और माँग टीका काफ़ी हैं। हाथ के गहने मेहंदी सूखकर उतर जाने के बाद ही पहनें।"),
            ],
        },
    },
    {
        "slug": "warm-saree-winter-wedding",
        "date": "2026-12-10", "cat": "saree", "photo": "u-orange-saree",
        "links": [("Silk blend sarees", "सिल्क ब्लेंड साड़ी", "silk blend saree for women wedding"),
                  ("Full sleeve blouses", "फुल स्लीव ब्लाउज़", "full sleeve readymade blouse for women"),
                  ("Shawls for sarees", "साड़ी के लिए शॉल", "embroidered shawl for women saree")],
        "related": ["saree-for-beginners", "wash-store-woollens-at-home"],
        "en": {
            "title": "How to stay warm in a saree at a winter wedding",
            "label": "Winter guide",
            "desc": "Warm ways to wear a saree at a December or January wedding: fabric choice, full-sleeve blouses, hidden layers, shawl draping and safe footwear.",
            "card": "Warmer fabrics, blouses, hidden layers and neat shawl styling.",
            "intro": [
                "Winter weddings often run late into the night, on lawns and terraces. A saree can leave your arms, back and feet cold, and a bulky sweater thrown on top hides the whole look.",
                "A few choices made in advance keep you warm without covering up the saree.",
            ],
            "sections": [
                {"h": "Pick the saree and blouse for the weather", "bullets": [
                    "Silk and silk-blend sarees usually feel warmer than thin chiffon or georgette.",
                    "Velvet borders or a velvet blouse add a winter feel, with warmth where you need it.",
                    "Choose a full-sleeve or three-quarter sleeve blouse with a closed or higher back.",
                    "Ask the tailor for a lined blouse, and try it with your inner layer so it is not stitched too tight.",
                ]},
                {"h": "Layers that stay hidden", "bullets": [
                    "A fitted thermal top works under a blouse only if its neckline and sleeves do not show. Check with the actual blouse on.",
                    "Warm leggings can replace or go under the petticoat. If you tuck into leggings, test that the waistband holds the weight of the saree.",
                    "Thin socks work with closed footwear and keep your feet from getting chilled.",
                    "Closed juttis, pumps or low block heels are warmer and steadier than thin open sandals.",
                ]},
                {"h": "Style the shawl or jacket", "paras": [
                    "Drape a shawl over one shoulder, opposite the pallu, or across both shoulders like a cape and fasten it with a brooch. A plain shawl suits a heavily worked saree, while an embroidered one can lift a simple saree.",
                    "A short or long ethnic jacket is another option, especially if you want both hands free. Wear the full set at home, sit down and walk around, so you know nothing slips before the function.",
                ]},
            ],
            "faq": [
                ("Which saree fabric is warm for winter weddings?", "Silk, silk blends and heavier weaves are practical. Very thin chiffon and georgette need more layering."),
                ("Can I wear a thermal inside a saree blouse?", "Yes, if the blouse neckline and sleeves hide it and the blouse is not tight. Try both together before the day."),
                ("How do I wear a shawl without hiding my saree?", "Carry it on one shoulder or over both arms at the elbows, so the front pleats and border stay visible."),
            ],
        },
        "hi": {
            "title": "सर्दी की शादी में साड़ी पहनकर गरम कैसे रहें",
            "label": "सर्दी गाइड",
            "desc": "दिसंबर-जनवरी की शादी में साड़ी के साथ गरम रहने के तरीके: फैब्रिक, फुल स्लीव ब्लाउज़, अंदर की लेयर, शॉल ड्रेप और सही फुटवियर।",
            "card": "गरम फैब्रिक, ब्लाउज़, अंदर की लेयर और सलीके से शॉल।",
            "intro": [
                "सर्दी की शादियाँ अक्सर लॉन या छत पर देर रात तक चलती हैं। साड़ी में बाँहें, पीठ और पैर ठंडे पड़ सकते हैं, और ऊपर से मोटा स्वेटर डाल लें तो पूरा लुक छिप जाता है।",
                "पहले से लिए गए कुछ छोटे फ़ैसले आपको गरम रखते हैं और साड़ी भी दिखती रहती है।",
            ],
            "sections": [
                {"h": "मौसम के हिसाब से साड़ी और ब्लाउज़", "bullets": [
                    "सिल्क और सिल्क-ब्लेंड साड़ी आमतौर पर पतले शिफॉन या जॉर्जेट से गरम लगती हैं।",
                    "वेलवेट बॉर्डर या वेलवेट ब्लाउज़ सर्दी वाला लुक देता है और ज़रूरत की जगह गर्माहट भी।",
                    "फुल या थ्री-फोर्थ स्लीव ब्लाउज़ चुनें, जिसकी पीठ बंद या ऊँची हो।",
                    "दर्ज़ी से अस्तर वाला ब्लाउज़ बनवाएँ, और अंदर की लेयर के साथ पहनकर देखें ताकि तंग न सिले।",
                ]},
                {"h": "ऐसी लेयर जो दिखे नहीं", "bullets": [
                    "फिटेड थर्मल टॉप तभी पहनें जब उसका गला और आस्तीन ब्लाउज़ से बाहर न झाँके। असली ब्लाउज़ पहनकर जाँचें।",
                    "गरम लेगिंग पेटीकोट के नीचे या उसकी जगह पहनी जा सकती है। साड़ी लेगिंग में खोंसनी हो तो पहले देख लें कि इलास्टिक साड़ी का वज़न सँभाल पाती है।",
                    "बंद फुटवियर के साथ पतले मोज़े पैरों को ठंडा होने से बचाते हैं।",
                    "बंद जूती, पंप्स या नीची ब्लॉक हील पतले खुले सैंडल से ज़्यादा गरम और स्थिर रहती हैं।",
                ]},
                {"h": "शॉल या जैकेट कैसे पहनें", "paras": [
                    "शॉल को पल्लू के उलटे कंधे पर डालें, या दोनों कंधों पर केप की तरह ओढ़कर ब्रोच लगा लें। भारी काम वाली साड़ी पर सादी शॉल जँचती है, और सादी साड़ी को कढ़ाई वाली शॉल निखार देती है।",
                    "छोटी या लंबी एथनिक जैकेट भी अच्छा विकल्प है, ख़ासकर जब दोनों हाथ खाली चाहिए। पूरा लुक घर पर पहनकर बैठें और चलें, ताकि फंक्शन से पहले पता रहे कि कुछ सरक तो नहीं रहा।",
                ]},
            ],
            "faq": [
                ("सर्दी की शादी के लिए कौन-सा साड़ी फैब्रिक गरम है?", "सिल्क, सिल्क ब्लेंड और भारी बुनाई वाली साड़ियाँ काम की हैं। बहुत पतले शिफॉन और जॉर्जेट के साथ ज़्यादा लेयर चाहिए।"),
                ("क्या साड़ी के ब्लाउज़ के अंदर थर्मल पहन सकते हैं?", "हाँ, अगर ब्लाउज़ का गला और आस्तीन उसे छिपा लें और ब्लाउज़ तंग न हो। फंक्शन से पहले दोनों साथ पहनकर देखें।"),
                ("शॉल ऐसे कैसे लें कि साड़ी न छिपे?", "उसे एक कंधे पर या कोहनियों पर टिकाकर रखें, ताकि सामने की प्लीट्स और बॉर्डर दिखते रहें।"),
            ],
        },
    },
    {
        "slug": "artificial-jewellery-care-storage",
        "date": "2026-12-11", "cat": "jhumka", "photo": "g-jewellery",
        "links": [("Jewellery organiser boxes", "ज्वेलरी ऑर्गनाइज़र बॉक्स", "jewellery organiser box for earrings and necklace"),
                  ("Zip pouches for jewellery", "ज्वेलरी के ज़िप पाउच", "small zip lock pouches for jewellery storage"),
                  ("Jhumka earrings", "झुमके", "jhumka earrings for women")],
        "related": ["wear-heavy-earrings-comfortably", "wedding-bag-potli-clutch-sling"],
        "en": {
            "title": "How to stop artificial jewellery from turning black",
            "label": "Care guide",
            "desc": "Easy habits to keep artificial jhumkas, necklaces and bangles from darkening: when to wear them, how to wipe them after a function and how to store them.",
            "card": "Wipe, dry and store imitation jewellery so it stays bright longer.",
            "intro": [
                "Artificial jewellery often looks tired after a few weddings: the gold tone dulls, silver tones darken and stones lose their shine. Sweat, moisture, perfume and rough storage are the usual reasons.",
                "No routine keeps a plated piece new forever, but a few small habits slow the damage.",
            ],
            "sections": [
                {"h": "While getting ready", "bullets": [
                    "Put your jewellery on last, after lotion, makeup, perfume and hair spray have settled.",
                    "Take it off before washing your hands thoroughly, bathing or applying haldi.",
                    "Remove it before sleeping, so sweat does not stay on it all night and parts do not bend.",
                    "If a metal makes your skin itch or turn red, stop wearing that piece.",
                ]},
                {"h": "Clean it gently after the function", "bullets": [
                    "Wipe each piece with a soft dry cotton cloth to remove sweat and makeup.",
                    "Use a soft dry brush to clear powder from the gaps in jhumkas and necklaces.",
                    "Avoid soaking in water, soap, toothpaste or lemon. These can damage plating and loosen glued stones.",
                    "Let the piece sit in a dry, airy spot for a little while before you pack it.",
                ]},
                {"h": "Store each piece separately", "paras": [
                    "Keep every set in its own zip pouch or box compartment, with as little air inside the pouch as you can. This also stops chains from tangling and stones from getting scratched.",
                    "Wrap delicate pieces in soft cotton or tissue and keep the box away from the bathroom and damp cupboards. A small silica gel sachet in the box helps to take up moisture; keep sachets and small parts away from children and pets.",
                ]},
            ],
            "faq": [
                ("Why does artificial jewellery turn black?", "The base metal or coating reacts with air, moisture, sweat and chemicals such as perfume. Once the plating wears off, it darkens faster."),
                ("Can blackened jewellery be made new again?", "Often not fully at home. Wipe it gently first. If the plating has worn off, rubbing harder only removes more, so ask a jeweller or polisher whether it can be replated."),
                ("Should I apply nail polish on jewellery?", "Some people put clear polish on the side that touches the skin. It can wear off or leave a patchy look, so test a hidden spot first and keep it off stones and the front."),
            ],
        },
        "hi": {
            "title": "आर्टिफिशियल ज्वेलरी को काला पड़ने से कैसे बचाएँ",
            "label": "देखभाल गाइड",
            "desc": "झुमके, हार और चूड़ियों को काला पड़ने से बचाने की आसान आदतें: कब पहनें, फंक्शन के बाद कैसे पोंछें और कैसे सँभालकर रखें।",
            "card": "पोंछें, सुखाएँ और सही तरह रखें, ताकि चमक ज़्यादा दिन टिके।",
            "intro": [
                "दो-चार शादियों के बाद ही नकली गहने फीके लगने लगते हैं: सुनहरी चमक उतरती है, सिल्वर पर कालापन आता है और नग धुँधले पड़ जाते हैं। आम वजहें हैं पसीना, नमी, परफ्यूम और बेतरतीब रखना।",
                "पॉलिश वाली चीज़ हमेशा नई नहीं रह सकती, पर कुछ छोटी आदतें नुकसान को धीमा कर देती हैं।",
            ],
            "sections": [
                {"h": "तैयार होते समय", "bullets": [
                    "गहने सबसे आख़िर में पहनें, जब लोशन, मेकअप, परफ्यूम और हेयर स्प्रे लग चुके हों।",
                    "अच्छी तरह हाथ धोने, नहाने या हल्दी लगाने से पहले उतार दें।",
                    "सोने से पहले निकाल दें, ताकि रात भर पसीना न लगे और कोई हिस्सा मुड़े नहीं।",
                    "किसी धातु से खुजली या लाली हो तो वह गहना पहनना बंद कर दें।",
                ]},
                {"h": "फंक्शन के बाद हल्के हाथ से सफ़ाई", "bullets": [
                    "हर गहने को मुलायम सूखे सूती कपड़े से पोंछें, ताकि पसीना और मेकअप हट जाए।",
                    "झुमकों और हार की दरारों से पाउडर निकालने के लिए सूखा मुलायम ब्रश लें।",
                    "पानी, साबुन, टूथपेस्ट या नींबू में भिगोने से बचें। इनसे पॉलिश ख़राब हो सकती है और चिपके नग ढीले पड़ सकते हैं।",
                    "डिब्बे में रखने से पहले थोड़ी देर सूखी, हवादार जगह पर रहने दें।",
                ]},
                {"h": "हर सेट को अलग रखें", "paras": [
                    "हर सेट को अलग ज़िप पाउच या डिब्बे के अलग खाने में रखें, और पाउच से जितनी हो सके हवा निकाल दें। इससे चेन उलझती नहीं और नगों पर खरोंच भी नहीं पड़ती।",
                    "नाज़ुक गहनों को मुलायम सूती कपड़े या टिश्यू में लपेटें और डिब्बे को बाथरूम और सीलन वाली अलमारी से दूर रखें। डिब्बे में सिलिका जेल की छोटी पुड़िया नमी सोखने में मदद करती है; ऐसी पुड़िया और छोटे हिस्से बच्चों और पालतू जानवरों की पहुँच से दूर रखें।",
                ]},
            ],
            "faq": [
                ("नकली गहने काले क्यों पड़ जाते हैं?", "अंदर की धातु या ऊपर की परत हवा, नमी, पसीने और परफ्यूम जैसे केमिकल से रिएक्ट करती है। पॉलिश घिस जाए तो कालापन और जल्दी आता है।"),
                ("क्या काले पड़े गहने फिर नए हो सकते हैं?", "घर पर अक्सर पूरी तरह नहीं। पहले हल्के से पोंछकर देखें। पॉलिश उतर चुकी हो तो ज़ोर से रगड़ने पर और उतरेगी, इसलिए सुनार या पॉलिश वाले से दोबारा पॉलिश के बारे में पूछें।"),
                ("क्या गहनों पर नेल पॉलिश लगानी चाहिए?", "कुछ लोग त्वचा से लगने वाली तरफ़ पारदर्शी नेल पॉलिश लगाते हैं। वह उखड़ सकती है या धब्बेदार दिख सकती है, इसलिए पहले छिपे हिस्से पर आज़माएँ और नगों व सामने की तरफ़ न लगाएँ।"),
            ],
        },
    },
    {
        "slug": "office-college-tote-bag-guide",
        "date": "2026-12-11", "cat": "bag", "photo": "cat-bag",
        "links": [("Tote bags with zip", "ज़िप वाले टोट बैग", "tote bag with zip for women office"),
                  ("Laptop tote bags", "लैपटॉप टोट बैग", "laptop tote bag for women"),
                  ("Bag organiser inserts", "बैग ऑर्गनाइज़र", "handbag organiser insert for tote bag")],
        "related": ["wedding-bag-potli-clutch-sling", "plain-kurta-set-four-ways"],
        "en": {
            "title": "Choosing a tote bag for office or college",
            "label": "Buying guide",
            "desc": "What to check before buying a daily tote bag online: size for your laptop or files, strap comfort, zip, pockets, material, stitching and easy care.",
            "card": "Size, straps, zip and pockets: what makes a daily bag work.",
            "intro": [
                "A tote is the bag many of us carry every day, so it has to do more than look nice. The common problems are a laptop that does not fit, straps that dig into the shoulder and keys that vanish at the bottom.",
                "A few minutes with the listing details can prevent most of them.",
            ],
            "sections": [
                {"h": "Get the size right", "bullets": [
                    "List what you carry on a normal day: laptop or notebooks, lunch box, bottle, charger and pouch.",
                    "Compare your laptop's actual width and height with the bag's inside measurements. A screen size in the title is not enough.",
                    "Check the depth of the bag. A slim tote may hold files but not a lunch box.",
                    "If you are petite, check the bag's height and the strap drop so it does not hang too low.",
                ]},
                {"h": "Comfort and safety", "bullets": [
                    "Wider straps are usually easier on the shoulder than thin ones when the bag is full.",
                    "The strap should be long enough to go over a winter jacket or sweater.",
                    "For buses and metros, choose a top zip rather than a single button or an open mouth.",
                    "One inner zip pocket for cash and keys and one slot for the phone save a lot of searching.",
                ]},
                {"h": "Material and care", "paras": [
                    "Canvas is light and casual, which suits college. Faux leather looks neater for office and wipes clean, though it can crack or peel with time. Nylon is light and handy in light rain, but check whether the listing actually calls it water resistant.",
                    "Look at customer photos for the shape of the filled bag and the stitching where the straps join. Do not overload it, keep the water bottle tightly closed and upright, and empty the bag once a week to wipe it out.",
                ]},
            ],
            "faq": [
                ("Which colour tote goes with most outfits?", "Black, tan, brown or navy work with both kurtas and western wear, and they show marks less than very light shades."),
                ("Can I carry my laptop in a tote bag?", "Yes, if it fits the inside measurements. A padded sleeve or compartment is better, because an ordinary tote gives little protection from knocks."),
                ("Tote or backpack for college?", "A tote is easy to open and looks smart. If you carry heavy books or walk a lot, a backpack spreads the weight over both shoulders."),
            ],
        },
        "hi": {
            "title": "ऑफिस या कॉलेज के लिए टोट बैग कैसे चुनें",
            "label": "खरीद गाइड",
            "desc": "रोज़ का टोट बैग ऑनलाइन लेने से पहले क्या देखें: लैपटॉप या फ़ाइल के हिसाब से साइज़, पट्टी का आराम, ज़िप, पॉकेट, मटीरियल और सिलाई।",
            "card": "साइज़, पट्टी, ज़िप और पॉकेट: रोज़ के बैग में क्या ज़रूरी है।",
            "intro": [
                "टोट वह बैग है जो हममें से कई रोज़ लेकर निकलती हैं, इसलिए सिर्फ़ सुंदर होना काफ़ी नहीं। आम दिक्कतें हैं लैपटॉप का न आना, कंधे में चुभती पट्टी और बैग की तली में गुम होती चाबियाँ।",
                "लिस्टिंग की डिटेल पर दो-चार मिनट लगाएँ तो इनमें से ज़्यादातर से बचा जा सकता है।",
            ],
            "sections": [
                {"h": "सही साइज़ चुनें", "bullets": [
                    "आम दिन का सामान गिन लें: लैपटॉप या कॉपियाँ, टिफ़िन, बोतल, चार्जर और पाउच।",
                    "अपने लैपटॉप की असली चौड़ाई और ऊँचाई को बैग के अंदर के नाप से मिलाएँ। टाइटल में लिखा स्क्रीन साइज़ काफ़ी नहीं है।",
                    "बैग की गहराई भी देखें। पतले टोट में फ़ाइल तो आ जाती है, टिफ़िन शायद न आए।",
                    "कद छोटा हो तो बैग की ऊँचाई और पट्टी की लटकन देखें, ताकि बैग बहुत नीचे न झूले।",
                ]},
                {"h": "आराम और सुरक्षा", "bullets": [
                    "भरे हुए बैग में पतली पट्टी के मुक़ाबले चौड़ी पट्टी आमतौर पर कंधे पर कम चुभती है।",
                    "पट्टी इतनी लंबी हो कि सर्दी की जैकेट या स्वेटर के ऊपर भी कंधे पर आ जाए।",
                    "बस और मेट्रो के सफ़र के लिए सिर्फ़ बटन या खुले मुँह की जगह ऊपर ज़िप वाला बैग लें।",
                    "पैसे और चाबी के लिए अंदर एक ज़िप पॉकेट और फोन के लिए अलग खाना हो तो बार-बार टटोलना नहीं पड़ता।",
                ]},
                {"h": "मटीरियल और देखभाल", "paras": [
                    "कैनवस हल्का और कैज़ुअल होता है, कॉलेज के लिए अच्छा। फ़ॉक्स लेदर ऑफिस में सलीकेदार लगता है और पोंछकर साफ़ हो जाता है, पर समय के साथ उखड़ या चटक सकता है। नायलॉन हल्का है और हल्की बारिश में काम का, पर देख लें कि लिस्टिंग में उसे वाटर रेज़िस्टेंट लिखा है या नहीं।",
                    "ग्राहकों की फोटो में भरे बैग की शेप और पट्टी के जोड़ की सिलाई देखें। बैग में ज़रूरत से ज़्यादा वज़न न भरें, बोतल कसकर बंद करके सीधी रखें, और हफ़्ते में एक बार खाली करके अंदर से पोंछ लें।",
                ]},
            ],
            "faq": [
                ("किस रंग का टोट ज़्यादातर कपड़ों के साथ चलता है?", "काला, टैन, भूरा या नेवी। ये कुर्ता और वेस्टर्न दोनों के साथ जँचते हैं और बहुत हल्के रंगों के मुक़ाबले इन पर दाग कम दिखते हैं।"),
                ("क्या टोट बैग में लैपटॉप ले जा सकते हैं?", "हाँ, अगर अंदर के नाप में आ जाए। गद्देदार खाना या स्लीव हो तो बेहतर, क्योंकि सादा टोट टक्कर से ख़ास बचाव नहीं करता।"),
                ("कॉलेज के लिए टोट लें या बैकपैक?", "टोट खोलने में आसान और स्मार्ट लगता है। भारी किताबें हों या बहुत चलना पड़े तो बैकपैक वज़न दोनों कंधों पर बाँट देता है।"),
            ],
        },
    },
    {
        "slug": "winter-jacket-buying-guide-women",
        "date": "2026-12-12", "cat": "jacket", "photo": "cat-jacket",
        "links": [("Puffer jackets", "पफ़र जैकेट", "puffer jacket for women"),
                  ("Fleece jackets", "फ्लीस जैकेट", "fleece jacket for women"),
                  ("Long coats", "लॉन्ग कोट", "long coat for women winter")],
        "related": ["wash-store-woollens-at-home", "winter-party-dress-stay-warm"],
        "en": {
            "title": "How to choose a winter jacket: warmth, length and fit",
            "label": "Buying guide",
            "desc": "What to check before buying a women's winter jacket online: puffer, fleece or wool, the right length, size over sweaters, zip, pockets and easy washing.",
            "card": "Puffer, fleece or wool, and how to get the size right.",
            "intro": [
                "A winter jacket is something you wear again and again for weeks, so a poor choice bothers you every morning. The photo tells you the style, but not how warm or how comfortable it will be.",
                "Think first about your day: how cold it gets where you live, how you travel and what you usually wear underneath.",
            ],
            "sections": [
                {"h": "Pick the type by your weather", "bullets": [
                    "Puffer or quilted jacket: Warm without much weight. Good for cold mornings and two-wheeler rides, though it can look bulky.",
                    "Fleece jacket: Soft and light. Enough for mild winters and indoors, but wind passes through it easily.",
                    "Wool or wool-blend coat: Looks neat for office and functions. It is heavier and needs gentler care.",
                    "Denim or short casual jacket: Good for style and a slight chill, not for real cold.",
                ]},
                {"h": "Length and fit", "bullets": [
                    "Waist length: Easy with jeans and trousers, and does not get in the way while sitting.",
                    "Hip length: Covers more and is a practical everyday choice.",
                    "Knee length: The warmest option, and it covers most of a kurta. Check that you can walk and climb stairs easily in it.",
                    "Measure your chest over the sweater you normally wear, then compare it with the size chart.",
                    "When you try it, raise your arms and hug yourself. The back and armholes should not pull.",
                ]},
                {"h": "Small details that matter", "paras": [
                    "Look for a zip that closes high up, cuffs that sit close at the wrist and at least one pocket with a zip. A hood is useful in fog and wind, and a detachable one gives you both options.",
                    "Read the fabric and filling details and the care label. If it says dry clean only, add that to your decision. Check the return policy, and try the jacket at home with tags on before wearing it out.",
                ]},
            ],
            "faq": [
                ("Which jacket is best for riding a scooter?", "One with a wind-resistant outer layer, a high zip and close cuffs. A puffer or quilted jacket often works, but check the listing details."),
                ("Which colour is the most useful?", "Black, navy, olive, brown or maroon go with most clothes and show marks less than very light colours."),
                ("Can I wear a jacket over a kurta?", "Yes. A short jacket works with a straight kurta and trousers, while a long coat covers the kurta neatly. Make sure the kurta does not bunch up inside."),
            ],
        },
        "hi": {
            "title": "विंटर जैकेट कैसे चुनें: गर्माहट, लंबाई और फिटिंग",
            "label": "खरीद गाइड",
            "desc": "महिलाओं की विंटर जैकेट ऑनलाइन लेने से पहले क्या देखें: पफ़र, फ्लीस या ऊनी, सही लंबाई, स्वेटर के ऊपर का साइज़, ज़िप, पॉकेट और धुलाई।",
            "card": "पफ़र, फ्लीस या ऊनी, और सही साइज़ कैसे लें।",
            "intro": [
                "विंटर जैकेट हफ़्तों तक बार-बार पहनी जाती है, इसलिए ग़लत चुनाव हर सुबह खटकता है। फोटो से स्टाइल तो पता चलता है, पर ये नहीं कि वह कितनी गर्म और आरामदायक होगी।",
                "पहले अपना दिन सोचें: आपके यहाँ ठंड कितनी पड़ती है, आप आती-जाती कैसे हैं और अंदर आमतौर पर क्या पहनती हैं।",
            ],
            "sections": [
                {"h": "मौसम के हिसाब से जैकेट चुनें", "bullets": [
                    "पफ़र या क्विल्टेड जैकेट: कम वज़न में अच्छी गर्माहट। ठंडी सुबह और स्कूटी के सफ़र के लिए अच्छी, हालाँकि थोड़ी फूली हुई दिख सकती है।",
                    "फ्लीस जैकेट: मुलायम और हल्की। हल्की सर्दी और घर के अंदर के लिए काफ़ी, पर हवा इसमें से आसानी से निकल जाती है।",
                    "ऊनी या वूल-ब्लेंड कोट: ऑफिस और फंक्शन में सलीकेदार लगता है। भारी होता है और देखभाल भी ध्यान से करनी पड़ती है।",
                    "डेनिम या छोटी कैज़ुअल जैकेट: स्टाइल और हल्की ठंड के लिए अच्छी, कड़ाके की सर्दी के लिए नहीं।",
                ]},
                {"h": "लंबाई और फिटिंग", "bullets": [
                    "कमर तक: जींस और ट्राउज़र के साथ आसान, और बैठते समय अटकती नहीं।",
                    "हिप तक: ज़्यादा ढकती है और रोज़ के लिए व्यावहारिक चुनाव है।",
                    "घुटने तक: सबसे गर्म, और कुर्ता लगभग पूरा ढक जाता है। देख लें कि चलने और सीढ़ी चढ़ने में दिक्कत न हो।",
                    "जो स्वेटर आमतौर पर पहनती हैं, उसे पहनकर सीने का नाप लें और साइज़ चार्ट से मिलाएँ।",
                    "पहनकर देखते समय हाथ ऊपर उठाएँ और खुद को बाँहों में भरें। पीठ और आर्महोल पर खिंचाव नहीं होना चाहिए।",
                ]},
                {"h": "छोटी चीज़ें जो काम आती हैं", "paras": [
                    "ऊपर तक बंद होने वाली ज़िप, कलाई पर कसे कफ़ और कम से कम एक ज़िप वाली पॉकेट देखें। कोहरे और हवा में हुड काम आता है, और निकलने वाला हुड हो तो दोनों विकल्प रहते हैं।",
                    "फैब्रिक, अंदर की भराई और केयर लेबल की जानकारी पढ़ें। अगर सिर्फ़ ड्राई क्लीन लिखा है, तो खरीदने से पहले ये भी सोच लें। रिटर्न पॉलिसी देखें, और बाहर पहनने से पहले टैग लगे रहने पर घर में पहनकर जाँच लें।",
                ]},
            ],
            "faq": [
                ("स्कूटी चलाने के लिए कौन-सी जैकेट ठीक है?", "जिसकी बाहरी परत हवा रोकती हो, ज़िप ऊपर तक आए और कफ़ कसे हों। पफ़र या क्विल्टेड जैकेट अक्सर अच्छी रहती है, पर लिस्टिंग की डिटेल ज़रूर देखें।"),
                ("कौन-सा रंग सबसे ज़्यादा काम आता है?", "काला, नेवी, ऑलिव, भूरा या मैरून। ये ज़्यादातर कपड़ों के साथ चलते हैं और बहुत हल्के रंगों के मुक़ाबले इन पर दाग कम दिखते हैं।"),
                ("क्या कुर्ते के ऊपर जैकेट पहन सकती हैं?", "हाँ। सीधे कुर्ते और ट्राउज़र के साथ छोटी जैकेट अच्छी लगती है, और लॉन्ग कोट कुर्ते को सलीके से ढक लेता है। बस अंदर कुर्ता सिमटकर इकट्ठा न हो।"),
            ],
        },
    },
    {
        "slug": "winter-co-ord-set-guide",
        "date": "2026-12-12", "cat": "coord", "photo": "u-navy-printed-coord",
        "links": [("Winter co-ord sets", "विंटर को-ऑर्ड सेट", "winter co ord set for women"),
                  ("Woollen co-ord sets", "ऊनी को-ऑर्ड सेट", "woollen co ord set for women"),
                  ("Velvet co-ord sets", "वेलवेट को-ऑर्ड सेट", "velvet co ord set for women")],
        "related": ["velvet-kurta-set-buying-care", "plain-kurta-set-four-ways"],
        "en": {
            "title": "Winter co-ord sets: which fabric to pick and how to wear it",
            "label": "Buying guide",
            "desc": "How to choose a winter co-ord set: wool knit, velvet, fleece or corduroy, what to check for fit and comfort, and easy ways to style it at home and outside.",
            "card": "Fabrics, fit checks and easy ways to wear one set.",
            "intro": [
                "A co-ord set solves the morning question of what goes with what: the top and bottom already match. In winter the fabric matters much more than the print, because a thin set will leave you reaching for extra layers.",
                "Decide where you will wear it most, at home, at work or on outings, and choose from there.",
            ],
            "sections": [
                {"h": "Winter fabrics to look for", "bullets": [
                    "Wool-blend or acrylic knit: Warm and stretchy, comfortable for long hours. Some knits form small fuzz balls over time or feel itchy.",
                    "Velvet: Rich look for evenings and family functions. Check that it is lined or soft against the skin.",
                    "Fleece: Cosy for home and travel, with a casual look.",
                    "Corduroy: Structured and smart for college or casual office days. Less stretchy, so check the size carefully.",
                ]},
                {"h": "Check before you buy", "bullets": [
                    "Read the size chart for both pieces. The top may fit while the pant is tight or long.",
                    "Look at the waistband: elastic with a drawstring is the most forgiving.",
                    "Leave a little room if you plan to wear a warm inner underneath.",
                    "Check the fabric composition in the listing, as the word winter in a title does not guarantee warmth.",
                    "Pockets and a neckline that does not sag make a set much more useful.",
                ]},
                {"h": "Wear it more than one way", "paras": [
                    "For work, add closed shoes, small earrings and a structured bag. For an outing, try a long coat or short jacket over it with sneakers or boots. At home, warm socks and the set are enough.",
                    "Use the pieces separately too: the top with jeans, and the pant with a plain sweater. Wash both pieces together each time, even if you wore only one, so their colour stays matched.",
                ]},
            ],
            "faq": [
                ("Can I wear a co-ord set to the office?", "Yes, if the colour is calm, the fit is neat and your office dress code allows it. Skip very loose or lounge-style fleece sets."),
                ("Are winter co-ord sets warm enough on their own?", "In mild cold, often yes. In colder places you will need a thermal inner or a jacket."),
                ("How do I wash a knit or velvet set?", "Follow the care label. Usually a gentle wash in cold water with a mild detergent, inside out, and drying in shade. Do not wring knits hard."),
            ],
        },
        "hi": {
            "title": "विंटर को-ऑर्ड सेट: कौन-सा फैब्रिक लें और कैसे पहनें",
            "label": "खरीद गाइड",
            "desc": "सर्दी का को-ऑर्ड सेट कैसे चुनें: ऊनी निट, वेलवेट, फ्लीस या कॉरडरॉय, फिटिंग और आराम में क्या देखें, और घर व बाहर पहनने के आसान तरीके।",
            "card": "फैब्रिक, फिटिंग की जाँच और एक सेट पहनने के कई तरीके।",
            "intro": [
                "को-ऑर्ड सेट सुबह का सबसे आम सवाल हल कर देता है कि किसके साथ क्या पहनें, क्योंकि टॉप और बॉटम पहले से मैच होते हैं। सर्दी में प्रिंट से ज़्यादा फैब्रिक मायने रखता है, पतला सेट लिया तो ऊपर से कई परतें डालनी पड़ेंगी।",
                "पहले तय करें कि इसे सबसे ज़्यादा कहाँ पहनेंगी, घर में, काम पर या बाहर, और उसी हिसाब से चुनें।",
            ],
            "sections": [
                {"h": "सर्दी के फैब्रिक", "bullets": [
                    "वूल-ब्लेंड या ऐक्रेलिक निट: गर्म और खिंचने वाला, लंबे समय तक आरामदायक। कुछ निट पर समय के साथ रोएँ की गोलियाँ बन जाती हैं या त्वचा पर चुभन होती है।",
                    "वेलवेट: शाम के कार्यक्रम और फैमिली फंक्शन के लिए रिच लुक। देखें कि अस्तर हो या त्वचा पर मुलायम लगे।",
                    "फ्लीस: घर और सफ़र के लिए आरामदेह, लुक कैज़ुअल रहता है।",
                    "कॉरडरॉय: कॉलेज या कैज़ुअल ऑफिस के लिए सधा हुआ लुक। कम खिंचता है, इसलिए साइज़ ध्यान से चुनें।",
                ]},
                {"h": "खरीदने से पहले देखें", "bullets": [
                    "टॉप और पैंट दोनों का साइज़ चार्ट पढ़ें। हो सकता है टॉप ठीक आए पर पैंट तंग या लंबी निकले।",
                    "कमर की पट्टी देखें: इलास्टिक के साथ डोरी वाली सबसे आसानी से फिट होती है।",
                    "अंदर गर्म इनर पहनना हो तो थोड़ी गुंजाइश रखें।",
                    "लिस्टिंग में फैब्रिक की जानकारी पढ़ें, सिर्फ़ टाइटल में विंटर लिखा होने से कपड़ा गर्म नहीं हो जाता।",
                    "पॉकेट हों और गला ढीला होकर न लटके, तो सेट ज़्यादा काम का रहता है।",
                ]},
                {"h": "एक सेट, कई तरीके", "paras": [
                    "काम पर बंद जूते, छोटे इयररिंग और सधा हुआ बैग जोड़ें। बाहर जाना हो तो ऊपर लॉन्ग कोट या छोटी जैकेट और साथ में स्नीकर्स या बूट पहनें। घर पर सेट के साथ गर्म मोज़े ही काफ़ी हैं।",
                    "दोनों पीस अलग-अलग भी पहनें: टॉप जींस के साथ और पैंट सादे स्वेटर के साथ। एक ही पीस पहना हो तब भी दोनों को साथ धोएँ, ताकि रंग एक जैसा बना रहे।",
                ]},
            ],
            "faq": [
                ("क्या को-ऑर्ड सेट ऑफिस में पहन सकती हैं?", "हाँ, अगर रंग शांत हो, फिटिंग सधी हो और ऑफिस के ड्रेस कोड में चलता हो। बहुत ढीले या घर जैसे दिखने वाले फ्लीस सेट से बचें।"),
                ("क्या विंटर को-ऑर्ड सेट अकेले काफ़ी गर्म होता है?", "हल्की ठंड में अक्सर हाँ। ज़्यादा ठंडी जगहों पर थर्मल इनर या जैकेट चाहिए होगी।"),
                ("निट या वेलवेट सेट कैसे धोएँ?", "केयर लेबल के हिसाब से। आमतौर पर ठंडे पानी में हल्के डिटर्जेंट से, उलटा करके धीरे धोएँ और छाँव में सुखाएँ। निट को ज़ोर से न निचोड़ें।"),
            ],
        },
    },
    {
        "slug": "woollen-kurti-buying-guide",
        "date": "2026-12-13", "cat": "kurti", "photo": "g-shopping",
        "links": [("Woollen kurtis", "ऊनी कुर्ती", "woollen kurti for women winter"),
                  ("Woollen kurta sets", "ऊनी कुर्ता सेट", "woollen kurta set for women"),
                  ("Thermal inners", "थर्मल इनर", "thermal inner wear for women")],
        "related": ["wash-store-woollens-at-home", "kurti-neckline-sleeve-guide", "winter-jacket-buying-guide-women"],
        "en": {
            "title": "Woollen kurtis: how to pick one that is warm and not itchy",
            "label": "Buying guide",
            "desc": "How to choose a woollen kurti: what the fabric label means, avoiding itch, checking thickness and fit, what to wear under it and how to care for it.",
            "card": "Read the fabric label, avoid the itch and get the fit right.",
            "intro": [
                "A woollen kurti keeps the ease of everyday ethnic wear and adds warmth. But listings use words like woollen and winter loosely, and two kurtis that look alike in photos can feel very different on a cold morning.",
                "Before comparing colours and prints, spend a minute on the fabric details, the size chart and the care instructions.",
            ],
            "sections": [
                {"h": "What the fabric label tells you", "bullets": [
                    "Pure wool: Warm, but it can feel scratchy on sensitive skin and needs careful washing.",
                    "Wool blend: Wool mixed with other fibres. Often softer and easier to manage. Check how much wool is actually listed.",
                    "Acrylic: Light, soft to start with and easy to find. It can develop small fuzz balls with rubbing.",
                    "Woollen-feel or pashmina-style: These names describe the look or touch, not necessarily the fibre. Read the composition line.",
                ]},
                {"h": "Fit and comfort checks", "bullets": [
                    "Keep enough room at the armhole and upper arm for a thermal inner.",
                    "Check the neckline. If a high or tight neck bothers you, choose a V-neck or a notch neck and wear an inner that does not show.",
                    "Look for side slits if you walk a lot or ride a two-wheeler.",
                    "Check the length against your bottom wear: straight pants, churidar or warm leggings.",
                    "Look at customer photos to judge thickness. Studio light can make a thin knit look dense.",
                ]},
                {"h": "Styling and care", "paras": [
                    "A plain woollen kurti works for the office with straight pants and small studs. For a family get-together, add a printed stole or shawl and juttis. If the kurti has a busy print, keep the bottom and stole plain.",
                    "Follow the care label first. Where hand washing is allowed, use cold water and a mild detergent, press out water gently and dry flat in shade. Fold it for storage, as a heavy knit can stretch on a hanger.",
                ]},
            ],
            "faq": [
                ("Why does my woollen kurti itch?", "The fibre may not suit your skin. A thin cotton or thermal inner with full sleeves usually helps, and softer blends are worth trying next time."),
                ("Are woollen kurtis good for office wear?", "Yes. Solid colours and small patterns look neat. Check that the room is not so warm that a thick knit becomes uncomfortable."),
                ("What can I wear under a woollen kurti?", "A slim thermal or a fitted cotton full-sleeve top with a neckline lower than the kurti's, so it stays hidden."),
            ],
        },
        "hi": {
            "title": "ऊनी कुर्ती: गर्म और बिना चुभन वाली कैसे चुनें",
            "label": "खरीद गाइड",
            "desc": "ऊनी कुर्ती कैसे चुनें: फैब्रिक लेबल का मतलब, चुभन से बचाव, मोटाई और फिटिंग की जाँच, अंदर क्या पहनें और देखभाल कैसे करें।",
            "card": "फैब्रिक लेबल पढ़ें, चुभन से बचें और सही फिट चुनें।",
            "intro": [
                "ऊनी कुर्ती में रोज़ के एथनिक पहनावे का आराम भी मिलता है और गर्माहट भी। पर लिस्टिंग में ऊनी और विंटर जैसे शब्द काफ़ी खुले मन से लिखे जाते हैं, और फोटो में एक जैसी दिखने वाली दो कुर्तियाँ ठंडी सुबह में बिल्कुल अलग महसूस हो सकती हैं।",
                "रंग और प्रिंट की तुलना से पहले एक मिनट फैब्रिक की जानकारी, साइज़ चार्ट और धोने के निर्देश पर दें।",
            ],
            "sections": [
                {"h": "फैब्रिक लेबल क्या बताता है", "bullets": [
                    "प्योर वूल: गर्म रहती है, पर संवेदनशील त्वचा पर चुभ सकती है और धुलाई में ध्यान माँगती है।",
                    "वूल ब्लेंड: ऊन के साथ दूसरे रेशे मिले होते हैं। अक्सर मुलायम और संभालने में आसान। देखें कि असल में कितनी ऊन लिखी है।",
                    "ऐक्रेलिक: हल्का, शुरू में मुलायम और आसानी से मिलने वाला। रगड़ से इस पर रोएँ की गोलियाँ बन सकती हैं।",
                    "वूलन-फील या पश्मीना-स्टाइल: ये नाम लुक या छूने का एहसास बताते हैं, ज़रूरी नहीं कि रेशा भी वही हो। कम्पोज़िशन वाली लाइन पढ़ें।",
                ]},
                {"h": "फिटिंग और आराम की जाँच", "bullets": [
                    "आर्महोल और बाजू में इतनी जगह रखें कि अंदर थर्मल इनर आ जाए।",
                    "गला देखें। ऊँचा या तंग गला परेशान करता हो तो वी-नेक या नॉच नेक लें और अंदर ऐसा इनर पहनें जो दिखे नहीं।",
                    "ज़्यादा पैदल चलती हैं या स्कूटी चलाती हैं तो साइड स्लिट वाली कुर्ती देखें।",
                    "लंबाई को अपने बॉटम के साथ सोचें: स्ट्रेट पैंट, चूड़ीदार या गर्म लेगिंग।",
                    "मोटाई का अंदाज़ा लगाने के लिए ग्राहकों की फोटो देखें। स्टूडियो की रोशनी में पतली निट भी घनी दिख सकती है।",
                ]},
                {"h": "स्टाइलिंग और देखभाल", "paras": [
                    "ऑफिस के लिए सादी ऊनी कुर्ती, स्ट्रेट पैंट और छोटे स्टड काफ़ी हैं। घर-परिवार के मिलने-जुलने में प्रिंटेड स्टोल या शॉल और जूती जोड़ें। कुर्ती का प्रिंट भारी हो तो बॉटम और स्टोल सादे रखें।",
                    "सबसे पहले केयर लेबल मानें। जहाँ हाथ से धोने की इजाज़त हो, वहाँ ठंडे पानी और हल्के डिटर्जेंट से धोएँ, पानी धीरे से दबाकर निकालें और छाँव में समतल सुखाएँ। भारी निट हैंगर पर खिंच सकती है, इसलिए तह करके रखें।",
                ]},
            ],
            "faq": [
                ("मेरी ऊनी कुर्ती चुभती क्यों है?", "हो सकता है वह रेशा आपकी त्वचा को सूट न करता हो। अंदर पूरी बाजू का पतला सूती या थर्मल इनर पहनने से आमतौर पर आराम मिलता है, और अगली बार मुलायम ब्लेंड आज़माएँ।"),
                ("क्या ऊनी कुर्ती ऑफिस के लिए ठीक है?", "हाँ। सॉलिड रंग और छोटे पैटर्न सलीकेदार लगते हैं। बस ध्यान रखें कि अंदर का कमरा इतना गर्म न हो कि मोटी निट भारी लगने लगे।"),
                ("ऊनी कुर्ती के नीचे क्या पहनें?", "पतला थर्मल या फिट सूती फुल-स्लीव टॉप, जिसका गला कुर्ती से नीचा हो ताकि वह छिपा रहे।"),
            ],
        },
    },
    {
        "slug": "dress-length-guide-mini-midi-maxi",
        "date": "2026-12-13", "cat": "dress", "photo": "cat-dress",
        "links": [("Midi dresses", "मिडी ड्रेस", "midi dress for women"),
                  ("Maxi dresses", "मैक्सी ड्रेस", "maxi dress for women"),
                  ("A-line dresses", "ए-लाइन ड्रेस", "a line dress for women")],
        "related": ["winter-party-dress-stay-warm", "fabric-guide-cotton-rayon-georgette"],
        "en": {
            "title": "Mini, midi or maxi: how to choose the right dress length",
            "label": "Style notes",
            "desc": "Mini, midi and maxi dress lengths explained: how to check where a dress will fall on you, which suits each occasion, and what to check before ordering.",
            "card": "Check where the hem will fall before you order.",
            "intro": [
                "The same dress can be knee length on one person and mid-calf on another. That is why a model photo alone is not enough when you shop online, especially with New Year plans coming up and little time for an exchange.",
                "A measuring tape and two minutes will tell you more than the word midi in a title.",
            ],
            "sections": [
                {"h": "Check where it will fall", "bullets": [
                    "Stand straight and measure from the top of your shoulder, near the neck, down over the bust to the point where you want the hem.",
                    "Compare that number with the dress length in the size chart.",
                    "Note the model's height if the listing gives it. If you are shorter than the model, the dress will fall lower on you.",
                    "Allow for your footwear: heels change how a long dress hangs.",
                ]},
                {"h": "Which length for which day", "bullets": [
                    "Mini or above the knee: Good for parties and holidays. In winter, pair with warm stockings and boots.",
                    "Knee length: A tidy, easy choice for office events and lunches.",
                    "Midi: Falls between knee and ankle. Very versatile. A hem at the narrower part of the leg usually looks neater than one at the widest part of the calf.",
                    "Maxi: Comfortable and dressy for evenings. It should clear the floor enough that you can climb stairs without stepping on it.",
                ]},
                {"h": "If you are petite or tall", "paras": [
                    "Petite frames often find a defined waist, a V-neck and a side slit help a long dress look less heavy. A midi labelled for an average height may turn into an almost-maxi, so check the number.",
                    "If you are tall, a midi may sit closer to knee length. Look for listings that give the full length and, where available, a tall fit. A hem can be shortened by a tailor, but adding length is rarely possible.",
                ]},
            ],
            "faq": [
                ("What does maxi length mean?", "A maxi dress is a long dress that reaches the ankle or the floor. In Hindi you can say it is a टखने या फ़र्श तक की लंबी ड्रेस. Midi falls between the knee and the ankle, and mini sits above the knee."),
                ("Which dress length is the most versatile?", "A midi is a safe choice. It can look relaxed with sneakers and dressy with heels."),
                ("Can petite women wear maxi dresses?", "Yes. Choose a fitted or defined waist, a smaller print and a length that does not drag, or have it shortened."),
                ("How do I know the length before ordering?", "Read the length in the size chart and compare it with your own shoulder-to-hem measurement."),
            ],
        },
        "hi": {
            "title": "मिनी, मिडी या मैक्सी: ड्रेस की सही लंबाई कैसे चुनें",
            "label": "स्टाइल नोट्स",
            "desc": "मिनी, मिडी और मैक्सी ड्रेस की लंबाई समझें: ड्रेस आप पर कहाँ तक आएगी, किस मौके के लिए कौन-सी ठीक है और ऑर्डर से पहले क्या जाँचें।",
            "card": "ऑर्डर से पहले जानें कि ड्रेस का घेरा कहाँ तक आएगा।",
            "intro": [
                "एक ही ड्रेस किसी पर घुटने तक आती है तो किसी पर पिंडली तक। इसलिए ऑनलाइन खरीदते समय सिर्फ़ मॉडल की फोटो काफ़ी नहीं है, ख़ासकर जब न्यू ईयर पास हो और एक्सचेंज का समय कम हो।",
                "टाइटल में लिखे मिडी शब्द से ज़्यादा भरोसेमंद जानकारी आपको एक इंची टेप और दो मिनट दे देंगे।",
            ],
            "sections": [
                {"h": "कैसे पता करें कि ड्रेस कहाँ तक आएगी", "bullets": [
                    "सीधी खड़ी हों और गर्दन के पास कंधे से, सीने के ऊपर से होते हुए, वहाँ तक नापें जहाँ तक ड्रेस चाहिए।",
                    "इस नाप को साइज़ चार्ट में लिखी ड्रेस की लंबाई से मिलाएँ।",
                    "लिस्टिंग में मॉडल की हाइट लिखी हो तो देखें। आप उससे छोटी हैं तो ड्रेस आप पर और नीचे तक आएगी।",
                    "फुटवियर का भी ध्यान रखें: हील से लंबी ड्रेस का गिरना बदल जाता है।",
                ]},
                {"h": "किस दिन कौन-सी लंबाई", "bullets": [
                    "मिनी या घुटने से ऊपर: पार्टी और छुट्टियों के लिए अच्छी। सर्दी में गर्म स्टॉकिंग और बूट के साथ पहनें।",
                    "घुटने तक: ऑफिस के कार्यक्रम और लंच के लिए सधा हुआ, आसान विकल्प।",
                    "मिडी: घुटने और टखने के बीच तक। हर तरह से पहनी जा सकती है। पिंडली के सबसे चौड़े हिस्से के बजाय पतले हिस्से पर ख़त्म होने वाली ड्रेस अक्सर ज़्यादा सलीकेदार लगती है।",
                    "मैक्सी: शाम के लिए आरामदायक और सजी हुई। फ़र्श से इतनी ऊपर हो कि सीढ़ी चढ़ते समय पैर के नीचे न आए।",
                ]},
                {"h": "हाइट कम या ज़्यादा हो तो", "paras": [
                    "कम हाइट पर साफ़ दिखती कमर, वी-नेक और साइड स्लिट लंबी ड्रेस को भारी लगने से बचाते हैं। औसत हाइट के हिसाब से बनी मिडी आप पर लगभग मैक्सी बन सकती है, इसलिए नाप ज़रूर देखें।",
                    "हाइट ज़्यादा है तो मिडी घुटने के पास तक ही आ सकती है। पूरी लंबाई बताने वाली लिस्टिंग देखें और हो सके तो टॉल फिट लें। दर्ज़ी से लंबाई कम कराई जा सकती है, पर बढ़ाना शायद ही हो पाता है।",
                ]},
            ],
            "faq": [
                ("मैक्सी लंबाई का मतलब क्या है?", "मैक्सी ड्रेस वो लंबी ड्रेस होती है जो टखने या फ़र्श तक आती है। मिडी घुटने और टखने के बीच आती है, और मिनी घुटने से ऊपर रहती है।"),
                ("कौन-सी ड्रेस लंबाई सबसे ज़्यादा काम आती है?", "मिडी एक सुरक्षित चुनाव है। स्नीकर्स के साथ कैज़ुअल और हील के साथ सजी हुई लग सकती है।"),
                ("क्या कम हाइट वाली महिलाएँ मैक्सी ड्रेस पहन सकती हैं?", "हाँ। फिट या साफ़ कमर वाली, छोटे प्रिंट की और ऐसी लंबाई चुनें जो ज़मीन पर न घिसटे, या छोटी करा लें।"),
                ("ऑर्डर से पहले लंबाई कैसे पता करें?", "साइज़ चार्ट में ड्रेस की लंबाई पढ़ें और उसे अपने कंधे से घेरे तक के नाप से मिलाएँ।"),
            ],
        },
    },
    {
        "slug": "saree-blouse-fit-neck-sleeve-guide",
        "date": "2026-12-14", "cat": "saree", "photo": "hero1",
        "links": [("Readymade saree blouses", "रेडीमेड साड़ी ब्लाउज़", "readymade saree blouse for women"),
                  ("Elbow-sleeve blouses", "कोहनी तक आस्तीन वाले ब्लाउज़", "elbow sleeve saree blouse for women"),
                  ("Padded saree blouses", "पैडेड साड़ी ब्लाउज़", "padded saree blouse for women")],
        "related": ["saree-for-beginners", "warm-saree-winter-wedding"],
        "en": {
            "title": "Saree blouse fit: measurements, necklines and sleeves",
            "label": "Buying guide",
            "desc": "How to get a saree blouse that fits: the measurements to take, neckline and sleeve choices, and what to check in a readymade blouse before the wedding day.",
            "card": "Measure first, then pick the neckline and sleeve.",
            "intro": [
                "A saree can be draped beautifully and still feel wrong if the blouse pinches at the arms or gapes at the neck. The blouse is the one stitched part of the look, so fit matters more here than anywhere else.",
                "Whether you buy readymade or give a blouse piece to a tailor, a few measurements and two or three decisions made early will save a last-minute rush in wedding season.",
            ],
            "sections": [
                {"h": "Take these measurements", "bullets": [
                    "Bust: Around the fullest part, wearing the bra you plan to wear with the blouse. Keep the tape level and not tight.",
                    "Underbust: Around the ribs just below the bust, which is usually where the blouse band sits.",
                    "Shoulder: Across the back, from one shoulder edge to the other.",
                    "Upper arm: Around the fullest part with the arm relaxed. This is where tight sleeves cause the most trouble.",
                    "Blouse length: From the top of the shoulder down to where you want the hem to end.",
                ]},
                {"h": "Neckline and sleeve choices", "bullets": [
                    "Round or U neck: Easy to wear, works with most sarees and suits a simple necklace.",
                    "Sweetheart or V neck: Draws the eye down and leaves room for a short necklace.",
                    "High or collar neck: Elegant and warmer. Heavy earrings are usually enough with it.",
                    "Deep back: Check that the straps of your bra will not show, and that the shoulders will not slip. Tie-up strings help hold it.",
                    "Elbow or full sleeves: A good choice for winter evenings. Make sure you can bend your arm and lift it comfortably.",
                ]},
                {"h": "Buying readymade or stitching", "paras": [
                    "In a readymade blouse, read the size chart and do not rely on your usual letter size. Look for margin, the extra fabric inside the side seams, because it lets a tailor loosen or tighten the fit. Stretch fabrics are more forgiving than stiff brocade.",
                    "If you are stitching the blouse piece that came with the saree, give it to the tailor well before the function. Carry a blouse that already fits you as a sample, and ask for margin on both sides. Try the finished blouse with the saree, sit down and raise your arms before the day.",
                ]},
            ],
            "faq": [
                ("How much before a wedding should I give a blouse for stitching?", "Give it as early as you can, ideally a few weeks ahead. Tailors are busy in wedding season, and you need time for one round of alteration."),
                ("Can a readymade blouse be altered?", "Often yes, if it has enough inner margin. Loosening is limited by that extra fabric, so it is safer to choose a slightly roomy size than a tight one."),
                ("Should I choose a padded blouse?", "It is a matter of comfort. Padding can give a smooth shape and may let you skip a bra with some designs, but check the cup fit, because a poor one shows."),
            ],
        },
        "hi": {
            "title": "साड़ी ब्लाउज़ की फिटिंग: सही नाप, गला और आस्तीन",
            "label": "ख़रीद गाइड",
            "desc": "साड़ी का ब्लाउज़ फिट कैसे हो: कौन-से नाप लें, गला और आस्तीन कैसे चुनें और रेडीमेड ब्लाउज़ ख़रीदने से पहले क्या-क्या ज़रूर जाँचें।",
            "card": "पहले नाप लें, फिर गला और आस्तीन चुनें।",
            "intro": [
                "साड़ी कितनी भी सुंदर बँधी हो, ब्लाउज़ बाँह पर कसे या गले से लटके तो पूरा लुक अटपटा लगता है। साड़ी के साथ यही एक सिला हुआ हिस्सा है, इसलिए इसकी फिटिंग सबसे ज़्यादा मायने रखती है।",
                "रेडीमेड लें या दर्ज़ी से सिलवाएँ, कुछ नाप और दो-तीन फ़ैसले पहले कर लेने से शादी के मौसम की आख़िरी भागदौड़ बच जाती है।",
            ],
            "sections": [
                {"h": "ये नाप ज़रूर लें", "bullets": [
                    "बस्ट: सबसे भरे हिस्से पर, वही ब्रा पहनकर जो ब्लाउज़ के साथ पहननी है। टेप सीधी रखें, कसें नहीं।",
                    "अंडरबस्ट: सीने के ठीक नीचे, जहाँ अक्सर ब्लाउज़ की पट्टी बैठती है।",
                    "कंधा: पीठ की तरफ़ से एक कंधे के किनारे से दूसरे तक।",
                    "बाँह: ढीला हाथ रखकर सबसे भरे हिस्से पर। कसी आस्तीन की दिक्कत सबसे ज़्यादा यहीं होती है।",
                    "ब्लाउज़ की लंबाई: कंधे के ऊपर से वहाँ तक जहाँ ब्लाउज़ ख़त्म होना चाहिए।",
                ]},
                {"h": "गला और आस्तीन कैसे चुनें", "bullets": [
                    "गोल या यू गला: पहनने में आसान, ज़्यादातर साड़ियों के साथ जँचता है और सादा हार अच्छा लगता है।",
                    "स्वीटहार्ट या वी गला: लंबाई का आभास देता है और छोटे हार के लिए जगह छोड़ता है।",
                    "ऊँचा या कॉलर गला: सलीकेदार और थोड़ा गर्म। इसके साथ अक्सर भारी झुमके ही काफ़ी हैं।",
                    "गहरी पीठ: देख लें कि ब्रा की पट्टी न दिखे और कंधे न सरकें। डोरी से पकड़ बनी रहती है।",
                    "कोहनी तक या पूरी आस्तीन: सर्दियों की शाम के लिए अच्छी। हाथ मोड़ने और उठाने में आराम होना चाहिए।",
                ]},
                {"h": "रेडीमेड लें या सिलवाएँ", "paras": [
                    "रेडीमेड ब्लाउज़ में अपने आम साइज़ पर भरोसा करने के बजाय साइज़ चार्ट पढ़ें। अंदर की सिलाई में अतिरिक्त कपड़ा (मार्जिन) हो तो दर्ज़ी ढीला या टाइट कर सकता है। सख़्त ब्रोकेड के मुक़ाबले स्ट्रेच वाला कपड़ा फिटिंग में ज़्यादा आसान रहता है।",
                    "साड़ी के साथ आया ब्लाउज़ पीस सिलवाना है तो कार्यक्रम से काफ़ी पहले दे दें। नमूने के लिए अपना कोई फिट ब्लाउज़ साथ ले जाएँ और दोनों तरफ़ मार्जिन रखने को कहें। सिलने के बाद साड़ी के साथ पहनकर बैठें और हाथ उठाकर देखें।",
                ]},
            ],
            "faq": [
                ("शादी से कितने पहले ब्लाउज़ सिलने दें?", "जितना जल्दी हो सके, बेहतर है कुछ हफ़्ते पहले। शादी के मौसम में दर्ज़ी व्यस्त रहते हैं और एक बार ठीक कराने का समय भी चाहिए।"),
                ("क्या रेडीमेड ब्लाउज़ ठीक कराया जा सकता है?", "अक्सर हाँ, अगर अंदर मार्जिन हो। ढीला उतना ही हो सकता है जितना अतिरिक्त कपड़ा है, इसलिए कसे साइज़ के बजाय थोड़ा खुला साइज़ लेना सुरक्षित है।"),
                ("क्या पैडेड ब्लाउज़ लेना चाहिए?", "यह आराम पर निर्भर है। पैड से आकार साफ़ दिखता है और कुछ डिज़ाइन में ब्रा की ज़रूरत नहीं पड़ती, पर कप की फिटिंग जाँच लें, ग़लत हो तो साफ़ दिखती है।"),
            ],
        },
    },
    {
        "slug": "jewellery-according-to-neckline",
        "date": "2026-12-14", "cat": "jhumka", "photo": "cat-jhumka",
        "links": [("Choker necklace sets", "चोकर सेट", "choker necklace set for women"),
                  ("Long necklace sets", "लंबा हार सेट", "long necklace set for women"),
                  ("Statement earrings", "स्टेटमेंट ईयररिंग्स", "statement earrings for women ethnic")],
        "related": ["wear-heavy-earrings-comfortably", "artificial-jewellery-care-storage"],
        "en": {
            "title": "Which jewellery to wear with which neckline",
            "label": "Style notes",
            "desc": "Choose necklaces and earrings by neckline: round, V, boat, high collar, sweetheart and square necks, plus easy rules so your jewellery does not look crowded.",
            "card": "Choker, long haar or only jhumkas? Let the neckline decide.",
            "intro": [
                "Jewellery often looks wrong not because of the piece itself but because it fights the neckline: a necklace that sits on the edge of the fabric, or a heavy set on top of heavy embroidery.",
                "Look at the neckline first. It tells you whether you need a necklace at all, how long it should be and how big the earrings can go.",
            ],
            "sections": [
                {"h": "Match the neckline", "bullets": [
                    "Round neck: A short necklace that sits clearly above the neckline, or a long one that falls well below it.",
                    "V neck: A pendant or a layered chain that follows the V shape.",
                    "Deep or sweetheart neck: There is room for a choker or a fuller short set.",
                    "Boat neck: Skip the short necklace. Try statement earrings, or a long chain over a plain fabric.",
                    "High or collar neck: Earrings do the work. A long haar can be added if the front is plain.",
                    "Square neck: A short necklace with a curved or squared shape sits neatly inside it.",
                ]},
                {"h": "Pick one hero piece", "paras": [
                    "Decide what should be noticed first. With a heavy choker, keep the earrings lighter. With large jhumkas or chandbalis, keep the neck simple or bare. A maang tikka, a full set and stacked bangles together can quickly look crowded.",
                    "Heavy work around the neckline already acts like jewellery. On such outfits, earrings and bangles are usually enough.",
                ]},
                {"h": "Metal, colour and comfort", "bullets": [
                    "Gold-tone pieces sit well with warm colours such as red, mustard, maroon and green.",
                    "Silver-tone and oxidised pieces pair nicely with black, white, indigo and cotton outfits.",
                    "Try the full look together at home, with your hair done the way you will wear it.",
                    "Check that hooks and dori do not scratch, and that a new metal does not irritate your skin.",
                ]},
            ],
            "faq": [
                ("Should I wear a necklace with a high neck blouse?", "Usually it is not needed. Good earrings are enough. If the front is plain, one long necklace can work."),
                ("Can I mix gold and silver tones?", "You can, if it looks planned, for example when both tones appear in the outfit. When unsure, keep to one tone."),
                ("Do earrings and necklace have to be a matching set?", "No. They look good together when the tone and style are similar and only one of them is the main piece."),
            ],
        },
        "hi": {
            "title": "किस गले के साथ कौन-सी ज्वेलरी पहनें",
            "label": "स्टाइल नोट्स",
            "desc": "गले के डिज़ाइन से हार और झुमके चुनें: गोल, वी, बोट, कॉलर, स्वीटहार्ट और चौकोर गला, साथ में आसान नियम ताकि गहने भरे-भरे न लगें।",
            "card": "चोकर, लंबा हार या सिर्फ़ झुमके? गला देखकर तय करें।",
            "intro": [
                "कई बार गहना सुंदर होता है, फिर भी जँचता नहीं, क्योंकि वह गले के डिज़ाइन से टकराता है: हार ठीक कपड़े के किनारे पर अटक जाता है या भारी कढ़ाई के ऊपर भारी सेट आ जाता है।",
                "सबसे पहले गला देखें। उसी से पता चलता है कि हार चाहिए भी या नहीं, कितना लंबा हो और झुमके कितने बड़े रखें।",
            ],
            "sections": [
                {"h": "गले के हिसाब से गहने", "bullets": [
                    "गोल गला: ऐसा छोटा हार जो गले की लाइन से साफ़ ऊपर रहे, या ऐसा लंबा हार जो काफ़ी नीचे तक आए।",
                    "वी गला: पेंडेंट या परतदार चेन जो वी के आकार के साथ चले।",
                    "गहरा या स्वीटहार्ट गला: चोकर या थोड़ा भरा हुआ छोटा सेट पहनने की अच्छी जगह है।",
                    "बोट नेक: छोटा हार छोड़ दें। बड़े झुमके या सादे कपड़े पर लंबी चेन आज़माएँ।",
                    "ऊँचा या कॉलर गला: झुमके ही काफ़ी हैं। आगे का हिस्सा सादा हो तो लंबा हार जोड़ सकती हैं।",
                    "चौकोर गला: गोलाई या चौकोर आकार वाला छोटा हार इसमें साफ़ बैठता है।",
                ]},
                {"h": "एक ही चीज़ को ख़ास रखें", "paras": [
                    "पहले तय करें कि नज़र सबसे पहले किस पर जाए। भारी चोकर हो तो झुमके हल्के रखें। बड़े झुमके या चाँदबाली हों तो गला सादा या खाली रखें। माँग टीका, पूरा सेट और ढेर सारी चूड़ियाँ एक साथ जल्दी भीड़-सी लगने लगती हैं।",
                    "गले पर भारी काम हो तो वही गहने जैसा दिखता है। ऐसे कपड़ों के साथ अक्सर झुमके और चूड़ियाँ काफ़ी होती हैं।",
                ]},
                {"h": "रंग और आराम", "bullets": [
                    "सुनहरे गहने लाल, मस्टर्ड, मैरून और हरे जैसे गर्म रंगों पर अच्छे लगते हैं।",
                    "सिल्वर और ऑक्सीडाइज़्ड गहने काले, सफ़ेद, इंडिगो और सूती कपड़ों के साथ खिलते हैं।",
                    "घर पर पूरा लुक एक बार पहनकर देखें, बाल भी वैसे ही बनाकर जैसे उस दिन रखेंगी।",
                    "देख लें कि हुक या डोरी चुभे नहीं और नई धातु से त्वचा में जलन न हो।",
                ]},
            ],
            "faq": [
                ("क्या ऊँचे गले के ब्लाउज़ के साथ हार पहनना चाहिए?", "अक्सर ज़रूरत नहीं पड़ती, अच्छे झुमके काफ़ी हैं। आगे का हिस्सा सादा हो तो एक लंबा हार जँच सकता है।"),
                ("क्या सुनहरे और सिल्वर गहने साथ पहन सकती हैं?", "पहन सकती हैं, अगर सोच-समझकर लगे, जैसे कपड़े में दोनों रंग हों। शक हो तो एक ही रंग रखें।"),
                ("क्या झुमके और हार का एक ही सेट होना ज़रूरी है?", "नहीं। रंग और स्टाइल मिलते-जुलते हों और दोनों में से एक ही मुख्य हो तो साथ अच्छे लगते हैं।"),
            ],
        },
    },
    {
        "slug": "haldi-function-outfit-guide",
        "date": "2026-12-15", "cat": "kurti", "photo": "g-haldi",
        "links": [("Yellow kurta sets", "पीले कुर्ता सेट", "yellow kurta set with dupatta for women haldi"),
                  ("Yellow sharara sets", "पीले शरारा सेट", "yellow sharara set for women haldi"),
                  ("Floral jewellery sets", "फ्लोरल ज्वेलरी सेट", "floral jewellery set for haldi")],
        "related": ["mehndi-function-outfit-guide", "velvet-kurta-set-buying-care", "basant-panchami-yellow-outfit-ideas"],
        "en": {
            "title": "What to wear to a haldi function",
            "label": "Occasion guide",
            "desc": "Choose a haldi outfit that handles stains, sitting and winter mornings: colours, fabrics, easy silhouettes, jewellery and footwear.",
            "card": "Yellow or not? Fabrics, shapes and what to do about stains.",
            "intro": [
                "A haldi function is bright, informal and messy. Turmeric paste travels from hands to sleeves to dupattas, so the outfit has to look cheerful in photos and still be something you do not mind staining.",
                "In the wedding season it often happens on a cool morning, sometimes in the open. Plan for comfort first, then colour.",
            ],
            "sections": [
                {"h": "Colour: yellow and its neighbours", "bullets": [
                    "Yellow and mustard are the usual choice, and light stains hardly show on them.",
                    "Orange, coral, peach, parrot green and rani pink also look lively if you do not want to match everyone else.",
                    "Keep white and very pale pastels for another day, unless the family has asked for them.",
                    "If there is a dress code, ask which shade of yellow. Lemon and mustard look quite different side by side.",
                ]},
                {"h": "Shapes and fabrics that cope", "bullets": [
                    "A kurta set with straight pants or a sharara is easy to sit, bend and walk in.",
                    "Cotton and cotton blends are comfortable and usually the easiest to wash.",
                    "Georgette and rayon move nicely, but check the care label before you assume they can take scrubbing.",
                    "Avoid long trailing hems and dupattas. Pin the dupatta on one shoulder so both hands stay free.",
                    "On a chilly morning, add a fitted warm inner or a light jacket you can remove once the sun is up.",
                ]},
                {"h": "Stains, jewellery and footwear", "paras": [
                    "Turmeric stains are stubborn and may not wash out fully, so do not wear anything precious or borrowed. Change soon after the function, rinse with cold water, wash as the care label allows and dry in shade or sun as the fabric permits. Do not iron over a stain.",
                    "Floral or light artificial jewellery suits the mood. Leave delicate pieces and favourite silver at home, because paste gets into fine work. Flat juttis or sandals that wipe clean are safer than new heels on a wet floor.",
                ]},
            ],
            "faq": [
                ("Do I have to wear yellow to a haldi?", "Not unless the family has set a dress code. Other warm, bright colours usually fit in well."),
                ("Is a saree a good idea for haldi?", "It can be, if you are comfortable in one. Choose a light, washable saree and pin it well. A kurta set is easier if you will be helping."),
                ("Will turmeric stains come out?", "Sometimes only partly, depending on the fabric. Treat it as an outfit that may keep a mark."),
            ],
        },
        "hi": {
            "title": "हल्दी में क्या पहनें: हल्दी फंक्शन के लिए रंग और आउटफिट गाइड",
            "label": "ओकेज़न गाइड",
            "desc": "हल्दी के लिए ऐसा आउटफिट चुनें जो दाग, उठने-बैठने और सर्दी की सुबह को झेल सके: रंग, फैब्रिक, आसान कट, गहने और फ़ुटवियर।",
            "card": "पीला ही ज़रूरी है? फैब्रिक, कट और दाग की तैयारी।",
            "intro": [
                "हल्दी की रस्म रंगीन, घरेलू और थोड़ी गीली-गंदी होती है। उबटन हाथों से आस्तीन और दुपट्टे तक पहुँच ही जाता है, इसलिए कपड़े ऐसे हों जो फ़ोटो में खिलें और जिन पर दाग लगे तो दिल न दुखे।",
                "शादी के मौसम में यह रस्म अक्सर ठंडी सुबह होती है, कई बार खुले में। इसलिए पहले आराम देखें, फिर रंग।",
            ],
            "sections": [
                {"h": "रंग: पीला और उसके साथी", "bullets": [
                    "पीला और मस्टर्ड सबसे आम पसंद हैं, और इन पर हल्के दाग कम दिखते हैं।",
                    "सबसे अलग दिखना हो तो नारंगी, कोरल, पीच, तोतई हरा या रानी पिंक भी खिलते हैं।",
                    "सफ़ेद और बहुत हल्के पेस्टल किसी और दिन के लिए रखें, जब तक घरवालों ने यही रंग न कहा हो।",
                    "ड्रेस कोड हो तो पीले का शेड पूछ लें। नींबू पीला और मस्टर्ड साथ में काफ़ी अलग दिखते हैं।",
                ]},
                {"h": "कट और फैब्रिक जो साथ निभाएँ", "bullets": [
                    "सीधी पैंट या शरारा वाला कुर्ता सेट पहनकर बैठना, झुकना और चलना आसान रहता है।",
                    "कॉटन और कॉटन ब्लेंड आरामदायक हैं और आम तौर पर धोने में भी आसान।",
                    "जॉर्जेट और रेयॉन अच्छे लहराते हैं, पर रगड़कर धोने से पहले केयर लेबल ज़रूर देखें।",
                    "ज़मीन छूता घेरा और लंबा दुपट्टा न रखें। दुपट्टा एक कंधे पर पिन करें ताकि दोनों हाथ खाली रहें।",
                    "ठंडी सुबह के लिए फ़िटिंग वाला गर्म इनर या हल्की जैकेट रखें, जिसे धूप निकलने पर उतार सकें।",
                ]},
                {"h": "दाग, गहने और फ़ुटवियर", "paras": [
                    "हल्दी का दाग ज़िद्दी होता है और कई बार पूरा नहीं निकलता, इसलिए कोई क़ीमती या माँगा हुआ कपड़ा न पहनें। रस्म के बाद जल्दी बदलें, ठंडे पानी से खंगालें, केयर लेबल के हिसाब से धोएँ और दाग पर प्रेस न करें।",
                    "फूलों वाले या हल्के आर्टिफ़िशियल गहने इस माहौल में अच्छे लगते हैं। बारीक काम वाले गहने घर पर छोड़ें, क्योंकि उबटन उनमें भर जाता है। गीले फ़र्श पर नई हील्स के बजाय पोंछकर साफ़ होने वाली जूती या सैंडल बेहतर हैं।",
                ]},
            ],
            "faq": [
                ("क्या हल्दी में पीला पहनना ज़रूरी है?", "नहीं, जब तक परिवार ने ड्रेस कोड न रखा हो। दूसरे चटक, गर्म रंग भी अच्छे लगते हैं।"),
                ("क्या हल्दी में साड़ी पहन सकती हैं?", "पहन सकती हैं, अगर आप उसमें सहज हैं। हल्की, धुलने वाली साड़ी चुनें और अच्छे से पिन करें। काम में हाथ बँटाना हो तो कुर्ता सेट आसान रहता है।"),
                ("क्या हल्दी का दाग निकल जाता है?", "फैब्रिक के हिसाब से कई बार थोड़ा ही निकलता है। मानकर चलें कि निशान रह सकता है।"),
            ],
        },
    },
    {
        "slug": "winter-night-suit-fabric-guide",
        "date": "2026-12-15", "cat": "coord", "photo": "g-nightwear",
        "links": [("Flannel night suits", "फ़्लैनल नाइट सूट", "flannel night suit for women winter"),
                  ("Full sleeve cotton night suits", "फ़ुल स्लीव कॉटन नाइट सूट", "full sleeve cotton night suit for women"),
                  ("Fleece night suits", "फ़्लीस नाइट सूट", "fleece night suit for women")],
        "related": ["winter-co-ord-set-guide", "wash-store-woollens-at-home"],
        "en": {
            "title": "Winter night suits: cotton, flannel or fleece?",
            "label": "Buying guide",
            "desc": "How to choose a warm, comfortable winter night suit: cotton hosiery, flannel, fleece and velvet compared, with fit and washing checks.",
            "card": "Warm enough to sleep in, not so warm that you wake up sweating.",
            "intro": [
                "A winter night suit has a harder job than it looks. It should feel warm when you get into a cold bed, stay comfortable under a quilt and survive frequent washing.",
                "The right choice depends on how cold your room gets and whether you usually feel cold or hot at night.",
            ],
            "sections": [
                {"h": "Fabrics compared", "bullets": [
                    "Cotton hosiery: Soft, stretchy and breathable. Good for mild winters and for anyone who sleeps warm.",
                    "Cotton flannel: Brushed on the surface, so it feels cosy while still letting the skin breathe. A sensible middle choice.",
                    "Fleece: Very warm and quick to dry, usually polyester. It can feel stuffy under a heavy quilt.",
                    "Velvet or velour: Looks dressy and feels warm, but the pile can flatten with rough washing.",
                    "Wool blends: Warm, but some feel itchy against the skin. A thin cotton layer underneath helps.",
                ]},
                {"h": "Fit for sleeping", "bullets": [
                    "Pick a relaxed fit. You should be able to turn over and raise your arms without the top pulling.",
                    "Check the rise and thigh measurement of the pyjama, not only the waist.",
                    "An elastic waist with a drawstring is easier to adjust than elastic alone.",
                    "Ribbed cuffs at the wrist and ankle stop sleeves and legs riding up.",
                    "A button-front top is handy if you like to open it when you feel warm.",
                ]},
                {"h": "Before you order and after", "paras": [
                    "Listings often call many fabrics warm or winter wear. Read the fabric composition and the size chart, and look at buyer photos for thickness if they are available.",
                    "Wash new night suits before wearing. Follow the care label, turn them inside out and dry them fully before folding. Fleece and flannel generally prefer a gentle wash and low or no ironing.",
                ]},
            ],
            "faq": [
                ("Which fabric is best for a very cold room?", "Fleece or a thick flannel. If you get hot under a quilt, flannel is usually the more comfortable of the two."),
                ("Is it fine to sleep in woollens?", "Many people prefer not to, as thick wool can feel itchy or too hot. A warm bed layer with a lighter night suit is often easier."),
                ("How many night suits are enough?", "Two or three lets you rotate while one is in the wash. Keep one extra if clothes dry slowly where you live."),
            ],
        },
        "hi": {
            "title": "सर्दियों का नाइट सूट: कॉटन, फ़्लैनल या फ़्लीस?",
            "label": "ख़रीद गाइड",
            "desc": "सर्दी के लिए गर्म और आरामदायक नाइट सूट कैसे चुनें: कॉटन होज़री, फ़्लैनल, फ़्लीस और वेलवेट का फ़र्क़, साथ में फ़िट और धुलाई।",
            "card": "इतना गर्म कि ठंड न लगे, इतना भी नहीं कि पसीना आ जाए।",
            "intro": [
                "सर्दियों के नाइट सूट का काम जितना आसान दिखता है, उतना है नहीं। ठंडे बिस्तर में घुसते समय गर्माहट दे, रज़ाई के अंदर आराम रहे और बार-बार की धुलाई भी सह ले।",
                "सही चुनाव इस पर टिका है कि आपका कमरा कितना ठंडा होता है और रात में आपको ज़्यादा ठंड लगती है या गर्मी।",
            ],
            "sections": [
                {"h": "कौन-सा फैब्रिक कैसा", "bullets": [
                    "कॉटन होज़री: मुलायम, खिंचने वाला और हवादार। हल्की सर्दी और जिन्हें सोते समय गर्मी लगती है, उनके लिए ठीक।",
                    "कॉटन फ़्लैनल: ऊपर से रोएँदार होता है, इसलिए गर्म लगता है और त्वचा को साँस भी लेने देता है। बीच का समझदार विकल्प।",
                    "फ़्लीस: काफ़ी गर्म और जल्दी सूखने वाला, आम तौर पर पॉलिएस्टर। भारी रज़ाई के नीचे घुटन-सी लग सकती है।",
                    "वेलवेट या वेलोर: दिखने में सजीला और गर्म, पर रगड़कर धोने से रोएँ दब सकते हैं।",
                    "वूल ब्लेंड: गर्म, पर कुछ त्वचा पर चुभते हैं। नीचे पतली कॉटन लेयर से मदद मिलती है।",
                ]},
                {"h": "सोने के लिए सही फ़िट", "bullets": [
                    "ढीला-आरामदायक फ़िट लें। करवट बदलने और हाथ ऊपर करने पर टॉप खिंचे नहीं।",
                    "पजामे में सिर्फ़ कमर नहीं, आसन की लंबाई और जाँघ का नाप भी देखें।",
                    "सिर्फ़ इलास्टिक से बेहतर है इलास्टिक के साथ डोरी वाली कमर।",
                    "कलाई और टखने पर रिब वाले कफ़ आस्तीन और पायँचे ऊपर चढ़ने से रोकते हैं।",
                    "आगे बटन वाला टॉप काम का है, गर्मी लगे तो थोड़ा खोल सकती हैं।",
                ]},
                {"h": "ऑर्डर से पहले और बाद में", "paras": [
                    "लिस्टिंग में कई तरह के कपड़ों को विंटर वियर लिखा होता है। फैब्रिक की जानकारी और साइज़ चार्ट पढ़ें, और मोटाई समझने के लिए ख़रीदारों की फ़ोटो हों तो देखें।",
                    "नया नाइट सूट धोकर पहनें। केयर लेबल मानें, उलटा करके धोएँ और पूरी तरह सूखने पर ही तह करें। फ़्लीस और फ़्लैनल को आम तौर पर हल्की धुलाई पसंद है और प्रेस बहुत हल्की या बिल्कुल नहीं।",
                ]},
            ],
            "faq": [
                ("बहुत ठंडे कमरे के लिए कौन-सा फैब्रिक अच्छा है?", "फ़्लीस या मोटा फ़्लैनल। रज़ाई में गर्मी लगती हो तो फ़्लैनल आम तौर पर ज़्यादा आरामदायक रहता है।"),
                ("क्या ऊनी कपड़े पहनकर सोना ठीक है?", "बहुत लोग ऐसा पसंद नहीं करते, क्योंकि मोटा ऊन चुभ सकता है या ज़्यादा गर्म लगता है। हल्के नाइट सूट के साथ बिस्तर में गर्म परत रखना अक्सर आसान होता है।"),
                ("कितने नाइट सूट काफ़ी हैं?", "दो-तीन हों तो एक धुलने पर दूसरा पहन सकती हैं। जहाँ कपड़े धीरे सूखते हों, वहाँ एक अतिरिक्त रखें।"),
            ],
        },
    },
    {
        "slug": "winter-office-outfit-layering-women",
        "date": "2026-12-16", "cat": "jacket", "photo": "g-office",
        "links": [("Cardigans for office", "ऑफ़िस के लिए कार्डिगन", "women cardigan for office wear"),
                  ("Winter blazers", "विंटर ब्लेज़र", "women winter blazer for office"),
                  ("Thermal inners", "थर्मल इनर", "women thermal inner wear top")],
        "related": ["winter-jacket-buying-guide-women", "woollen-kurti-buying-guide", "wash-store-woollens-at-home"],
        "en": {
            "title": "Winter office outfits: warm layers that still look neat",
            "label": "Style notes",
            "desc": "How to dress for office in winter with thin layers, cardigans and blazers, for both Indian and western wear, without looking bulky.",
            "card": "Thin layers, one smart outer piece and a plan for a warm afternoon.",
            "intro": [
                "A winter office day can start in fog, turn warm by lunch and end cold again on the way home. One very heavy sweater cannot handle all three.",
                "Two or three lighter layers are easier. You can remove one at your desk and still look put together.",
            ],
            "sections": [
                {"h": "Build it in three layers", "bullets": [
                    "Base: A thin, close-fitting thermal or full-sleeve cotton inner. Check that it stays hidden at the neckline and cuffs.",
                    "Middle: Your shirt, top or kurta. Pick one that does not pull once there is an inner underneath.",
                    "Outer: A cardigan, blazer or short jacket that you can open or take off indoors.",
                    "Extras: Warm socks and a stole for the commute. Both are easy to adjust through the day.",
                ]},
                {"h": "Easy combinations", "bullets": [
                    "Cardigan with a plain top and straight trousers: Simple and comfortable for long hours at a desk.",
                    "Blazer with a high-neck top and dark jeans or trousers: Good for meetings and presentations.",
                    "Long cardigan over a kurta and pants: Keeps the hips warm and looks neat with ethnic wear.",
                    "Stole over a woollen kurta: Drape it on one shoulder or loosely around the neck so it stays out of your way.",
                ]},
                {"h": "Keeping it neat", "paras": [
                    "Keep one layer printed or bright and the rest plain. Neutral outer pieces such as black, navy, maroon, beige and grey go with most of a wardrobe, so you need fewer of them.",
                    "Before ordering, check the shoulder and sleeve measurements with your inner layers in mind. Also read the fabric composition, because a thick-looking knit is not always a warm one.",
                ]},
            ],
            "faq": [
                ("Cardigan or blazer: which is better for office?", "A cardigan is softer and easier for sitting all day. A blazer looks more formal. If your office is casual, start with a cardigan."),
                ("How do I avoid looking bulky?", "Keep the inner layers thin and close-fitting, and add only one thick piece on the outside."),
                ("What should I wear if the office is warm but the commute is cold?", "Dress lightly for indoors and add a jacket or large stole for the journey, which you can keep at your seat."),
            ],
        },
        "hi": {
            "title": "सर्दियों में ऑफ़िस आउटफ़िट: गर्म भी, सलीकेदार भी",
            "label": "स्टाइल नोट्स",
            "desc": "पतली लेयर, कार्डिगन और ब्लेज़र से सर्दी में ऑफ़िस के लिए कैसे तैयार हों, इंडियन और वेस्टर्न दोनों के साथ, बिना भारी दिखे।",
            "card": "पतली लेयर, एक अच्छा बाहरी पीस और गुनगुनी दोपहर का भी इंतज़ाम।",
            "intro": [
                "सर्दी में ऑफ़िस का दिन कोहरे से शुरू होता है, दोपहर तक हल्का गर्म हो जाता है और लौटते समय फिर ठंड। एक भारी स्वेटर इन तीनों में साथ नहीं दे पाता।",
                "दो-तीन हल्की लेयर ज़्यादा काम की हैं। डेस्क पर एक उतार भी दें तो लुक सँवरा रहता है।",
            ],
            "sections": [
                {"h": "तीन लेयर में तैयार हों", "bullets": [
                    "सबसे अंदर: पतला, बदन से सटा थर्मल या फ़ुल स्लीव कॉटन इनर। देख लें कि गले और कलाई से झाँके नहीं।",
                    "बीच में: शर्ट, टॉप या कुर्ता, जो इनर पहनने के बाद भी खिंचे नहीं।",
                    "बाहर: कार्डिगन, ब्लेज़र या छोटी जैकेट, जिसे अंदर आकर खोल या उतार सकें।",
                    "साथ में: गर्म मोज़े और रास्ते के लिए स्टोल। दोनों दिन भर में आसानी से घटा-बढ़ा सकती हैं।",
                ]},
                {"h": "आसान कॉम्बिनेशन", "bullets": [
                    "प्लेन टॉप और स्ट्रेट ट्राउज़र के साथ कार्डिगन: देर तक बैठकर काम करने में आरामदायक।",
                    "हाई नेक टॉप और गहरे रंग की जीन्स या ट्राउज़र के साथ ब्लेज़र: मीटिंग और प्रेज़ेंटेशन के लिए बढ़िया।",
                    "कुर्ता-पैंट के ऊपर लॉन्ग कार्डिगन: कूल्हों तक गर्माहट और एथनिक के साथ साफ़-सुथरा लुक।",
                    "वूलन कुर्ते पर स्टोल: एक कंधे पर डालें या गले में ढीला लपेटें, ताकि काम में अड़चन न हो।",
                ]},
                {"h": "लुक को सलीकेदार कैसे रखें", "paras": [
                    "एक ही चीज़ प्रिंटेड या चटख रखें, बाक़ी सादा। काला, नेवी, मरून, बेज और ग्रे जैसे बाहरी पीस ज़्यादातर कपड़ों के साथ चल जाते हैं, इसलिए कम में काम हो जाता है।",
                    "ऑर्डर से पहले इनर को ध्यान में रखकर कंधे और आस्तीन का नाप देखें। फैब्रिक की जानकारी भी पढ़ें, क्योंकि मोटा दिखने वाला हर निट गर्म नहीं होता।",
                ]},
            ],
            "faq": [
                ("ऑफ़िस के लिए कार्डिगन बेहतर है या ब्लेज़र?", "कार्डिगन मुलायम होता है और दिन भर बैठने में आसान। ब्लेज़र ज़्यादा फ़ॉर्मल लगता है। ऑफ़िस कैज़ुअल हो तो कार्डिगन से शुरू करें।"),
                ("भारी दिखने से कैसे बचें?", "अंदर की लेयर पतली और फ़िटिंग वाली रखें, और मोटा पीस सिर्फ़ एक, सबसे बाहर पहनें।"),
                ("ऑफ़िस गर्म हो पर रास्ते में ठंड लगे तो?", "अंदर के हिसाब से हल्के कपड़े पहनें और रास्ते के लिए जैकेट या बड़ा स्टोल रखें, जिसे सीट पर रख सकें।"),
            ],
        },
    },
    {
        "slug": "christmas-new-year-red-outfit-ideas",
        "date": "2026-12-16", "cat": "dress", "photo": "u-red-embroidered-suit",
        "links": [("Red dresses", "रेड ड्रेस", "red dress for women party wear"),
                  ("Red kurtis", "लाल कुर्ती", "red kurti for women"),
                  ("Red sarees", "लाल साड़ी", "red saree for women party wear")],
        "related": ["gift-ideas-for-women-under-500-1000-2000", "winter-party-dress-stay-warm", "jewellery-according-to-neckline", "valentines-day-outfit-ideas-indian-fusion"],
        "en": {
            "title": "Christmas and New Year: easy ways to wear red",
            "label": "Occasion guide",
            "desc": "Red outfit ideas for Christmas and New Year get-togethers: dresses, kurtis and sarees, what to pair them with and how to stay warm.",
            "card": "A red dress, kurti or saree, styled simply for year-end plans.",
            "intro": [
                "Year-end plans are often a mix: a lunch with family, an office celebration, a dinner with friends. Red feels festive at all of them, and it does not need much added to it.",
                "You also do not have to wear it head to toe. One red piece with calm colours around it is enough.",
            ],
            "sections": [
                {"h": "Pick the outfit by the plan", "bullets": [
                    "Office celebration: A red kurti with black or cream pants, or a red top under a blazer.",
                    "Family lunch: A red printed kurta set or a soft saree that is comfortable to sit and eat in.",
                    "Dinner or party: A red midi dress in a warmer fabric such as velvet or a thick knit.",
                    "Easygoing evening at home: A red sweater or cardigan with jeans.",
                ]},
                {"h": "What goes with red", "bullets": [
                    "Black: Sharp and easy for evening plans.",
                    "White or cream: Fresh and good for daytime.",
                    "Denim blue: Relaxes the look.",
                    "Gold jewellery: Adds festive warmth. Silver or pearls look quieter.",
                    "Footwear and bag: Keep them in black, nude or gold so the outfit stays the focus.",
                ]},
                {"h": "Warmth and colour checks", "paras": [
                    "For evenings, plan the warm layer with the outfit. A black long coat, a short jacket or a plain shawl works, and thermals in a skin-friendly fit can sit under many outfits.",
                    "Red can look orange or maroon on different screens, so check buyer photos if they are available. Wash a new dark red piece separately the first few times, following the care label, in case the colour bleeds.",
                ]},
            ],
            "faq": [
                ("I feel too bright in all red. What can I do?", "Use red in one piece, such as a stole, a kurti or a bag, and keep the rest neutral. A deeper shade like maroon is also softer."),
                ("Which jewellery suits a red outfit?", "Gold-tone studs or small jhumkas with ethnic wear, and a simple chain or hoops with dresses. One highlight piece is usually enough."),
                ("Can I wear the same outfit for Christmas and New Year?", "Yes. Change the layer, earrings and footwear and it will look noticeably different."),
            ],
        },
        "hi": {
            "title": "क्रिसमस और न्यू ईयर: लाल रंग पहनने के आसान तरीके",
            "label": "अवसर गाइड",
            "desc": "क्रिसमस और न्यू ईयर के लिए लाल आउटफ़िट आइडिया: ड्रेस, कुर्ती और साड़ी, उनके साथ क्या पहनें और ठंड से कैसे बचें।",
            "card": "साल के आख़िरी जश्न के लिए लाल ड्रेस, कुर्ती या साड़ी, सादे अंदाज़ में।",
            "intro": [
                "साल के आख़िर में प्लान कई तरह के होते हैं: घरवालों के साथ लंच, ऑफ़िस का जश्न, दोस्तों के साथ डिनर। लाल रंग हर जगह त्योहार वाला एहसास देता है, और इसके साथ ज़्यादा कुछ जोड़ना भी नहीं पड़ता।",
                "सिर से पैर तक लाल पहनना ज़रूरी नहीं। एक लाल चीज़ और बाक़ी शांत रंग, इतना काफ़ी है।",
            ],
            "sections": [
                {"h": "प्लान के हिसाब से आउटफ़िट", "bullets": [
                    "ऑफ़िस का जश्न: काली या क्रीम पैंट के साथ लाल कुर्ती, या ब्लेज़र के अंदर लाल टॉप।",
                    "फ़ैमिली लंच: लाल प्रिंटेड कुर्ता सेट या हल्की साड़ी, जिसमें आराम से बैठ और खा सकें।",
                    "डिनर या पार्टी: वेलवेट या मोटे निट जैसे गर्म फैब्रिक की लाल मिडी ड्रेस।",
                    "घर की सादी शाम: जीन्स के साथ लाल स्वेटर या कार्डिगन।",
                ]},
                {"h": "लाल के साथ क्या जँचता है", "bullets": [
                    "काला: शाम के लिए स्मार्ट और आसान।",
                    "सफ़ेद या क्रीम: ताज़ा लुक, दिन के लिए अच्छा।",
                    "डेनिम ब्लू: लुक को कैज़ुअल बनाता है।",
                    "गोल्डन ज्वेलरी: त्योहार वाली रौनक। सिल्वर या मोती ज़्यादा सादगी देते हैं।",
                    "फ़ुटवियर और बैग: काले, न्यूड या गोल्डन रखें, ताकि नज़र आउटफ़िट पर रहे।",
                ]},
                {"h": "गर्माहट और रंग की जाँच", "paras": [
                    "शाम के लिए गर्म लेयर भी आउटफ़िट के साथ ही तय करें। काला लॉन्ग कोट, छोटी जैकेट या प्लेन शॉल अच्छे विकल्प हैं, और कई कपड़ों के अंदर पतला थर्मल भी पहना जा सकता है।",
                    "अलग-अलग स्क्रीन पर लाल रंग नारंगी या मरून लग सकता है, इसलिए ख़रीदारों की फ़ोटो हों तो देखें। नया गहरा लाल कपड़ा शुरू में केयर लेबल के हिसाब से अलग धोएँ, रंग निकल सकता है।",
                ]},
            ],
            "faq": [
                ("पूरा लाल बहुत चटख लगता है, क्या करें?", "लाल को एक ही चीज़ में रखें, जैसे स्टोल, कुर्ती या बैग, और बाक़ी न्यूट्रल। मरून जैसा गहरा शेड भी हल्का असर देता है।"),
                ("लाल आउटफ़िट के साथ कौन-सी ज्वेलरी अच्छी लगेगी?", "एथनिक के साथ गोल्डन स्टड या छोटे झुमके, और ड्रेस के साथ पतली चेन या हूप्स। एक ख़ास पीस अक्सर काफ़ी होता है।"),
                ("क्या क्रिसमस और न्यू ईयर पर एक ही आउटफ़िट पहन सकती हूँ?", "हाँ। लेयर, ईयररिंग और फ़ुटवियर बदल दें तो लुक काफ़ी अलग लगेगा।"),
            ],
        },
    },
    {
        "slug": "winter-sangeet-outfit-easy-to-dance",
        "date": "2026-12-17", "cat": "kurti", "photo": "p-redlehenga",
        "links": [("Sharara suit sets", "शरारा सूट सेट", "sharara suit set for women party wear"),
                  ("Anarkali suit sets", "अनारकली सूट सेट", "anarkali suit set with dupatta for women"),
                  ("Lightweight lehengas", "हल्के लहंगे", "lightweight lehenga choli for women")],
        "related": ["mehndi-function-outfit-guide", "warm-saree-winter-wedding"],
        "en": {
            "title": "Winter sangeet outfits you can actually dance in",
            "label": "Occasion guide",
            "desc": "Sharara, anarkali or light lehenga? How to pick a winter sangeet outfit that lets you dance, stays in place and keeps you warm through the evening.",
            "card": "Sharara, anarkali or a light lehenga that moves with you and keeps you warm.",
            "intro": [
                "A sangeet is the one function where your outfit has to work hard. You may be sitting through performances for an hour and then dancing for the next two.",
                "So look at movement, weight and fit first, and sparkle second. A simpler outfit you can move in usually looks better than a heavy one you keep adjusting.",
            ],
            "sections": [
                {"h": "Pick a shape that moves", "bullets": [
                    "Sharara or gharara set: Festive and easy to step in, as long as the hem does not trail on the floor.",
                    "Anarkali: The flare looks lovely while dancing. Choose ankle length so you do not step on it.",
                    "Light lehenga: Pick one with fewer layers of heavy work, and a waist that ties or fastens firmly.",
                    "Indo-western set: A short jacket or cape with flared pants is comfortable if you dislike managing a dupatta.",
                ]},
                {"h": "Warmth without bulk", "paras": [
                    "Velvet, silk blends and lined fabrics feel warmer than thin georgette or net. You will warm up while dancing, so keep one layer you can easily remove, such as a short jacket or a shawl.",
                    "If the function is outdoors, thin thermal leggings under a sharara or lehenga help a lot and stay hidden.",
                ]},
                {"h": "Do a two-minute dance check at home", "bullets": [
                    "Raise both arms: The blouse or kurta should not ride up or pull at the underarms.",
                    "Sit and stand: The waist should stay in place.",
                    "Turn and step back: Note if the hem catches under your footwear.",
                    "Dupatta: Pin it at the shoulder, with a small piece of fabric behind the pin to protect delicate cloth.",
                    "Footwear: Block heels, wedges or cushioned juttis are steadier than thin heels. Wear them at home before the day.",
                ]},
            ],
            "faq": [
                ("Which is better for dancing, sharara or lehenga?", "A sharara is usually easier because your legs move freely. A lehenga also works if it is light, well fitted at the waist and slightly above the floor."),
                ("What jewellery should I wear to dance?", "Earrings that feel secure and not too heavy, and fewer long chains that swing or catch on embroidery."),
                ("What should I keep in my bag?", "Safety pins, a few hair pins, band-aids and a pair of flat footwear if you can leave it in the car or room."),
            ],
        },
        "hi": {
            "title": "सर्दियों का संगीत: ऐसे आउटफ़िट जिनमें खुलकर डांस कर सकें",
            "label": "अवसर गाइड",
            "desc": "शरारा, अनारकली या हल्का लहंगा? सर्दियों के संगीत के लिए ऐसा आउटफ़िट चुनें जिसमें डांस आसान हो, कपड़े जगह पर रहें और ठंड न लगे।",
            "card": "शरारा, अनारकली या हल्का लहंगा: साथ थिरके भी और गर्म भी रखे।",
            "intro": [
                "संगीत वह फ़ंक्शन है जहाँ आउटफ़िट की असली परीक्षा होती है। पहले घंटे भर बैठकर परफ़ॉर्मेंस देखनी होती है, फिर देर तक नाचना।",
                "इसलिए पहले यह देखें कि कपड़ा कितना भारी है और उसमें चलना-घूमना कितना आसान है, चमक-दमक बाद में। बार-बार संभालने वाले भारी कपड़े से सादा पर आरामदायक आउटफ़िट बेहतर लगता है।",
            ],
            "sections": [
                {"h": "ऐसा कट चुनें जो साथ चले", "bullets": [
                    "शरारा या गरारा सेट: त्योहार वाला लुक और कदम रखना आसान, बस निचला किनारा ज़मीन पर न घिसटे।",
                    "अनारकली: घूमते समय घेर बहुत सुंदर लगता है। टख़ने तक की लंबाई लें ताकि पैर में न फँसे।",
                    "हल्का लहंगा: भारी काम की कम परतों वाला लें, और कमर पर डोरी या हुक मज़बूत हो।",
                    "इंडो-वेस्टर्न सेट: दुपट्टा संभालना पसंद न हो तो फ़्लेयर पैंट के साथ छोटी जैकेट या केप आरामदायक है।",
                ]},
                {"h": "बिना भारीपन के गर्माहट", "paras": [
                    "वेलवेट, सिल्क ब्लेंड और अस्तर वाले कपड़े पतले जॉर्जेट या नेट से ज़्यादा गर्म रहते हैं। नाचते हुए गर्मी लगेगी, इसलिए एक ऐसी परत रखें जो आसानी से उतर सके, जैसे छोटी जैकेट या शॉल।",
                    "कार्यक्रम खुले में हो तो शरारा या लहंगे के नीचे पतली थर्मल लेगिंग काफ़ी राहत देती है और दिखती भी नहीं।",
                ]},
                {"h": "घर पर दो मिनट का डांस टेस्ट", "bullets": [
                    "दोनों हाथ ऊपर उठाएँ: ब्लाउज़ या कुर्ता ऊपर न चढ़े और बग़ल में न खिंचे।",
                    "बैठकर उठें: कमर अपनी जगह पर रहनी चाहिए।",
                    "घूमें और एक कदम पीछे लें: देखें कि किनारा जूते के नीचे तो नहीं आता।",
                    "दुपट्टा: कंधे पर पिन करें, नाज़ुक कपड़े को बचाने के लिए पिन के पीछे कपड़े का छोटा टुकड़ा लगाएँ।",
                    "फ़ुटवियर: पतली हील से ब्लॉक हील, वेज या गद्देदार जूती ज़्यादा स्थिर रहती है। फ़ंक्शन से पहले घर पर पहनकर देखें।",
                ]},
            ],
            "faq": [
                ("डांस के लिए शरारा बेहतर है या लहंगा?", "शरारा में पैर आसानी से चलते हैं, इसलिए अक्सर वह आसान रहता है। लहंगा हल्का हो, कमर पर ठीक बैठे और ज़मीन से थोड़ा ऊपर रहे तो वह भी अच्छा है।"),
                ("डांस करते समय कैसी ज्वेलरी पहनें?", "ऐसे ईयररिंग जो टिके रहें और बहुत भारी न हों। लंबी चेन कम पहनें, वे झूलती हैं या कढ़ाई में अटकती हैं।"),
                ("बैग में क्या रखें?", "सेफ़्टी पिन, कुछ हेयर पिन, बैंड-एड और हो सके तो गाड़ी या कमरे में एक जोड़ी फ़्लैट फ़ुटवियर।"),
            ],
        },
    },
    {
        "slug": "how-to-style-shawl-with-suit-saree",
        "date": "2026-12-17", "cat": "jacket", "photo": "u-paisley-shawl",
        "links": [("Woollen shawls", "ऊनी शॉल", "woollen shawl for women"),
                  ("Embroidered shawls", "कढ़ाई वाली शॉल", "embroidered shawl for women"),
                  ("Stoles for winter", "सर्दियों के स्टोल", "winter stole for women")],
        "related": ["warm-saree-winter-wedding", "winter-office-outfit-layering-women"],
        "en": {
            "title": "How to drape a shawl with suits, sarees and jeans",
            "label": "Style notes",
            "desc": "Simple shawl draping styles for suits, sarees and jeans, how to stop it slipping, and what to check for in size and fabric before you buy.",
            "card": "Easy shawl drapes for suits, sarees and jeans that stay in place.",
            "intro": [
                "A shawl is often the last thing picked and the first thing seen. Draped well, it makes a plain suit look put together and keeps you warm too.",
                "You do not need complicated folds. A few simple drapes cover most days and functions.",
            ],
            "sections": [
                {"h": "Drapes to try", "bullets": [
                    "One shoulder: Fold lengthwise and let it fall from one shoulder. Neat with a kurta set, and it shows the front of your outfit.",
                    "Both shoulders: Open it over the shoulders and let the ends hang in front. The warmest and easiest choice.",
                    "Belted: Wear it over both shoulders and hold the front with a slim belt. Your hands stay free.",
                    "Saree style: Pin it on the left shoulder and bring the other end over the right arm, so the pallu can still be seen.",
                    "With jeans: Fold it into a long strip and wrap it once around the neck like a large scarf.",
                ]},
                {"h": "Matching it with your outfit", "bullets": [
                    "Printed suit or saree: Choose a plain shawl in one colour taken from the print.",
                    "Plain outfit: A woven or embroidered border adds the detail.",
                    "Neutrals: Black, beige, maroon and navy go with many outfits, so one of these is a useful first buy.",
                ]},
                {"h": "Before you buy, and after", "paras": [
                    "Check the length and width in the listing. A small stole looks light and neat, but it will not cover your arms and back like a full shawl.",
                    "Read the fabric line carefully. Wool, wool blends and acrylic differ in warmth and feel, so look at buyer photos and comments about itching and shedding. Wash as the care label says and store it folded, fully dry.",
                ]},
            ],
            "faq": [
                ("How do I stop my shawl from slipping?", "Pin it at the shoulder from the inside, with a small piece of fabric behind the pin so delicate threads do not pull. A belted drape also helps."),
                ("Can a shawl be worn with a western dress?", "Yes. A plain shawl over both shoulders works well with a solid midi or maxi dress."),
                ("Which colour shawl goes with everything?", "No single one suits every outfit, but black and beige are easy to pair with most."),
            ],
        },
        "hi": {
            "title": "सूट, साड़ी और जीन्स के साथ शॉल कैसे ओढ़ें",
            "label": "स्टाइल टिप्स",
            "desc": "सूट, साड़ी और जीन्स के साथ शॉल ओढ़ने के आसान तरीके, उसे फिसलने से कैसे रोकें और ख़रीदने से पहले साइज़ व कपड़े में क्या देखें।",
            "card": "सूट, साड़ी और जीन्स के लिए शॉल के आसान तरीके जो टिके रहें।",
            "intro": [
                "शॉल अक्सर सबसे आख़िर में चुनी जाती है, पर सबसे पहले नज़र उसी पर जाती है। ठीक से ओढ़ी जाए तो सादा सूट भी सलीकेदार लगता है और ठंड से बचाव भी होता है।",
                "इसके लिए मुश्किल तहें ज़रूरी नहीं। कुछ आसान तरीके रोज़ के दिन और फ़ंक्शन, दोनों में काम आ जाते हैं।",
            ],
            "sections": [
                {"h": "ओढ़ने के तरीके", "bullets": [
                    "एक कंधे पर: लंबाई में मोड़कर एक कंधे से गिरने दें। कुर्ता सेट के साथ साफ़-सुथरा लगता है और आगे का डिज़ाइन दिखता है।",
                    "दोनों कंधों पर: खोलकर ओढ़ें और सिरे आगे लटकने दें। सबसे गर्म और आसान तरीका।",
                    "बेल्ट के साथ: दोनों कंधों पर डालकर आगे पतली बेल्ट बाँधें। हाथ खाली रहते हैं।",
                    "साड़ी के साथ: बाएँ कंधे पर पिन करें और दूसरा सिरा दाईं बाँह पर लाएँ, ताकि पल्लू भी दिखे।",
                    "जीन्स के साथ: लंबी पट्टी की तरह मोड़कर बड़े स्कार्फ़ जैसा गले में एक बार लपेटें।",
                ]},
                {"h": "आउटफ़िट से मेल", "bullets": [
                    "प्रिंटेड सूट या साड़ी: प्रिंट के ही किसी एक रंग की प्लेन शॉल लें।",
                    "प्लेन आउटफ़िट: बुने या कढ़ाई वाले बॉर्डर की शॉल से लुक में निखार आता है।",
                    "न्यूट्रल रंग: काला, बेज, मरून और नेवी कई कपड़ों पर चलते हैं, इसलिए पहली शॉल इनमें से लेना समझदारी है।",
                ]},
                {"h": "ख़रीदने से पहले और बाद में", "paras": [
                    "लिस्टिंग में लंबाई और चौड़ाई ज़रूर देखें। छोटा स्टोल हल्का और साफ़ लगता है, पर पूरी शॉल की तरह बाँहें और पीठ नहीं ढकता।",
                    "कपड़े की जानकारी ध्यान से पढ़ें। ऊन, ऊन ब्लेंड और ऐक्रेलिक की गर्माहट और एहसास अलग होते हैं, इसलिए ख़रीदारों की फ़ोटो और चुभने या रोएँ झड़ने वाली टिप्पणियाँ देखें। केयर लेबल के हिसाब से धोएँ और पूरी तरह सूखने पर तह करके रखें।",
                ]},
            ],
            "faq": [
                ("शॉल बार-बार फिसलती है, क्या करें?", "कंधे पर अंदर की तरफ़ से पिन लगाएँ और पिन के पीछे कपड़े का छोटा टुकड़ा रखें ताकि धागे न खिंचें। बेल्ट वाला तरीका भी मदद करता है।"),
                ("क्या वेस्टर्न ड्रेस के साथ शॉल पहन सकते हैं?", "हाँ। सादी मिडी या मैक्सी ड्रेस पर दोनों कंधों पर प्लेन शॉल अच्छी लगती है।"),
                ("कौन-से रंग की शॉल सब पर चलती है?", "कोई एक रंग हर आउटफ़िट पर नहीं जँचता, पर काला और बेज ज़्यादातर के साथ आसानी से मिल जाते हैं।"),
            ],
        },
    },
    {
        "slug": "winter-footwear-with-ethnic-wear",
        "date": "2026-12-18", "cat": "jutti", "photo": "u-maroon-boots",
        "links": [("Juttis for women", "महिलाओं की जूतियाँ", "jutti for women"),
                  ("Ankle boots for women", "महिलाओं के एंकल बूट", "ankle boots for women"),
                  ("Woollen socks for women", "महिलाओं के ऊनी मोज़े", "woollen socks for women")],
        "related": ["jutti-size-fit-break-in", "winter-sangeet-outfit-easy-to-dance"],
        "en": {
            "title": "Winter footwear with ethnic wear: juttis, boots and socks",
            "label": "Style notes",
            "desc": "Cold feet at a winter wedding? How to wear socks with juttis, which closed footwear goes with kurtas, sarees and lehengas, and what to check before you buy.",
            "card": "Keep your feet warm at winter functions without ruining the outfit.",
            "intro": [
                "In December, open sandals and thin ballet flats make a long evening feel much colder than it needs to. The footwear is often the last thing chosen, but cold feet can spoil a whole function.",
                "Here are simple ways to keep your feet warm and still match your ethnic outfit.",
            ],
            "sections": [
                {"h": "Ways to keep feet warm", "bullets": [
                    "Juttis with thin socks: Choose a plain sock in a skin tone or a matching colour, and try the pair together before the day. Check that the jutti still fits with the sock on.",
                    "Closed juttis and mojaris: A closed front covers more of the foot than a sandal does, so it is warmer even without socks.",
                    "Ankle boots with a long kurta or palazzo: Plain boots in black, tan or brown go well when the hem covers most of the boot.",
                    "Flat closed shoes under a saree: The saree hem hides most of the shoe, so you can pick comfort over show.",
                ]},
                {"h": "Matching footwear to the outfit", "bullets": [
                    "Kurta with straight pants: Juttis, closed flats or ankle boots all work.",
                    "Lehenga or anarkali: Embroidered juttis or low block heels. Keep the heel steady if you will be dancing.",
                    "Saree: Closed flats or low heels. Wear them while pleating the saree so the length is right.",
                    "Jeans with a short kurti: Boots or clean sneakers look easy and stay warm.",
                ]},
                {"h": "Check before you buy", "paras": [
                    "Buy the size that fits with the socks you plan to wear, not your bare-foot size. A tight pair gets uncomfortable and also makes your feet colder because the blood flow reduces.",
                    "Look at the sole and the inside lining in the listing photos. A thin sole on a cold floor does not help, and a soft lining makes a new pair easier to break in.",
                ]},
            ],
            "faq": [
                ("Can I wear socks with juttis?", "Yes. Thin plain socks work, as long as the jutti still fits comfortably with them on. Try the pair at home first."),
                ("Which footwear is warmest for a winter wedding?", "Closed footwear such as boots, closed flats or closed juttis. They cover more of the foot than open sandals."),
                ("Do boots look odd with ethnic wear?", "Not if they are plain and the outfit is long enough to cover part of them. Ankle boots with a kurta and straight pants or palazzo are a good starting point."),
            ],
        },
        "hi": {
            "title": "सर्दियों में एथनिक आउटफ़िट के साथ फुटवियर: जूती, बूट और मोज़े",
            "label": "स्टाइल नोट्स",
            "desc": "सर्दी की शादी में पैर ठंडे? जूती के साथ मोज़े कैसे पहनें, कुर्ता, साड़ी और लहंगे के साथ कौन-सा बंद फुटवियर चलेगा, और खरीदने से पहले क्या देखें।",
            "card": "सर्दी के फंक्शन में पैर गर्म रखें और आउटफ़िट का लुक भी न बिगड़े।",
            "intro": [
                "दिसंबर में खुली सैंडल और पतली बैली लंबी शाम को ज़रूरत से ज़्यादा ठंडा बना देती हैं। फुटवियर अक्सर सबसे आख़िर में चुना जाता है, पर ठंडे पैर पूरा फंक्शन खराब कर सकते हैं।",
                "यहाँ कुछ आसान तरीके हैं जिनसे पैर गर्म रहें और आउटफ़िट से मैच भी हो जाए।",
            ],
            "sections": [
                {"h": "पैर गर्म रखने के तरीके", "bullets": [
                    "जूती के साथ पतले मोज़े: स्किन टोन या आउटफ़िट से मिलते रंग के सादे मोज़े चुनें, और फंक्शन से पहले दोनों को साथ पहनकर देख लें। देखें कि मोज़े के साथ भी जूती ठीक आती है।",
                    "बंद जूती और मोजड़ी: आगे से बंद होने की वजह से सैंडल के मुकाबले ज़्यादा पैर ढकती है, इसलिए बिना मोज़े के भी थोड़ी गर्म रहती है।",
                    "लंबी कुर्ती या पलाज़ो के साथ एंकल बूट: काले, टैन या ब्राउन रंग के सादे बूट तब अच्छे लगते हैं जब हेम बूट का ज़्यादातर हिस्सा ढक ले।",
                    "साड़ी के नीचे बंद फ्लैट शूज़: साड़ी का हेम ज़्यादातर जूता छुपा देता है, इसलिए यहाँ दिखावे से ज़्यादा आराम चुनें।",
                ]},
                {"h": "आउटफ़िट के हिसाब से फुटवियर", "bullets": [
                    "कुर्ता और स्ट्रेट पैंट: जूती, बंद फ्लैट या एंकल बूट, तीनों चलते हैं।",
                    "लहंगा या अनारकली: कढ़ाई वाली जूती या नीची ब्लॉक हील। अगर डांस करना है तो हील स्थिर रखें।",
                    "साड़ी: बंद फ्लैट या नीची हील। साड़ी की प्लीट बनाते समय यही फुटवियर पहनें ताकि लंबाई सही रहे।",
                    "जींस के साथ छोटी कुर्ती: बूट या साफ़-सुथरे स्नीकर्स आसान लगते हैं और गर्म भी रहते हैं।",
                ]},
                {"h": "खरीदने से पहले देखें", "paras": [
                    "वही साइज़ लें जो आप जो मोज़े पहनेंगी उनके साथ फिट आए, नंगे पैर वाला साइज़ नहीं। तंग जोड़ी जल्दी चुभने लगती है और पैर और ठंडे भी लगते हैं क्योंकि खून का बहाव कम हो जाता है।",
                    "लिस्टिंग की फोटो में सोल और अंदर की लाइनिंग देखें। ठंडी ज़मीन पर पतला सोल मदद नहीं करता, और नरम लाइनिंग नई जोड़ी को पहनने में आसान बनाती है।",
                ]},
            ],
            "faq": [
                ("क्या जूती के साथ मोज़े पहन सकते हैं?", "हाँ। पतले सादे मोज़े चल जाते हैं, बस जूती उनके साथ भी आराम से फिट आनी चाहिए। पहले घर पर पहनकर देख लें।"),
                ("सर्दी की शादी के लिए सबसे गर्म फुटवियर कौन-सा है?", "बंद फुटवियर, जैसे बूट, बंद फ्लैट या बंद जूती। ये खुली सैंडल के मुकाबले पैर ज़्यादा ढकते हैं।"),
                ("क्या एथनिक कपड़ों के साथ बूट अजीब लगते हैं?", "नहीं, अगर बूट सादे हों और आउटफ़िट इतना लंबा हो कि उन्हें थोड़ा ढक ले। कुर्ता और स्ट्रेट पैंट या पलाज़ो के साथ एंकल बूट अच्छी शुरुआत है।"),
            ],
        },
    },
    {
        "slug": "saree-comfort-all-day-wedding",
        "date": "2026-12-18", "cat": "saree", "photo": "hero1",
        "links": [("Saree shapewear", "साड़ी शेपवियर", "saree shapewear for women"),
                  ("Saree pins", "साड़ी पिन", "saree safety pins"),
                  ("Easy-to-drape sarees", "आसान ड्रेप वाली साड़ी", "lightweight saree for women")],
        "related": ["saree-for-beginners", "warm-saree-winter-wedding", "saree-blouse-fit-neck-sleeve-guide"],
        "en": {
            "title": "How to stay comfortable in a saree all day at a wedding",
            "label": "Style notes",
            "desc": "Practical tips to wear a saree for 8 to 10 hours: pinning, petticoat and waist comfort, using the washroom, sitting, walking and keeping the pallu in place.",
            "card": "Pinning, sitting, washroom and pallu: tips for a saree that lasts all day.",
            "intro": [
                "A saree that looks good at 10 am can feel like a problem by 4 pm. The pleats loosen, the waist digs in and you keep adjusting the pallu instead of enjoying the function.",
                "A few small steps before you leave home make the whole day easier.",
            ],
            "sections": [
                {"h": "Before you leave home", "bullets": [
                    "Wear a petticoat with a drawstring or a comfortable elastic, and tie it firmly but not tight. If it digs in when you sit, loosen it before pleating.",
                    "Pleat the saree with your footwear on so the hem just touches the top of the shoe.",
                    "Pin the pleats at the waist, the pallu at the shoulder and the pleats near the hem. Use pins that match the saree colour.",
                    "Do a trial walk, a sit-down and a stair climb at home. If something moves, fix it now.",
                ]},
                {"h": "During the function", "bullets": [
                    "Sitting: Gather the front pleats lightly in one hand and sit slowly. Do not sit on the pleats.",
                    "Washroom: Take a friend, lift the pleats together and hold the pallu in your other hand. Carry two extra pins.",
                    "Walking and stairs: Lift the front hem a little with one hand instead of letting it drag.",
                    "Eating: Throw the pallu over the shoulder, or pin it so it does not touch the plate.",
                ]},
                {"h": "Choose fabric and weight wisely", "paras": [
                    "Light fabrics such as cotton-blend, georgette and crepe are easier on a long day than heavy silk or a lot of embroidery work. If you want something heavy, keep the pallu lighter and the blouse comfortable.",
                    "Also carry a small pouch with safety pins, a hair clip and a small mirror. These take almost no space in a bag and fix most problems.",
                ]},
            ],
            "faq": [
                ("How many pins do I need for a saree?", "Usually three to five: one at the shoulder, one or two at the waist and one or two for the pleats. Carry a few spare ones in your bag."),
                ("How do I stop the saree from slipping at the waist?", "Wear a petticoat that fits firmly at the waist and tuck the saree in over it. A fitted petticoat helps more than tying it very tight."),
                ("Can I wear a saree for a long day without discomfort?", "Yes, if the fabric is light, the blouse fits well and you have tested sitting and walking beforehand."),
            ],
        },
        "hi": {
            "title": "शादी में पूरे दिन साड़ी में आराम से कैसे रहें",
            "label": "स्टाइल नोट्स",
            "desc": "8 से 10 घंटे साड़ी पहनने के आसान सुझाव: पिन लगाना, पेटीकोट और कमर का आराम, वॉशरूम, बैठना-चलना और पल्लू को सही जगह रखना।",
            "card": "पिन, बैठना, वॉशरूम और पल्लू: दिन भर टिकने वाली साड़ी के सुझाव।",
            "intro": [
                "सुबह 10 बजे अच्छी लगने वाली साड़ी शाम 4 बजे तक परेशानी बन सकती है। प्लीट्स ढीली हो जाती हैं, कमर पर चुभन होती है और आप फंक्शन का मज़ा लेने की जगह बार-बार पल्लू ठीक करती रहती हैं।",
                "घर से निकलने से पहले कुछ छोटे कदम पूरे दिन को आसान बना देते हैं।",
            ],
            "sections": [
                {"h": "घर से निकलने से पहले", "bullets": [
                    "ऐसा पेटीकोट पहनें जिसमें नाड़ा या आरामदायक इलास्टिक हो, और उसे मज़बूती से बाँधें पर बहुत कसकर नहीं। बैठने पर चुभे तो प्लीट बनाने से पहले ढीला कर लें।",
                    "जो फुटवियर पहनेंगी वही पहनकर साड़ी की प्लीट बनाएँ, ताकि हेम बस जूते के ऊपर तक रहे।",
                    "कमर पर प्लीट्स, कंधे पर पल्लू और नीचे हेम के पास प्लीट्स में पिन लगाएँ। साड़ी के रंग से मिलती पिन लें।",
                    "घर पर ही थोड़ा चलकर, बैठकर और सीढ़ी चढ़कर देख लें। कुछ खिसके तो अभी ठीक कर लें।",
                ]},
                {"h": "फंक्शन के दौरान", "bullets": [
                    "बैठना: आगे की प्लीट्स को हल्के से एक हाथ में पकड़ें और धीरे बैठें। प्लीट्स के ऊपर न बैठें।",
                    "वॉशरूम: किसी सहेली को साथ ले जाएँ, प्लीट्स मिलकर उठाएँ और दूसरे हाथ से पल्लू पकड़ें। दो एक्स्ट्रा पिन साथ रखें।",
                    "चलना और सीढ़ियाँ: आगे का हेम एक हाथ से थोड़ा उठा लें, उसे घिसटने न दें।",
                    "खाना: पल्लू को कंधे के ऊपर से पीछे डाल लें, या पिन कर लें ताकि प्लेट से न लगे।",
                ]},
                {"h": "फैब्रिक और वज़न सोच-समझकर चुनें", "paras": [
                    "लंबे दिन के लिए कॉटन-ब्लेंड, जॉर्जेट और क्रेप जैसे हल्के फैब्रिक भारी सिल्क या ज़्यादा कढ़ाई वाली साड़ी के मुकाबले आसान रहते हैं। अगर भारी साड़ी पहननी है तो पल्लू हल्का रखें और ब्लाउज़ आरामदायक चुनें।",
                    "साथ में एक छोटा पाउच रखें जिसमें सेफ्टी पिन, हेयर क्लिप और छोटा शीशा हो। ये बैग में लगभग जगह नहीं लेते और ज़्यादातर परेशानियाँ ठीक कर देते हैं।",
                ]},
            ],
            "faq": [
                ("साड़ी में कितनी पिन चाहिए होती हैं?", "आमतौर पर तीन से पाँच: एक कंधे पर, एक-दो कमर पर और एक-दो प्लीट्स के लिए। कुछ एक्स्ट्रा पिन बैग में रखें।"),
                ("साड़ी कमर से खिसके नहीं, इसके लिए क्या करें?", "कमर पर मज़बूती से फिट होने वाला पेटीकोट पहनें और साड़ी को उसके ऊपर अच्छे से खोंसें। बहुत कसकर बाँधने से ज़्यादा फिट पेटीकोट मदद करता है।"),
                ("क्या पूरे दिन साड़ी बिना परेशानी के पहनी जा सकती है?", "हाँ, अगर फैब्रिक हल्का हो, ब्लाउज़ सही फिट हो और आपने पहले से बैठकर और चलकर देख लिया हो।"),
            ],
        },
    },
    {
        "slug": "jhumka-without-piercing",
        "date": "2026-12-18", "cat": "jhumka", "photo": "g-oxidised",
        "links": [("Clip-on jhumkas", "क्लिप-ऑन झुमके", "clip on jhumka earrings for women"),
                  ("Screw-back earrings", "स्क्रू-बैक इयररिंग्स", "screw back earrings for women"),
                  ("Ear cuffs", "ईयर कफ़", "ear cuff for women")],
        "related": ["wear-heavy-earrings-comfortably", "jewellery-according-to-neckline"],
        "en": {
            "title": "How to wear jhumkas without ear piercing",
            "label": "Style notes",
            "desc": "No ear piercing? Wear jhumkas with clip-on and screw-back earrings or ear cuffs. How each works, what to check before buying and how to keep them comfortable.",
            "card": "Clip-on, screw-back and ear cuffs: jhumka looks without a piercing.",
            "intro": [
                "Not everyone has pierced ears, and some people have piercings that have closed. You can still wear jhumkas for a wedding or festival with the right fitting.",
                "Here are the main options, how they work and what to look at before you order.",
            ],
            "sections": [
                {"h": "Options without a piercing", "bullets": [
                    "Clip-on jhumkas: A small clip holds the earring on the earlobe. They are the closest to a regular jhumka and are easy to put on.",
                    "Screw-back or press-fit earrings: These press the earring against the lobe with a screw. They hold more firmly, so check that the pressure feels comfortable.",
                    "Ear cuffs: These wrap around the edge of the ear, so they do not need the lobe at all. They suit a smaller, lighter look.",
                    "Jhumkas with a sahara or ear chain: A chain goes over the ear and shares the weight. Useful with heavier designs.",
                ]},
                {"h": "Keep them comfortable", "bullets": [
                    "Start with lightweight designs. A clip holds a light pair much better than a heavy one.",
                    "Try them for 20 to 30 minutes at home before the function.",
                    "Check the clip pad. Soft padding on the back is gentler on the earlobe.",
                    "Take them off for a break if the lobe feels sore, and do not sleep with them on.",
                ]},
                {"h": "Check before you buy", "paras": [
                    "Read the listing for the type of fitting, the earring weight if given and the material of the clip. If you have sensitive skin, look for a listing that states the metal used.",
                    "Look at the customer photos in reviews to see how the earring sits and how big it looks in real life.",
                ]},
            ],
            "faq": [
                ("Can I wear heavy jhumkas with clip-on fittings?", "It is better to choose lighter designs. Heavy earrings can slip or press on the lobe, so add an ear chain for support."),
                ("Do clip-on earrings hurt?", "A well-padded clip on a light pair is usually comfortable for a few hours. If it feels painful, loosen or remove it."),
                ("Which option looks closest to a normal jhumka?", "Clip-on jhumkas, because the design hangs from the lobe in the same way."),
            ],
        },
        "hi": {
            "title": "बिना कान छिदवाए झुमके कैसे पहनें",
            "label": "स्टाइल नोट्स",
            "desc": "कान नहीं छिदे? क्लिप-ऑन, स्क्रू-बैक इयररिंग्स या ईयर कफ़ से झुमके पहनें। हर विकल्प कैसे काम करता है, खरीदने से पहले क्या देखें और आराम कैसे रखें।",
            "card": "क्लिप-ऑन, स्क्रू-बैक और ईयर कफ़: बिना छेद के झुमके वाला लुक।",
            "intro": [
                "हर किसी के कान छिदे नहीं होते, और कुछ लोगों के छेद बंद हो जाते हैं। फिर भी सही फिटिंग के साथ आप शादी या त्योहार में झुमके पहन सकती हैं।",
                "यहाँ मुख्य विकल्प हैं, वे कैसे काम करते हैं और ऑर्डर से पहले क्या देखना है।",
            ],
            "sections": [
                {"h": "बिना छेद के विकल्प", "bullets": [
                    "क्लिप-ऑन झुमके: एक छोटी क्लिप इयररिंग को कान की लौ पर पकड़ती है। ये आम झुमकों के सबसे करीब हैं और पहनना आसान है।",
                    "स्क्रू-बैक या प्रेस-फिट इयररिंग्स: इनमें स्क्रू से इयररिंग लौ पर दबाकर टिकाई जाती है। पकड़ ज़्यादा मज़बूत होती है, इसलिए देखें कि दबाव आरामदायक लगे।",
                    "ईयर कफ़: ये कान के किनारे पर लिपटते हैं, इसलिए लौ की ज़रूरत ही नहीं पड़ती। छोटे और हल्के लुक के लिए अच्छे हैं।",
                    "सहारा या कान चेन वाले झुमके: चेन कान के ऊपर से जाती है और वज़न बाँटती है। भारी डिज़ाइन के साथ काम की है।",
                ]},
                {"h": "आराम बनाए रखें", "bullets": [
                    "हल्के डिज़ाइन से शुरुआत करें। क्लिप हल्की जोड़ी को भारी जोड़ी के मुकाबले कहीं बेहतर पकड़ती है।",
                    "फंक्शन से पहले घर पर 20 से 30 मिनट पहनकर देखें।",
                    "क्लिप के पैड को जाँचें। पीछे नरम पैडिंग कान की लौ पर हल्की रहती है।",
                    "लौ में दर्द लगे तो बीच में उतारकर आराम दें, और इन्हें पहनकर सोएँ नहीं।",
                ]},
                {"h": "खरीदने से पहले देखें", "paras": [
                    "लिस्टिंग में फिटिंग का प्रकार, इयररिंग का वज़न (अगर दिया हो) और क्लिप का मटेरियल पढ़ें। संवेदनशील त्वचा हो तो ऐसी लिस्टिंग चुनें जिसमें धातु का नाम लिखा हो।",
                    "रिव्यू में ग्राहकों की फोटो देखें, ताकि पता चले कि इयररिंग असल में कैसी बैठती है और कितनी बड़ी दिखती है।",
                ]},
            ],
            "faq": [
                ("क्या क्लिप-ऑन फिटिंग में भारी झुमके पहन सकते हैं?", "हल्के डिज़ाइन चुनना बेहतर है। भारी इयररिंग खिसक सकती है या लौ पर दबाव डाल सकती है, इसलिए सहारे के लिए कान चेन जोड़ें।"),
                ("क्या क्लिप-ऑन इयररिंग्स से दर्द होता है?", "हल्की जोड़ी पर अच्छी पैडिंग वाली क्लिप आमतौर पर कुछ घंटे आरामदायक रहती है। दर्द हो तो ढीला करें या उतार दें।"),
                ("कौन-सा विकल्प आम झुमके जैसा दिखता है?", "क्लिप-ऑन झुमके, क्योंकि डिज़ाइन लौ से उसी तरह लटकता है।"),
            ],
        },
    },
    {
        "slug": "winter-party-wear-dress-designs",
        "date": "2026-12-18", "cat": "dress", "photo": "g-winterparty",
        "links": [("Velvet dresses for women", "महिलाओं की वेलवेट ड्रेस", "velvet dress for women"),
                  ("Full sleeve party dresses", "फुल स्लीव पार्टी ड्रेस", "full sleeve party wear dress for women"),
                  ("Sweater dresses", "स्वेटर ड्रेस", "sweater dress for women")],
        "related": ["winter-party-dress-stay-warm", "new-years-eve-party-indian-wear-plan", "winter-jacket-buying-guide-women", "winter-footwear-with-ethnic-wear", "thermals-under-kurti-suit-saree", "christmas-new-year-red-outfit-ideas", "dress-length-guide-mini-midi-maxi", "valentines-day-outfit-ideas-indian-fusion"],
        "en": {
            "title": "Winter party wear dress for women: 5 designs and how to choose",
            "label": "Style notes",
            "desc": "Velvet, wrap, A-line, sweater and satin dresses for winter parties: how each design looks, which body shapes it suits and what to check before ordering.",
            "card": "Velvet, wrap, A-line, sweater: pick a winter party dress design that works for you.",
            "intro": [
                "Winter party dresses are not only about colour. The design decides how warm you stay, how easy it is to move and how well it layers with a jacket or shrug.",
                "Here are the designs people most often look for, and what each one is good at.",
            ],
            "sections": [
                {"h": "Designs to look at", "bullets": [
                    "Velvet dress: Rich and warm to look at, and it suits evening parties. Pick a stretch blend for easy movement.",
                    "Wrap dress: The tie at the waist lets you adjust the fit. A flattering shape for many body types.",
                    "A-line dress: Skims the body and flares from the waist. Comfortable for eating, sitting and dancing.",
                    "Sweater dress: Knitted and warm, good for casual get-togethers and daytime parties.",
                    "Satin or sequin dress: Dressy but thin, so plan to layer it with a jacket, stockings or a stole.",
                ]},
                {"h": "Pick by comfort", "bullets": [
                    "Full or three-quarter sleeves keep you warmer and work better with a jacket than a sleeveless dress.",
                    "A midi or knee-length hem is easier in cold weather than a very short one.",
                    "Check the neckline, because a high or boat neck is warmer than a deep one.",
                    "Look for a lining in the listing if the fabric is sheer or thin.",
                ]},
                {"h": "How to wear a party dress in cold weather", "bullets": [
                    "Layer on top: A structured blazer, a cropped jacket or a long coat over the dress keeps you warm and still looks dressy. A shrug works for indoor parties.",
                    "Layer underneath: Opaque or fleece-lined tights, or a thin thermal under a longer dress, add warmth without showing.",
                    "Choose the right footwear: Ankle boots or closed heels are warmer than open sandals. Keep a pair of flats in your bag if you will dance or travel.",
                    "Keep accessories light: A scarf or stole that matches the dress works as a warm layer and can come off indoors.",
                ]},
                {"h": "Which design for which party", "bullets": [
                    "New Year's Eve or a night party: Velvet, satin or sequin, with a jacket for the outdoor part.",
                    "Office or friends' get-together: A sweater, wrap or A-line dress in a dark solid colour.",
                    "Family function or day event: A midi A-line or knitted dress in a soft shade, with a shawl or cardigan.",
                ]},
                {"h": "Before you order", "paras": [
                    "Read the size chart for bust, waist and hip measurements and compare them with your own, since party dresses are often cut close to the body.",
                    "Check the fabric details and customer photos. A dress can look different in studio light than it does in a normal room.",
                ]},
            ],
            "faq": [
                ("Which dress design is warmest for winter parties?", "Full-sleeve velvet or knitted designs, usually with a lining. Add a jacket for outdoor events."),
                ("Which design is easiest to dance in?", "An A-line or wrap dress, since both have room around the hips and legs."),
                ("Can I wear a satin dress in winter?", "Yes, if you layer it with a jacket or shrug and wear stockings underneath. The dress alone is thin."),
                ("How do I wear a party dress in winter without feeling cold?", "Layer over and under it: a jacket or coat on top, opaque or fleece-lined tights underneath, and closed footwear such as ankle boots. Keep a stole for indoors."),
            ],
        },
        "hi": {
            "title": "विंटर पार्टी वियर ड्रेस: 5 डिज़ाइन और सही स्टाइल कैसे चुनें",
            "label": "स्टाइल नोट्स",
            "desc": "सर्दी की पार्टी के लिए वेलवेट, रैप, ए-लाइन, स्वेटर और सैटिन ड्रेस: हर डिज़ाइन कैसा दिखता है, किस शेप पर जँचता है और ऑर्डर से पहले क्या देखें।",
            "card": "वेलवेट, रैप, ए-लाइन, स्वेटर: अपने लिए सही विंटर पार्टी ड्रेस डिज़ाइन चुनें।",
            "intro": [
                "विंटर पार्टी ड्रेस सिर्फ़ रंग की बात नहीं है। डिज़ाइन तय करता है कि आपको कितनी गर्मी मिलेगी, चलना-फिरना कितना आसान होगा और जैकेट या श्रग के साथ लेयरिंग कैसी लगेगी।",
                "यहाँ वे डिज़ाइन हैं जो लोग सबसे ज़्यादा खोजते हैं, और हर एक किस चीज़ में अच्छा है।",
            ],
            "sections": [
                {"h": "देखने लायक डिज़ाइन", "bullets": [
                    "वेलवेट ड्रेस: देखने में रिच और गरम लगती है, शाम की पार्टी के लिए अच्छी। आसान मूवमेंट के लिए स्ट्रेच वाला ब्लेंड चुनें।",
                    "रैप ड्रेस: कमर पर बँधी गाँठ से फिटिंग एडजस्ट हो जाती है। कई तरह की बॉडी पर अच्छी लगने वाली शेप।",
                    "ए-लाइन ड्रेस: शरीर के पास रहती है और कमर से नीचे फैलती है। खाने, बैठने और डांस के लिए आरामदायक।",
                    "स्वेटर ड्रेस: बुनी हुई और गरम, कैज़ुअल गेट-टुगेदर और दिन की पार्टी के लिए अच्छी।",
                    "सैटिन या सीक्वेन ड्रेस: ड्रेसी लुक देती है पर पतली होती है, इसलिए जैकेट, स्टॉकिंग्स या स्टोल के साथ लेयर करने की योजना रखें।",
                ]},
                {"h": "आराम के हिसाब से चुनें", "bullets": [
                    "फुल या थ्री-फोर्थ स्लीव ज़्यादा गर्म रखती हैं और स्लीवलेस के मुकाबले जैकेट के साथ बेहतर लगती हैं।",
                    "ठंड में बहुत छोटी ड्रेस के मुकाबले मिडी या घुटने तक की लंबाई आसान रहती है।",
                    "नेकलाइन देखें, क्योंकि ऊँची या बोट नेक डीप नेक से ज़्यादा गर्म होती है।",
                    "अगर फैब्रिक पतला या पारदर्शी हो तो लिस्टिंग में लाइनिंग देखें।",
                ]},
                {"h": "ठंड में पार्टी ड्रेस कैसे पहनें", "bullets": [
                    "ऊपर से लेयर करें: ड्रेस के ऊपर ब्लेज़र, क्रॉप जैकेट या लंबा कोट गर्माहट देता है और लुक भी ड्रेसी रहता है। घर के अंदर की पार्टी के लिए श्रग चलता है।",
                    "नीचे से लेयर करें: ओपेक या फ़्लीस वाली टाइट्स, या लंबी ड्रेस के नीचे पतला थर्मल, बिना दिखे गर्माहट देते हैं।",
                    "सही फ़ुटवियर चुनें: एंकल बूट्स या बंद हील्स खुली सैंडल से ज़्यादा गर्म रहती हैं। डांस या सफ़र हो तो बैग में फ़्लैट्स की एक जोड़ी रखें।",
                    "एक्सेसरीज़ हल्की रखें: ड्रेस से मेल खाता स्कार्फ़ या स्टोल गर्म लेयर का काम करता है और अंदर आकर उतारा जा सकता है।",
                ]},
                {"h": "कौन सी पार्टी के लिए कौन सा डिज़ाइन", "bullets": [
                    "न्यू ईयर की रात या नाइट पार्टी: वेलवेट, सैटिन या सीक्वेन, और बाहर के हिस्से के लिए जैकेट।",
                    "ऑफ़िस या दोस्तों का गेट-टुगेदर: गहरे सादे रंग में स्वेटर, रैप या ए-लाइन ड्रेस।",
                    "पारिवारिक फ़ंक्शन या दिन का कार्यक्रम: हल्के शेड में मिडी ए-लाइन या बुनी हुई ड्रेस, साथ में शॉल या कार्डिगन।",
                ]},
                {"h": "ऑर्डर से पहले", "paras": [
                    "बस्ट, वेस्ट और हिप का साइज़ चार्ट पढ़कर अपने नाप से मिलाएँ, क्योंकि पार्टी ड्रेस अक्सर शरीर के क़रीब सिली होती हैं।",
                    "फैब्रिक की जानकारी और ग्राहकों की फोटो देखें। स्टूडियो की रोशनी में ड्रेस कमरे की आम रोशनी से अलग दिख सकती है।",
                ]},
            ],
            "faq": [
                ("सर्दी की पार्टी के लिए सबसे गरम ड्रेस डिज़ाइन कौन-सा है?", "फुल स्लीव वेलवेट या बुने हुए डिज़ाइन, आमतौर पर लाइनिंग के साथ। बाहर के इवेंट में ऊपर से जैकेट पहनें।"),
                ("किस डिज़ाइन में डांस करना सबसे आसान है?", "ए-लाइन या रैप ड्रेस, क्योंकि दोनों में कूल्हों और पैरों के आसपास जगह रहती है।"),
                ("क्या सर्दी में सैटिन ड्रेस पहन सकते हैं?", "हाँ, अगर जैकेट या श्रग से लेयर करें और नीचे स्टॉकिंग्स पहनें। अकेली ड्रेस पतली होती है।"),
                ("ठंड लगे बिना सर्दी में पार्टी ड्रेस कैसे पहनें?", "ऊपर और नीचे दोनों तरफ़ लेयर करें: ऊपर जैकेट या कोट, नीचे ओपेक या फ़्लीस टाइट्स, और एंकल बूट्स जैसा बंद फ़ुटवियर। अंदर के लिए एक स्टोल साथ रखें।"),
            ],
        },
    },
    {
        "slug": "saree-history-ancient-to-modern",
        "date": "2026-12-18", "cat": "saree", "photo": "u-teal-handloom-saree",
        "links": [("Handloom sarees", "हैंडलूम साड़ी", "handloom saree for women"),
                  ("Cotton sarees", "कॉटन साड़ी", "cotton saree for women"),
                  ("Ready-to-wear sarees", "रेडी-टू-वियर साड़ी", "ready to wear saree for women")],
        "related": ["saree-for-beginners", "warm-saree-winter-wedding", "saree-blouse-fit-neck-sleeve-guide"],
        "en": {
            "title": "The history of the saree: from ancient cloth to modern drapes",
            "label": "Fashion history",
            "desc": "How the saree travelled from early Indian textiles and ancient sculptures to regional drapes and today's ready-to-wear styles, and what it means when you choose one.",
            "card": "From ancient draped cloth to today's pre-stitched sarees, in simple steps.",
            "intro": [
                "The saree is one of the oldest ways of dressing still worn every day. The word itself comes from Sanskrit and means a strip of cloth, which is a good description of the garment.",
                "Historians do not agree on every date, so this guide keeps to what museums, government sources and writers on textiles broadly agree on.",
            ],
            "sections": [
                {"h": "Early cloth and ancient sculptures", "bullets": [
                    "Indus Valley sites such as Mohenjo-Daro have given us dye vats and fragments of dyed cotton, showing that cotton cloth was woven and coloured very early.",
                    "Early Vedic texts speak of a lower garment (vasa) and an upper garment (adhivasa), which already shows the idea of an unstitched, draped outfit.",
                    "Sculptures from the Mauryan period onward, such as the Didarganj Yakshi, show a neatly folded lower garment.",
                    "Sculptures from about the 1st to the 6th century show draped garments in many styles, and some show fine, almost see-through muslin.",
                ]},
                {"h": "Regional drapes", "bullets": [
                    "Over time, different regions developed their own ways of wearing it. Writers on textiles note that there are well over a hundred ways to drape one.",
                    "The most common today is the nivi drape: pleats tucked at the waist and the pallu over the left shoulder.",
                    "Some rural drapes wrap the cloth between the legs so it is easy for work and movement.",
                    "Regions are also known for their weaves, such as Banarasi silk for brides or the white and gold sarees of Kerala.",
                ]},
                {"h": "The saree today", "paras": [
                    "Today most sarees are made on machine looms, but many weavers still work on handlooms, and hand-woven sarees are valued for their texture and craft.",
                    "A saree is still sold as a length of cloth and worn with a blouse and a petticoat. Alongside that, ready-to-wear and pre-stitched sarees have appeared for people who want the look without learning the pleats.",
                    "Knowing this history helps when you buy: a plain cotton saree, a heavy silk saree and a pre-stitched saree are all part of the same long tradition, and the right one depends on the occasion and how comfortable you want to be.",
                ]},
            ],
            "faq": [
                ("What does the word saree mean?", "It comes from a Sanskrit word meaning a strip of cloth."),
                ("Is the saree really stitched together?", "A traditional saree is an unstitched length of cloth. Only the blouse and petticoat are stitched, though pre-stitched sarees now exist."),
                ("Why are there so many ways to wear a saree?", "Different regions, climates and kinds of work led to different drapes, so the same cloth can be worn in many ways."),
            ],
        },
        "hi": {
            "title": "साड़ी का इतिहास: प्राचीन कपड़े से आज के ड्रेप तक",
            "label": "फ़ैशन इतिहास",
            "desc": "भारत के शुरुआती वस्त्रों और प्राचीन मूर्तियों से लेकर क्षेत्रीय ड्रेप और आज की रेडी-टू-वियर साड़ी तक का सफ़र, और खरीदते समय इससे क्या सीख मिलती है।",
            "card": "प्राचीन लिपटे कपड़े से आज की प्री-स्टिच्ड साड़ी तक, आसान भाषा में।",
            "intro": [
                "साड़ी उन गिने-चुने पहनावों में से है जो सबसे पुराने हैं और आज भी रोज़ पहने जाते हैं। शब्द 'साड़ी' संस्कृत से आया है और इसका मतलब कपड़े की पट्टी है, जो इस पहनावे का सही वर्णन है।",
                "इतिहासकार हर तारीख़ पर एकमत नहीं हैं, इसलिए यहाँ वही बातें हैं जिन पर संग्रहालय, सरकारी स्रोत और वस्त्र विषय पर लिखने वाले आमतौर पर सहमत हैं।",
            ],
            "sections": [
                {"h": "शुरुआती कपड़ा और प्राचीन मूर्तियाँ", "bullets": [
                    "मोहनजोदड़ो जैसे सिंधु घाटी स्थलों से रंगाई के कुंड और रंगे हुए सूती कपड़े के टुकड़े मिले हैं, जो बताते हैं कि सूती कपड़ा बहुत पहले बुना और रंगा जाता था।",
                    "शुरुआती वैदिक ग्रंथों में निचले वस्त्र (वास) और ऊपरी वस्त्र (अधिवास) का ज़िक्र है, यानी बिना सिले, लपेटकर पहनने के पहनावे का विचार तब भी था।",
                    "मौर्य काल की मूर्तियों में, जैसे दीदारगंज की यक्षी, करीने से तह किया हुआ निचला वस्त्र दिखता है।",
                    "लगभग पहली से छठी सदी की मूर्तियों में लिपटे हुए वस्त्र कई शैलियों में दिखते हैं, और कुछ में बारीक, लगभग पारदर्शी मलमल भी दिखता है।",
                ]},
                {"h": "क्षेत्रीय ड्रेप", "bullets": [
                    "समय के साथ हर इलाके ने इसे पहनने का अपना तरीका बनाया। वस्त्र विषय पर लिखने वाले बताते हैं कि साड़ी पहनने के सौ से भी ज़्यादा तरीके हैं।",
                    "आज सबसे आम निवी ड्रेप है: कमर पर खोंसी हुई प्लीट्स और बाएँ कंधे पर पल्लू।",
                    "कुछ ग्रामीण ड्रेप में कपड़ा पैरों के बीच से लपेटा जाता है, ताकि काम और चलना-फिरना आसान रहे।",
                    "अलग-अलग इलाके अपनी बुनाई के लिए भी जाने जाते हैं, जैसे दुल्हन के लिए बनारसी सिल्क या केरल की सफ़ेद और सुनहरी साड़ियाँ।",
                ]},
                {"h": "आज की साड़ी", "paras": [
                    "आज ज़्यादातर साड़ियाँ मशीन करघे पर बनती हैं, पर कई बुनकर अब भी हथकरघे पर काम करते हैं, और हाथ से बुनी साड़ी की बनावट और कारीगरी की कद्र की जाती है।",
                    "साड़ी आज भी कपड़े के एक थान के रूप में बिकती है और ब्लाउज़ और पेटीकोट के साथ पहनी जाती है। इसके साथ अब रेडी-टू-वियर और प्री-स्टिच्ड साड़ियाँ भी आ गई हैं, उनके लिए जो प्लीट्स सीखे बिना वही लुक चाहते हैं।",
                    "ये इतिहास जानना खरीदते समय काम आता है: सादी कॉटन साड़ी, भारी सिल्क साड़ी और प्री-स्टिच्ड साड़ी, सब उसी लंबी परंपरा का हिस्सा हैं, और सही चुनाव मौके और आपके आराम पर निर्भर करता है।",
                ]},
            ],
            "faq": [
                ("साड़ी शब्द का क्या मतलब है?", "ये एक संस्कृत शब्द से आया है जिसका मतलब कपड़े की पट्टी है।"),
                ("क्या साड़ी सिली हुई होती है?", "पारंपरिक साड़ी बिना सिले कपड़े का थान होती है। सिर्फ़ ब्लाउज़ और पेटीकोट सिले जाते हैं, हालाँकि अब प्री-स्टिच्ड साड़ियाँ भी मिलती हैं।"),
                ("साड़ी पहनने के इतने तरीके क्यों हैं?", "अलग इलाकों, मौसम और काम के हिसाब से अलग ड्रेप बने, इसलिए एक ही कपड़ा कई तरह से पहना जाता है।"),
            ],
        },
    },
    {
        "slug": "lehenga-history-ancient-to-modern",
        "date": "2026-12-19", "cat": "saree", "photo": "p-mehndi-bride",
        "links": [("Lehenga choli sets", "लहंगा चोली सेट", "lehenga choli set for women"),
                  ("Cotton and printed lehengas", "कॉटन और प्रिंटेड लहंगा", "cotton printed lehenga for women"),
                  ("Lehenga dupattas", "लहंगे के दुपट्टे", "dupatta for lehenga women")],
        "related": ["saree-history-ancient-to-modern", "wedding-guest-lehenga-saree-anarkali", "winter-sangeet-outfit-easy-to-dance"],
        "en": {
            "title": "History of the lehenga: from regional skirts to wedding favourite",
            "label": "Fashion history",
            "desc": "How the lehenga grew out of long gathered skirts worn across India, how Gujarat, Rajasthan and Awadh styles differ, and what this means when you buy one today.",
            "card": "Gujarat, Rajasthan, Awadh: how the lehenga took shape, and what it means for you.",
            "intro": [
                "Today the lehenga is almost the first outfit people think of for a wedding. But it did not begin as a bridal outfit. It grew out of long, gathered skirts worn in many regions, each with its own cut, fabric and embroidery.",
                "A little history makes shopping easier, because many of the choices you see online, such as flare, border and fabric, come from these regional styles.",
            ],
            "sections": [
                {"h": "A long skirt with many regional versions", "paras": [
                    "A lehenga is, at its simplest, a long skirt gathered at the waist. It is worn with a choli or blouse and a dupatta. Textile writers connect it with older draped and wrapped lower garments of the subcontinent, and the same skirt is known by different names in different places, such as ghagra and chaniya.",
                    "Sources do not agree on a clear starting date, so we do not give one here. What they do agree on is that the skirt belongs to many regions, with Rajasthan and Gujarat especially associated with it.",
                ]},
                {"h": "How the regions differ", "bullets": [
                    "Rajasthan: The kalidar style is made from panels, which gives a wide flare at the hem. Mirror work and embroidery are part of the regional tradition.",
                    "Gujarat: Textile histories describe Gujarat lehengas as straight-cut and gathered at the waist with a drawstring. Surat was known for brocade, embroidered silk and zardozi work.",
                    "Awadh (Lucknow region): Straight-cut skirts stitched to a narrow belt. Twentieth-century examples are described in Banarasi silk brocade, silk or satin, usually with a gota or zardozi border above the hem.",
                ]},
                {"h": "Fabric and embroidery that kept coming back", "paras": [
                    "Silk, brocade, satin and cotton appear again and again in historical descriptions, along with zari, gota, zardozi and mirror work. Royal courts used richer metal thread and stones, while everyday versions used printed or dyed cotton.",
                    "In the twentieth century the choli gradually gave way to the blouse and short kurta in many places, and the dupatta was draped in a half-saree style. Over time the lehenga also became a common choice for weddings, and that is the form most of us now know.",
                ]},
                {"h": "What this means when you buy one", "bullets": [
                    "Choose the flare for the event: a wide kalidar-style flare suits dancing at a sangeet, while a straighter cut is easier for a long sit-down wedding.",
                    "Heavy zardozi or gota borders look rich but add weight. Check the product description for the border and the lining, and think about carrying it for hours.",
                    "Cotton or lightly printed lehengas are a sensible choice for day functions and for repeat wear. Save the brocade and silk for the main events.",
                    "Check the waist: a drawstring waist is forgiving on size, while a fixed waistband needs accurate measurements from the size chart.",
                ]},
            ],
            "faq": [
                ("What is a lehenga?", "A lehenga is a long skirt gathered at the waist, worn with a choli or blouse and a dupatta. It is worn for weddings, festivals and other celebrations."),
                ("Is a lehenga the same as a ghagra?", "They are closely related long, gathered skirts. The names change with region and with the way the skirt is cut, and shops often use them loosely."),
                ("Which lehenga style is easiest to dance in?", "A wide-flare, panelled (kalidar) style gives you room to move. Check that the lining is soft and not too heavy."),
                ("Can I wear a lehenga more than once?", "Yes. A plainer lehenga in cotton or silk-blend can be paired with different blouses and dupattas, which makes it easy to repeat."),
            ],
        },
        "hi": {
            "title": "लहंगे का इतिहास: इलाकाई घाघरे से शादी की पसंद तक",
            "label": "फ़ैशन इतिहास",
            "desc": "लहंगा कैसे देश भर में पहने जाने वाले लंबे घेरदार घाघरे से बना, गुजरात, राजस्थान और अवध के स्टाइल में क्या फ़र्क है, और आज खरीदते समय ये क्यों काम आता है।",
            "card": "गुजरात, राजस्थान, अवध: लहंगा कैसे बना, और खरीदते समय इसका क्या मतलब है।",
            "intro": [
                "आज शादी का नाम आते ही सबसे पहले लहंगा याद आता है। पर लहंगा शुरू से दुल्हन का पहनावा नहीं था। ये अलग-अलग इलाकों में पहने जाने वाले लंबे, घेरदार घाघरों से निकला है, जिनका अपना कट, कपड़ा और कढ़ाई होती थी।",
                "थोड़ा इतिहास जानने से खरीदारी आसान हो जाती है, क्योंकि ऑनलाइन दिखने वाली कई चीज़ें, जैसे घेर, बॉर्डर और कपड़ा, इन्हीं इलाकाई स्टाइल से आती हैं।",
            ],
            "sections": [
                {"h": "एक लंबा घाघरा, कई इलाकाई रूप", "paras": [
                    "लहंगा सीधे शब्दों में कमर पर चुन्नट डाला हुआ लंबा घाघरा है, जिसके साथ चोली या ब्लाउज़ और दुपट्टा पहना जाता है। कपड़ों के जानकार इसे उपमहाद्वीप के पुराने लपेटकर पहने जाने वाले निचले वस्त्रों से जोड़ते हैं, और अलग जगहों पर इसे घाघरा, चनिया जैसे अलग नामों से जाना जाता है।",
                    "इसकी शुरुआत की पक्की तारीख़ पर स्रोत एकमत नहीं हैं, इसलिए हम यहाँ कोई तारीख़ नहीं दे रहे। जिस बात पर वे सहमत हैं वो ये है कि ये घाघरा कई इलाकों का पहनावा रहा है, और राजस्थान और गुजरात से इसका खास नाता है।",
                ]},
                {"h": "इलाकों के हिसाब से फ़र्क", "bullets": [
                    "राजस्थान: कलीदार स्टाइल कलियों को जोड़कर बनता है, जिससे नीचे चौड़ा घेर आता है। शीशे का काम और कढ़ाई यहाँ की परंपरा का हिस्सा हैं।",
                    "गुजरात: कपड़ा-इतिहास में गुजरात के लहंगों को सीधे कट का बताया गया है, जो कमर पर नाड़े से कसा जाता है। सूरत ब्रोकेड, कढ़ाई वाले रेशम और ज़रदोज़ी के काम के लिए जाना जाता था।",
                    "अवध (लखनऊ इलाका): सीधे कट का घाघरा जो पतली पट्टी पर सिला जाता है। बीसवीं सदी के उदाहरणों में बनारसी सिल्क ब्रोकेड, रेशम या साटन और हेम के ऊपर गोटा या ज़रदोज़ी का बॉर्डर बताया गया है।",
                ]},
                {"h": "कपड़े और कढ़ाई जो बार-बार लौटे", "paras": [
                    "पुराने विवरणों में रेशम, ब्रोकेड, साटन और सूती कपड़े के साथ ज़री, गोटा, ज़रदोज़ी और शीशे का काम बार-बार आता है। राज-दरबारों में ज़्यादा सोने-चाँदी के धागे और रत्न लगते थे, जबकि रोज़ के घाघरे छपे या रंगे हुए सूती कपड़े के होते थे।",
                    "बीसवीं सदी में कई जगह चोली की जगह ब्लाउज़ और छोटी कुर्ती आ गई, और दुपट्टा आधी साड़ी की तरह ओढ़ा जाने लगा। धीरे-धीरे लहंगा शादियों का आम पहनावा भी बन गया, और यही रूप आज हम सबसे ज़्यादा जानते हैं।",
                ]},
                {"h": "खरीदते समय इसका क्या मतलब है", "bullets": [
                    "मौके के हिसाब से घेर चुनें: संगीत में नाचने के लिए चौड़ा कलीदार घेर ठीक रहता है, जबकि लंबी बैठक वाली शादी में सीधा कट आसान रहता है।",
                    "भारी ज़रदोज़ी या गोटे का बॉर्डर रिच दिखता है पर वज़न बढ़ाता है। बॉर्डर और अस्तर के बारे में प्रोडक्ट डिस्क्रिप्शन पढ़ें, और सोचें कि इसे घंटों संभालना पड़ेगा।",
                    "दिन के फंक्शन और बार-बार पहनने के लिए कॉटन या हल्का प्रिंटेड लहंगा समझदारी का चुनाव है। ब्रोकेड और सिल्क मुख्य मौकों के लिए रखें।",
                    "कमर देखें: नाड़े वाली कमर साइज़ में थोड़ी छूट देती है, जबकि फिक्स्ड बैंड के लिए साइज़ चार्ट से सही नाप लेना ज़रूरी है।",
                ]},
            ],
            "faq": [
                ("लहंगा क्या होता है?", "लहंगा कमर पर चुन्नट वाली लंबी स्कर्ट है, जिसे चोली या ब्लाउज़ और दुपट्टे के साथ पहना जाता है। इसे शादी, त्योहार और दूसरे उत्सवों में पहनते हैं।"),
                ("क्या लहंगा और घाघरा एक ही हैं?", "दोनों करीबी रिश्तेदार हैं, यानी लंबे घेरदार घाघरे। इलाके और कट के हिसाब से नाम बदलते हैं, और दुकानें अक्सर दोनों नाम ढीले-ढाले ढंग से इस्तेमाल करती हैं।"),
                ("किस स्टाइल का लहंगा पहनकर नाचना आसान है?", "चौड़े घेर वाला कलीदार स्टाइल चलने-नाचने की जगह देता है। देख लें कि अस्तर मुलायम हो और बहुत भारी न हो।"),
                ("क्या लहंगा एक से ज़्यादा बार पहन सकते हैं?", "हाँ। कॉटन या सिल्क-ब्लेंड का सादा लहंगा अलग ब्लाउज़ और दुपट्टे के साथ पहना जा सकता है, जिससे उसे दोहराना आसान हो जाता है।"),
            ],
        },
    },
    {
        "slug": "get-the-look-bollywood-chiffon-saree",
        "date": "2026-12-19", "cat": "saree", "photo": "u-white-organza-saree",
        "links": [("Chiffon sarees", "शिफॉन साड़ी", "chiffon saree for women"),
                  ("Matching saree blouses", "मैचिंग साड़ी ब्लाउज़", "readymade saree blouse for women"),
                  ("Saree shapewear and petticoats", "साड़ी पेटीकोट और शेपवियर", "saree shapewear petticoat for women")],
        "related": ["saree-for-beginners", "saree-comfort-all-day-wedding", "saree-blouse-fit-neck-sleeve-guide", "fabric-guide-cotton-rayon-georgette"],
        "en": {
            "title": "Get the look: the classic Hindi-film chiffon saree, on a budget",
            "label": "Get the look",
            "desc": "Recreate the flowing chiffon saree look of classic Hindi films: tone-on-tone colour, easy draping, the right blouse and jewellery, and staying warm.",
            "card": "Flowing chiffon, one colour, simple styling: how to recreate the film-saree look.",
            "intro": [
                "Chiffon sarees have a long place in Hindi cinema. Writers on film costume point to the 1980s and 1990s, with films such as Mr. India (1987) and Chandni (1989), as the time when flowing chiffon sarees became a big part of the screen look.",
                "You do not need a film budget to get this feeling. It comes down to a light fabric, one clear colour and simple styling. Here is how to recreate it for a function or a party, with our tips on keeping it practical in winter.",
            ],
            "sections": [
                {"h": "What makes the look", "bullets": [
                    "Fabric: A light, flowing chiffon that moves when you walk. Georgette gives a similar drape and is a little easier to handle.",
                    "Colour: Tone on tone. A museum write-up on the 1987 film describes a blue saree worn with a matching blue blouse and bindi, and that single-colour idea is the easiest part to copy.",
                    "Blouse: Keep it simple and fitted, in the same colour or a close shade. A well-fitting plain blouse lets the saree do the talking.",
                    "Jewellery: Small studs or light jhumkas, and a bindi in a matching colour. Skip heavy sets, because the look is about softness.",
                ]},
                {"h": "How to wear it so it stays in place", "bullets": [
                    "Chiffon is slippery. Wear a snug petticoat in a matching colour, and use safety pins at the shoulder, the waist tuck and along the pleats.",
                    "Do the pleats a little smaller than you would for cotton, and pin each one lightly so they do not spread.",
                    "Let the pallu fall loose over one shoulder for the flowing look, but pin it at the shoulder so it stays put when you move.",
                    "Wear the shoes you plan to use while draping, so the hem does not drag on the floor.",
                ]},
                {"h": "Making it work in winter", "paras": [
                    "Chiffon is thin, so for a cold evening add layers that do not spoil the line: a fitted full-sleeve blouse, a plain or embroidered shawl in a matching colour, or a thin thermal worn under the blouse. Keep the colours close so the single-colour look is not broken.",
                    "Our shawl and saree styling guide has more ideas for draping a shawl with a saree.",
                ]},
                {"h": "A simple shopping list", "bullets": [
                    "One chiffon or georgette saree in a solid colour you like, with a matching blouse piece or a ready-made blouse.",
                    "A petticoat in the same shade, and shapewear if you want a smooth line.",
                    "A pack of safety pins and a pair of small earrings.",
                    "A shawl or wrap in a matching or neutral colour for winter evenings.",
                ]},
            ],
            "faq": [
                ("Is chiffon or georgette easier for a first-timer?", "Georgette is a bit heavier and holds pleats better, so many beginners find it easier. Chiffon is lighter and more flowing but needs more pinning."),
                ("Which colour is best for this look?", "Any single colour works, as long as the blouse and saree are in the same or a very close shade. Pick the colour that suits your skin tone and the event."),
                ("Can I wear a chiffon saree in winter?", "Yes, with layers: a full-sleeve blouse, a thermal underneath and a shawl in a matching colour keep you warm without losing the look."),
            ],
        },
        "hi": {
            "title": "गेट द लुक: हिंदी फ़िल्मों वाली क्लासिक शिफॉन साड़ी, कम बजट में",
            "label": "गेट द लुक",
            "desc": "हिंदी फ़िल्मों की बहती हुई शिफॉन साड़ी का लुक कैसे बनाएँ: एक रंग, आसान ड्रेप, सही ब्लाउज़ और ज्वेलरी, और सर्दी में आराम कैसे रखें।",
            "card": "बहता शिफॉन, एक रंग, सादी स्टाइलिंग: फ़िल्मी साड़ी का लुक कैसे बनाएँ।",
            "intro": [
                "हिंदी सिनेमा में शिफॉन साड़ी की अपनी जगह रही है। फ़िल्म कॉस्ट्यूम पर लिखने वाले 1980 और 1990 के दशक को, और मिस्टर इंडिया (1987) और चाँदनी (1989) जैसी फ़िल्मों को, वो दौर बताते हैं जब बहती शिफॉन साड़ी स्क्रीन के लुक का बड़ा हिस्सा बनी।",
                "ये एहसास पाने के लिए फ़िल्मी बजट नहीं चाहिए। बात बस हल्के कपड़े, एक साफ़ रंग और सादी स्टाइलिंग की है। यहाँ बताया है कि किसी फंक्शन या पार्टी के लिए इसे कैसे बनाएँ, और सर्दी में इसे आरामदायक कैसे रखें।",
            ],
            "sections": [
                {"h": "लुक किससे बनता है", "bullets": [
                    "कपड़ा: हल्का, बहता हुआ शिफॉन जो चलने पर लहराए। जॉर्जेट भी ऐसा ही ड्रेप देता है और संभालना थोड़ा आसान है।",
                    "रंग: टोन-ऑन-टोन। 1987 की फ़िल्म पर एक म्यूज़ियम लेख में नीली साड़ी के साथ मैचिंग नीले ब्लाउज़ और बिंदी का ज़िक्र है, और एक ही रंग का ये आइडिया कॉपी करना सबसे आसान है।",
                    "ब्लाउज़: सादा और फिटेड रखें, उसी रंग या बहुत मिलते शेड में। अच्छी फिटिंग वाला सादा ब्लाउज़ साड़ी को चमकने देता है।",
                    "ज्वेलरी: छोटे स्टड या हल्के झुमके, और मैचिंग रंग की बिंदी। भारी सेट छोड़ दें, क्योंकि ये लुक कोमलता का है।",
                ]},
                {"h": "ऐसे पहनें कि टिकी रहे", "bullets": [
                    "शिफॉन फिसलता है। मैचिंग रंग का कसा हुआ पेटीकोट पहनें, और कंधे, कमर के खोंसे हुए हिस्से और प्लीट्स पर सेफ़्टी पिन लगाएँ।",
                    "प्लीट्स कॉटन के मुक़ाबले थोड़ी छोटी बनाएँ, और हर प्लीट में हल्की-सी पिन लगा दें ताकि वो फैले नहीं।",
                    "बहते लुक के लिए पल्लू एक कंधे पर खुला छोड़ें, पर कंधे पर पिन ज़रूर लगाएँ ताकि चलने में न खिसके।",
                    "ड्रेप करते समय वही फुटवियर पहनें जो पहनने वाली हैं, ताकि हेम ज़मीन पर न घिसे।",
                ]},
                {"h": "सर्दी में कैसे निभाएँ", "paras": [
                    "शिफॉन पतला होता है, इसलिए ठंडी शाम के लिए ऐसी लेयर जोड़ें जो लाइन न बिगाड़े: फिटेड फुल-स्लीव ब्लाउज़, मैचिंग रंग की सादी या कढ़ाई वाली शॉल, या ब्लाउज़ के नीचे पतला थर्मल। रंग पास-पास रखें ताकि एक रंग वाला लुक न टूटे।",
                    "साड़ी के साथ शॉल कैसे ओढ़ें, इसके और आइडिया हमारी शॉल और साड़ी स्टाइलिंग गाइड में हैं।",
                ]},
                {"h": "खरीदारी की सरल सूची", "bullets": [
                    "पसंद के सॉलिड रंग में एक शिफॉन या जॉर्जेट साड़ी, मैचिंग ब्लाउज़ पीस या रेडीमेड ब्लाउज़ के साथ।",
                    "उसी शेड का पेटीकोट, और चिकनी लाइन चाहिए तो शेपवियर।",
                    "सेफ़्टी पिन का पैक और छोटे झुमके की एक जोड़ी।",
                    "सर्दी की शामों के लिए मैचिंग या न्यूट्रल रंग की शॉल।",
                ]},
            ],
            "faq": [
                ("पहली बार के लिए शिफॉन आसान है या जॉर्जेट?", "जॉर्जेट थोड़ा भारी होता है और प्लीट्स बेहतर पकड़ता है, इसलिए कई शुरुआती लोगों को आसान लगता है। शिफॉन हल्का और ज़्यादा बहता है पर उसमें ज़्यादा पिन लगानी पड़ती हैं।"),
                ("इस लुक के लिए कौन-सा रंग सबसे अच्छा है?", "कोई भी एक रंग चलता है, बशर्ते ब्लाउज़ और साड़ी एक ही या बहुत मिलते शेड में हों। वो रंग चुनें जो आपकी स्किन टोन और मौके पर सूट करे।"),
                ("क्या सर्दी में शिफॉन साड़ी पहन सकते हैं?", "हाँ, लेयर के साथ: फुल-स्लीव ब्लाउज़, नीचे थर्मल और मैचिंग रंग की शॉल से गर्माहट भी रहती है और लुक भी।"),
            ],
        },
    },
    {
        "slug": "jutti-mojari-history-ancient-to-modern",
        "date": "2026-12-20", "cat": "jutti", "photo": "u-orange-jutti",
        "links": [("Embroidered juttis for women", "कढ़ाई वाली जूती", "embroidered jutti for women"),
                  ("Rajasthani mojari for women", "राजस्थानी मोजड़ी", "mojari for women"),
                  ("Juttis to wear with kurta sets", "कुर्ता सेट के साथ जूती", "jutti for women ethnic wear")],
        "related": ["jutti-size-fit-break-in", "winter-footwear-with-ethnic-wear", "plain-kurta-set-four-ways"],
        "en": {
            "title": "History of the jutti and mojari: from village craft to today",
            "label": "Fashion history",
            "desc": "Where the jutti, mojari and khussa come from, how Punjab and Rajasthan names differ, why they have no left or right foot, and what this means when you buy a pair.",
            "card": "Jutti, mojari, khussa: one shoe family, many names. Its story and how to buy well.",
            "intro": [
                "The jutti is one of the few pieces of footwear that looks right with a kurta, a saree, a lehenga and even jeans. It is also one of the oldest handmade shoe traditions still being sold today.",
                "Writers do not agree on an exact start date, so we do not give one. What they do agree on is the region, the craft and the way the shoe is made, and that is enough to help you buy a better pair.",
            ],
            "sections": [
                {"h": "One shoe family, many names", "paras": [
                    "In Punjab (on both sides of the border) the shoe is called a jutti. Elsewhere in India it is often called a mojari, which is the name most associated with Rajasthan, and in Pakistan the name khussa is used. A craft write-up on the Jodhpur mojari treats these as one shoe under different regional names, while other writers list small differences in style.",
                    "A shared detail across sources: the traditional shoe has no separate left and right. Both shoes are cut the same and soften to your feet with wear.",
                ]},
                {"h": "From daily necessity to ornament", "paras": [
                    "A Sahapedia article on the Jodhpur mojari describes it as a daily necessity in rural Rajasthan, worn by both men and women, made by cobblers called mochis. The same article says the simple mojari became highly ornamental in the Mughal period.",
                    "Wikipedia says the gold and silver thread embroidery on juttis was inspired by royalty in the subcontinent. It also names Amritsar and Patiala as known centres for the heavily embroidered tilla jutti. Another popular article notes that real gold and silver thread was used in the times of kings and queens, which is why embroidered juttis still look festive today.",
                ]},
                {"h": "How a traditional pair is made", "bullets": [
                    "Leather: The Sahapedia article describes mojaris at Patodi in Rajasthan made from camel, goat, cow and buffalo leather, with a tougher buffalo-leather sole.",
                    "Two halves: The upper is embroidered by hand, often by women, while the leather cutting and stitching are done separately. A hand-embroidered pair can take days to make.",
                    "Embroidery: Thread work, beads and in some places mirrors or small decorations are used. Gold or silver thread is used for custom or special pieces.",
                    "Today: Modern pairs add rubber or cushioned soles and backless styles for comfort, but the leather-and-embroidery look is still the base.",
                ]},
                {"h": "What this means when you buy a pair", "bullets": [
                    "Expect a break-in. A shoe with no left or right and a firm leather upper needs a few short wears before it softens. See our jutti size and break-in guide.",
                    "Buy a size where the toe has a little room. Leather stretches a little but does not shrink back.",
                    "Heavy embroidery goes best with plain outfits, and plain juttis go with a printed or embroidered kurta set. Let one of the two be the star.",
                    "Read the description for the upper and sole material. Cushioned or rubber soles are easier for long walks than a thin leather sole.",
                    "Keep them dry. Leather and thread work do not like water, so store them in a cloth bag away from damp.",
                ]},
            ],
            "faq": [
                ("What is a jutti called in English?", "There is no single English word. It is usually described as traditional Indian flat shoes, or handmade leather slip-ons. Mojari and jutti are the common names in India."),
                ("Is a jutti the same as a mojari?", "They are very close. Jutti is the usual name in Punjab and mojari the usual name in Rajasthan and many other places. The shapes vary slightly, and shops often use the names loosely."),
                ("Why do juttis not have a left and right foot?", "Traditional juttis are made in one shape for both feet, and the leather moulds to your feet as you wear them. Some modern pairs are made with a left and right."),
                ("Can I wear juttis in winter?", "Yes. Wear them with thin socks if you can, or choose a closed-toe style. Check our winter footwear guide for ideas."),
            ],
        },
        "hi": {
            "title": "जूती और मोजड़ी का इतिहास: गाँव के हुनर से आज के फुटवियर तक",
            "label": "फ़ैशन इतिहास",
            "desc": "जूती, मोजड़ी और खुस्सा कहाँ से आए, पंजाब और राजस्थान के नाम में क्या फ़र्क है, इनमें दायाँ-बायाँ पैर क्यों नहीं होता, और खरीदते समय ये जानकारी कैसे काम आती है।",
            "card": "जूती, मोजड़ी, खुस्सा: एक ही जूते के कई नाम। इसकी कहानी और खरीदने के आसान टिप्स।",
            "intro": [
                "जूती उन गिने-चुने फुटवियर में से है जो कुर्ते, साड़ी, लहंगे और यहाँ तक कि जींस के साथ भी अच्छी लगती है। ये हाथ से बनने वाली सबसे पुरानी जूता-परंपराओं में से भी एक है जो आज भी बिकती है।",
                "इसकी शुरुआत की पक्की तारीख़ पर लिखने वाले एकमत नहीं हैं, इसलिए हम कोई तारीख़ नहीं दे रहे। जिस पर सब सहमत हैं वो इलाका, कारीगरी और बनाने का तरीका है, और बेहतर जोड़ी चुनने के लिए इतना काफ़ी है।",
            ],
            "sections": [
                {"h": "एक जूते के कई नाम", "paras": [
                    "पंजाब में (सीमा के दोनों तरफ़) इसे जूती कहते हैं। भारत में बाकी जगह इसे अक्सर मोजड़ी कहा जाता है, जो राजस्थान से जुड़ा नाम है, और पाकिस्तान में खुस्सा नाम चलता है। जोधपुर की मोजड़ी पर एक क्राफ़्ट लेख इन्हें अलग इलाकाई नामों वाला एक ही जूता मानता है, जबकि कुछ और लेखक स्टाइल के छोटे फ़र्क गिनाते हैं।",
                    "एक बात जो सभी स्रोतों में मिलती है: पारंपरिक जूते में अलग दायाँ और बायाँ नहीं होता। दोनों पैर का जूता एक ही कट में बनता है और पहनते-पहनते आपके पैर के अनुसार ढल जाता है।",
                ]},
                {"h": "रोज़ की ज़रूरत से सजावट तक", "paras": [
                    "सहपीडिया के एक लेख में जोधपुर की मोजड़ी को ग्रामीण राजस्थान की रोज़ की ज़रूरत बताया गया है, जिसे औरत-मर्द दोनों पहनते थे और जिसे मोची बनाते थे। उसी लेख के अनुसार मुग़ल दौर में सादी मोजड़ी बहुत सजावटी हो गई।",
                    "विकिपीडिया के अनुसार जूतियों पर सोने-चाँदी के धागे की कढ़ाई उपमहाद्वीप के राजसी ठाठ से प्रेरित है, और भारी कढ़ाई वाली तिल्ला जूती के लिए अमृतसर और पटियाला के नाम लिए गए हैं। एक और लोकप्रिय लेख में लिखा है कि राजा-रानियों के समय असली सोने-चाँदी के धागे इस्तेमाल होते थे, इसीलिए कढ़ाई वाली जूतियाँ आज भी त्योहारी लगती हैं।",
                ]},
                {"h": "पारंपरिक जोड़ी कैसे बनती है", "bullets": [
                    "चमड़ा: सहपीडिया लेख के अनुसार राजस्थान के पाटोदी में मोजड़ी ऊँट, बकरी, गाय और भैंस के चमड़े से बनती है, और तला भैंस के मज़बूत चमड़े का होता है।",
                    "दो हिस्से: ऊपरी हिस्से की कढ़ाई हाथ से होती है, अक्सर औरतें करती हैं, जबकि चमड़े की कटाई-सिलाई अलग से होती है। हाथ की कढ़ाई वाली एक जोड़ी बनने में कई दिन लग सकते हैं।",
                    "कढ़ाई: धागे का काम, मोती-मनके, और कुछ जगह शीशे या छोटी सजावट होती है। सोने या चाँदी का धागा खास या कस्टम ऑर्डर में लगता है।",
                    "आज: नई जोड़ियों में रबर या कुशन वाले तले और बिना एड़ी की पट्टी वाले स्टाइल मिलते हैं, पर चमड़े और कढ़ाई का लुक वही है।",
                ]},
                {"h": "खरीदते समय इसका क्या मतलब है", "bullets": [
                    "थोड़ा ढलने का समय दें। दायाँ-बायाँ अलग न होने वाली और सख़्त चमड़े की जूती को नरम होने में कुछ छोटे वियर लगते हैं। हमारी जूती साइज़ और ब्रेक-इन गाइड देखें।",
                    "ऐसा साइज़ लें जिसमें पंजे के पास थोड़ी जगह हो। चमड़ा थोड़ा खिंचता है पर वापस सिकुड़ता नहीं।",
                    "भारी कढ़ाई वाली जूती सादे कपड़ों पर जँचती है, और सादी जूती प्रिंटेड या कढ़ाई वाले कुर्ता सेट पर। दोनों में से एक को ही सितारा रखें।",
                    "डिस्क्रिप्शन में ऊपरी हिस्से और तले का मटेरियल पढ़ें। लंबे चलने के लिए कुशन या रबर का तला पतले चमड़े के तले से आसान रहता है।",
                    "इन्हें सूखा रखें। चमड़ा और धागे का काम पानी से खराब होते हैं, इसलिए कपड़े की थैली में नमी से दूर रखें।",
                ]},
            ],
            "faq": [
                ("जूती को अंग्रेज़ी में क्या कहते हैं?", "इसका कोई एक अंग्रेज़ी शब्द नहीं है। आमतौर पर इसे पारंपरिक भारतीय फ़्लैट जूते या हाथ से बने चमड़े के स्लिप-ऑन कहा जाता है। भारत में जूती और मोजड़ी नाम चलते हैं।"),
                ("क्या जूती और मोजड़ी एक ही चीज़ है?", "दोनों बहुत करीबी हैं। पंजाब में जूती और राजस्थान व कई और जगह मोजड़ी नाम ज़्यादा चलता है। आकार में थोड़ा फ़र्क हो सकता है, और दुकानें नाम ढीले-ढाले इस्तेमाल करती हैं।"),
                ("जूती में दायाँ-बायाँ पैर क्यों नहीं होता?", "पारंपरिक जूतियाँ दोनों पैरों के लिए एक ही आकार में बनती हैं, और चमड़ा पहनते हुए आपके पैर के अनुसार ढल जाता है। कुछ नई जोड़ियाँ दायाँ-बायाँ अलग भी बनती हैं।"),
                ("क्या सर्दी में जूती पहन सकते हैं?", "हाँ। हो सके तो पतले मोज़े के साथ पहनें, या बंद पंजे वाला स्टाइल चुनें। और आइडिया के लिए हमारी विंटर फुटवियर गाइड देखें।"),
            ],
        },
    },
    {
        "slug": "lohri-makar-sankranti-outfit-ideas",
        "date": "2026-12-20", "updated": "2026-12-27", "cat": "kurti", "photo": "u-kurta-sharara",
        "links": [("Phulkari dupattas", "फुलकारी दुपट्टे", "phulkari dupatta for women"),
                  ("Yellow kurta sets for Sankranti", "संक्रांति के लिए पीले कुर्ता सेट", "yellow kurta set for women"),
                  ("Warm jackets and shrugs for women", "महिलाओं के लिए गर्म जैकेट और श्रग", "jacket shrug for women winter")],
        "related": ["thermals-under-kurti-suit-saree", "woollen-kurti-buying-guide", "winter-co-ord-set-guide", "republic-day-26-january-outfit-ideas-women", "winter-footwear-with-ethnic-wear", "how-to-style-shawl-with-suit-saree"],
        "en": {
            "title": "Lohri and Makar Sankranti 2027 outfit ideas",
            "label": "Seasonal style",
            "desc": "What to wear for Lohri (14 Jan 2027) and Makar Sankranti (15 Jan 2027): warm suits with a phulkari dupatta for the bonfire and yellow kurta sets for kite flying.",
            "card": "Phulkari for the bonfire, yellow for the kites: warm festive looks for mid-January.",
            "intro": [
                "In 2027, Lohri falls on Thursday, 14 January, and Makar Sankranti on Friday, 15 January, according to the panchang sources we checked. The sun enters Makar rashi at about 9:14 PM on 14 January, after sunset, so most calendars mark Sankranti on the 15th. Some holiday lists still show 14 January, so check your local calendar.",
                "Thai Pongal also falls on 15 January, with Bhogi on the 14th, and in Gujarat Uttarayan is the kite-flying day of Sankranti. The weather is cold, the plans are outdoors, and the outfit still has to look festive. Here is what to wear for the bonfire night and for the kite day.",
            ],
            "sections": [
                {"h": "Lohri night: warm looks for the bonfire", "paras": [
                    "Lohri is an evening around a bonfire, with songs, dancing, and til, gajak, rewri and popcorn offered to the fire. You will be outside in the cold for hours, so warmth comes first and the dupatta has to stay in place.",
                ], "bullets": [
                    "Salwar suit with a phulkari dupatta: A plain suit in maroon, mustard, bottle green or black lets a bright phulkari dupatta stand out. Phulkari is the traditional embroidery of Punjab, so it suits Lohri well.",
                    "Patiala or sharara set: A short or mid-length kurta with a patiala salwar or a sharara is easy to dance bhangra or gidda in. Pick a thicker fabric, or wear thermals underneath.",
                    "Velvet or woollen kurta: A velvet kurta set or a woollen kurti looks festive and keeps you warm without a heavy coat on top.",
                    "A layer on top: A short jacket, a long shrug or a shawl over the suit. Keep the layer plain if the dupatta is busy.",
                    "Thermals under everything: A thin thermal top and leggings under the kurta make the biggest difference outdoors. Our thermals guide shows how to hide them under a suit or saree.",
                ]},
                {"h": "Staying safe around a bonfire", "bullets": [
                    "Phulkari and other long dupattas: Pin yours at the shoulder, or wear it like a stole and take it off before you go close to the fire.",
                    "Avoid long, loose, very light synthetic dupattas right next to the flames.",
                    "Keep a little distance from the fire, and keep children and loose fabric away from it.",
                    "Cotton and wool blends are a safer everyday choice than thin synthetic fabric near a flame, though no fabric is safe if it touches fire.",
                ]},
                {"h": "Makar Sankranti day: yellow and kite flying", "paras": [
                    "Sankranti is a daytime festival. In many homes it starts with a bath, til and jaggery sweets, khichdi and giving to others, and in Gujarat, Rajasthan and parts of north India the afternoon is for kite flying on the rooftop.",
                ], "bullets": [
                    "Yellow kurta set: Yellow and mustard are popular for Sankranti because they suit the sunny harvest mood. A cotton or cotton-silk kurta set with a green or pink dupatta works for the puja and the terrace.",
                    "Short kurta with straight pants or jeans: Easier than a long anarkali on stairs and on a crowded terrace.",
                    "A layer you can take off: Mornings are cold and the rooftop sun is warm by noon. A cardigan or a light jacket works better than one heavy coat.",
                    "Sun and hands: A cap, sunglasses and sunscreen help on the terrace. Wear close-fitting sleeves, and keep the dupatta tied back, because loose ends catch in the kite string.",
                ]},
                {"h": "Pongal, Uttarayan and other regional looks", "bullets": [
                    "Pongal (Tamil Nadu): Families cook pongal at home and decorate with kolam. A cotton or silk saree in yellow, green or red is a common choice, and girls often wear a pattu pavadai.",
                    "Uttarayan (Gujarat): The whole day is on the terrace, so bright kurtis with jeans or a flared skirt, a cap and comfortable chappals work best.",
                    "Maharashtra: Many women wear black for Sankranti. A reason often given is that black soaks up more of the winter sun's warmth. Newly married women often wear halwa jewellery made of sugar beads.",
                    "Magh Bihu (Assam): Celebrated around the same days. The mekhela chador is the traditional choice.",
                ]},
                {"h": "Feet, hands and jewellery", "bullets": [
                    "Footwear: Closed juttis with thin socks, or flat shoes, are better than heels by the bonfire and on a terrace.",
                    "Jewellery: Light jhumkas or studs are comfortable. Avoid long, dangling pieces that catch in a shawl or a kite string.",
                    "Hands: A pair of thin gloves for the bonfire night, and a woollen cap or scarf in a matching colour.",
                ]},
            ],
            "faq": [
                ("When is Lohri in 2027?", "Thursday, 14 January 2027, according to the panchang sources we checked. Makar Sankranti and Pongal follow on Friday, 15 January."),
                ("Why is Makar Sankranti on 15 January in 2027?", "The sun enters Makar rashi at about 9:14 PM on 14 January, after sunset, so most panchangs mark the festival the next day. Some holiday lists still show 14 January."),
                ("What should I wear to a Lohri bonfire?", "A warm salwar suit or kurta set with thermals underneath, a phulkari or plain dupatta pinned in place, closed juttis, and a shawl or jacket."),
                ("Which colour is worn on Makar Sankranti?", "Yellow is a popular choice in many parts of north India, and black is traditional in Maharashtra. There is no fixed rule, so wear any colour you like."),
                ("What should I wear for kite flying?", "A short kurta with straight pants or jeans, a light jacket, flat shoes, a cap, and a dupatta tied back so it does not catch in the string."),
                ("Can I wear a saree to a Lohri bonfire?", "Yes, but pin the pallu well and keep a safe distance from the fire. Wear a full-sleeve blouse and a shawl for warmth."),
            ],
        },
        "hi": {
            "title": "लोहड़ी और मकर संक्रांति 2027 के आउटफ़िट आइडिया",
            "label": "मौसमी स्टाइल",
            "desc": "लोहड़ी (14 जनवरी 2027) और मकर संक्रांति (15 जनवरी 2027) पर क्या पहनें: अलाव के लिए फुलकारी दुपट्टे वाले गर्म सूट और पतंगबाज़ी के लिए पीले कुर्ता सेट।",
            "card": "अलाव के लिए फुलकारी, पतंग के लिए पीला: जनवरी के बीच के गर्म त्योहारी लुक।",
            "intro": [
                "हमने जो पंचांग स्रोत देखे उनके अनुसार 2027 में लोहड़ी गुरुवार, 14 जनवरी को और मकर संक्रांति शुक्रवार, 15 जनवरी को है। सूर्य 14 जनवरी को रात लगभग 9:14 बजे, यानी सूर्यास्त के बाद, मकर राशि में आता है, इसलिए ज़्यादातर कैलेंडर संक्रांति 15 तारीख़ को मानते हैं। कुछ छुट्टियों की सूचियों में अब भी 14 जनवरी लिखा है, इसलिए अपना स्थानीय कैलेंडर देख लें।",
                "थाई पोंगल भी 15 जनवरी को है और भोगी 14 को, और गुजरात में उत्तरायण संक्रांति का पतंग वाला दिन है। मौसम ठंडा होता है, प्लान बाहर के होते हैं, और आउटफ़िट फिर भी त्योहारी दिखना चाहिए। यहाँ अलाव की रात और पतंग के दिन, दोनों के लिए आइडिया हैं।",
            ],
            "sections": [
                {"h": "लोहड़ी की रात: अलाव के लिए गर्म लुक", "paras": [
                    "लोहड़ी शाम को अलाव के चारों ओर मनाई जाती है, जिसमें गीत, नाच, और आग में तिल, गजक, रेवड़ी और पॉपकॉर्न चढ़ाए जाते हैं। आप घंटों ठंड में बाहर रहेंगी, इसलिए गर्माहट सबसे ज़रूरी है और दुपट्टा अपनी जगह टिका रहना चाहिए।",
                ], "bullets": [
                    "फुलकारी दुपट्टे के साथ सलवार सूट: मरून, सरसों, बोतल हरे या काले रंग का सादा सूट हो तो चमकीला फुलकारी दुपट्टा खूब उभरता है। फुलकारी पंजाब की पारंपरिक कढ़ाई है, इसलिए लोहड़ी पर बहुत जँचती है।",
                    "पटियाला या शरारा सेट: छोटी या बीच की लंबाई की कुर्ती के साथ पटियाला सलवार या शरारा पहनकर भांगड़ा या गिद्धा करना आसान रहता है। मोटा कपड़ा चुनें, या नीचे थर्मल पहनें।",
                    "वेलवेट या ऊनी कुर्ता: वेलवेट कुर्ता सेट या ऊनी कुर्ती त्योहारी भी लगती है और ऊपर भारी कोट के बिना गर्म भी रखती है।",
                    "ऊपर एक लेयर: सूट के ऊपर छोटी जैकेट, लंबा श्रग या शॉल। दुपट्टा भारी काम वाला हो तो लेयर सादी रखें।",
                    "सबसे नीचे थर्मल: कुर्ती के नीचे पतला थर्मल टॉप और लेगिंग बाहर सबसे ज़्यादा फ़र्क डालते हैं। सूट या साड़ी के नीचे थर्मल कैसे छिपाएँ, यह हमारी थर्मल गाइड में है।",
                ]},
                {"h": "अलाव के पास सुरक्षा", "bullets": [
                    "फुलकारी और दूसरे लंबे दुपट्टे: इसे कंधे पर पिन करें, या स्टोल की तरह ओढ़ें और आग के पास जाने से पहले उतार लें।",
                    "लपटों के ठीक पास लंबे, ढीले और बहुत हल्के सिंथेटिक दुपट्टे से बचें।",
                    "आग से थोड़ी दूरी रखें, और बच्चों और ढीले कपड़ों को उससे दूर रखें।",
                    "आग के पास पतले सिंथेटिक कपड़े की तुलना में कॉटन और ऊनी मिक्स रोज़ के लिए बेहतर चुनाव हैं, पर कोई भी कपड़ा आग छू जाए तो सुरक्षित नहीं होता।",
                ]},
                {"h": "मकर संक्रांति का दिन: पीला रंग और पतंगबाज़ी", "paras": [
                    "संक्रांति दिन का त्योहार है। कई घरों में यह स्नान, तिल-गुड़ की मिठाई, खिचड़ी और दान से शुरू होता है, और गुजरात, राजस्थान और उत्तर भारत के कई हिस्सों में दोपहर छत पर पतंग उड़ाने की होती है।",
                ], "bullets": [
                    "पीला कुर्ता सेट: संक्रांति पर पीला और सरसों रंग खूब पहना जाता है, क्योंकि ये धूप और फ़सल वाले माहौल से मेल खाते हैं। हरे या गुलाबी दुपट्टे के साथ कॉटन या कॉटन-सिल्क कुर्ता सेट पूजा और छत, दोनों के लिए ठीक है।",
                    "स्ट्रेट पैंट या जींस के साथ छोटी कुर्ती: सीढ़ियों पर और भीड़ वाली छत पर लंबे अनारकली से आसान रहती है।",
                    "उतारी जा सकने वाली लेयर: सुबह ठंड होती है और दोपहर तक छत की धूप तेज़ हो जाती है। एक भारी कोट की जगह कार्डिगन या हल्की जैकेट बेहतर है।",
                    "धूप और हाथ: छत पर टोपी, धूप का चश्मा और सनस्क्रीन काम आते हैं। कसी हुई आस्तीन पहनें और दुपट्टा पीछे बाँध लें, क्योंकि ढीले सिरे पतंग की डोर में फँसते हैं।",
                ]},
                {"h": "पोंगल, उत्तरायण और दूसरे इलाकों के लुक", "bullets": [
                    "पोंगल (तमिलनाडु): परिवार घर पर पोंगल पकाते हैं और कोलम बनाते हैं। पीली, हरी या लाल कॉटन या सिल्क साड़ी आम चुनाव है, और बच्चियाँ अक्सर पट्टु पावडई पहनती हैं।",
                    "उत्तरायण (गुजरात): पूरा दिन छत पर बीतता है, इसलिए जींस या घेरदार स्कर्ट के साथ चमकीली कुर्ती, टोपी और आरामदायक चप्पल सबसे अच्छे रहते हैं।",
                    "महाराष्ट्र: कई महिलाएँ संक्रांति पर काला पहनती हैं। अक्सर बताया जाने वाला कारण यह है कि काला रंग सर्दी की धूप की गर्मी ज़्यादा सोखता है। नई दुल्हनें अक्सर चीनी के दानों से बने हलवे के गहने पहनती हैं।",
                    "माघ बिहू (असम): लगभग इन्हीं दिनों मनाया जाता है। मेखेला चादर पारंपरिक पहनावा है।",
                ]},
                {"h": "पैर, हाथ और ज्वेलरी", "bullets": [
                    "फुटवियर: अलाव के पास और छत पर हील से बेहतर है पतले मोज़े के साथ बंद जूती या फ्लैट जूते।",
                    "ज्वेलरी: हल्के झुमके या स्टड आरामदायक रहते हैं। लंबे लटकने वाले पीस से बचें, वो शॉल या पतंग की डोर में अटकते हैं।",
                    "हाथ: अलाव की रात के लिए पतले दस्ताने, और मैचिंग रंग की ऊनी टोपी या स्कार्फ़।",
                ]},
            ],
            "faq": [
                ("2027 में लोहड़ी कब है?", "हमने जो पंचांग स्रोत देखे उनके अनुसार गुरुवार, 14 जनवरी 2027 को। मकर संक्रांति और पोंगल उसके अगले दिन, शुक्रवार 15 जनवरी को हैं।"),
                ("2027 में मकर संक्रांति 15 जनवरी को क्यों है?", "सूर्य 14 जनवरी को रात लगभग 9:14 बजे, सूर्यास्त के बाद, मकर राशि में आता है, इसलिए ज़्यादातर पंचांग त्योहार अगले दिन मानते हैं। कुछ छुट्टियों की सूचियों में अब भी 14 जनवरी है।"),
                ("लोहड़ी के अलाव पर क्या पहनें?", "नीचे थर्मल के साथ गर्म सलवार सूट या कुर्ता सेट, पिन किया हुआ फुलकारी या सादा दुपट्टा, बंद जूती, और शॉल या जैकेट।"),
                ("मकर संक्रांति पर कौन-सा रंग पहनते हैं?", "उत्तर भारत के कई हिस्सों में पीला खूब पहना जाता है, और महाराष्ट्र में काला पारंपरिक है। कोई तय नियम नहीं है, इसलिए अपना पसंदीदा रंग पहनें।"),
                ("पतंग उड़ाने के लिए क्या पहनें?", "स्ट्रेट पैंट या जींस के साथ छोटी कुर्ती, हल्की जैकेट, फ्लैट जूते, टोपी, और पीछे बँधा दुपट्टा, ताकि वो डोर में न फँसे।"),
                ("क्या लोहड़ी के अलाव पर साड़ी पहन सकते हैं?", "हाँ, पर पल्लू अच्छे से पिन करें और आग से सुरक्षित दूरी रखें। गर्माहट के लिए फुल-स्लीव ब्लाउज़ और शॉल लें।"),
            ],
        },
    },
    {
        "slug": "jhumka-history-ancient-to-modern",
        "date": "2026-12-21", "cat": "jhumka", "photo": "g-goldjhumka",
        "links": [("Gold-tone jhumkas", "गोल्ड-टोन झुमके", "gold plated jhumka earrings for women"),
                  ("Stud-and-jhumka (karnaphool style)", "कर्णफूल स्टाइल झुमके", "karnaphool jhumka earrings"),
                  ("Ear chains for heavy jhumkas", "भारी झुमकों के लिए ईयर चेन", "ear chain support for heavy earrings")],
        "related": ["wear-heavy-earrings-comfortably", "jhumka-without-piercing", "jewellery-according-to-neckline"],
        "en": {
            "title": "History of the jhumka: the bell earring from old gold to today",
            "label": "Fashion history",
            "desc": "What museum pieces tell us about Indian earrings and the jhumka, what karnaphool jhumka means, how heavy pairs were held up, and how to pick a pair today.",
            "card": "Bell drops, ear flowers and hair chains: the story behind the jhumka.",
            "intro": [
                "A jhumka is easy to recognise: a small dome or bell that swings below the ear. It goes with a silk saree, a plain kurta and even a shirt, which is why it never really leaves the jewellery box.",
                "You will find many confident origin stories online, and they do not agree with each other. So we stick to what museum records show, and leave the uncertain dates out.",
            ],
            "sections": [
                {"h": "Earrings in India are very old", "paras": [
                    "The Metropolitan Museum of Art in New York holds gold ear ornaments from Andhra Pradesh, made in the Satavahana period, around the 1st century BCE to the 1st century CE. The museum notes that both men and women wore earrings from childhood, and that heavy pieces stretched the earlobes.",
                    "These are not jhumkas. They are shaped like curling tendrils. But they show how long ago Indian goldsmiths were already doing fine work for the ear, using sheet gold, wire and tiny gold granules.",
                ]},
                {"h": "The bell shape gets its name", "paras": [
                    "The Met also has gold bell-shaped pieces from northern India, dated to the 18th and 19th centuries, and says this bell form is known as jhumka. Small beads hang from the rim, and the museum says they would have made a soft sound as the wearer moved.",
                    "Another familiar name is karnaphool or karanphul jhumka. Karnaphool means a flower for the ear: a floral stud on top with a bell hanging below. The Royal Collection in Britain has a mid 19th century pair in gold with diamonds, rubies, emeralds and pearls, which it links to Odisha.",
                ]},
                {"h": "How heavy pieces were held up", "bullets": [
                    "A 19th century head ornament at the Met has flower-and-bell jhumkas hanging beside the ears from a piece fixed at the top of the head.",
                    "A heavy pair of earrings from Varanasi at the V&A museum, not bell-shaped, has strands of seed pearls and beads that were fastened to the hair to share the weight.",
                    "Today's ear chains and hair-hook supports work on the same simple idea: the lobe should not carry everything.",
                ]},
                {"h": "What this means when you buy a pair", "bullets": [
                    "Check the weight and size in the listing. A wide dome looks grand in photos but may feel heavy after an hour.",
                    "Stud-and-jhumka designs frame the ear well. If your face is small, pick a smaller stud and bell.",
                    "Gold-tone pairs suit silk and festive wear. Oxidised silver-look pairs suit cotton kurtas and daily outfits.",
                    "Look at the back. A broad, firm back or push-back support helps a heavy earring sit upright.",
                    "Most budget pairs are imitation jewellery. Keep them dry, apply perfume before you wear them, and store them separately.",
                ]},
            ],
            "faq": [
                ("Is the jhumka thousands of years old?", "Earrings in India certainly are. For the bell-shaped jhumka itself, online origin stories disagree, so we do not give a start date."),
                ("What is a karnaphool jhumka?", "It is usually a flower-shaped stud with a bell-shaped drop below. Sellers use the name loosely, so check the photo and the measurements."),
                ("How do I wear heavy jhumkas for a long function?", "Use ear chains or ear support patches, choose a firm back, and take the pair off for short breaks."),
            ],
        },
        "hi": {
            "title": "झुमके का इतिहास: पुराने सोने के गहनों से आज के झुमके तक",
            "label": "फ़ैशन इतिहास",
            "desc": "भारतीय कान के गहनों और झुमके के बारे में संग्रहालय क्या बताते हैं, कर्णफूल झुमका क्या है, भारी जोड़ी कैसे संभाली जाती थी और आज कैसे चुनें।",
            "card": "घंटी जैसा झुमका, कर्णफूल और बालों वाली लड़ियाँ: झुमके की कहानी।",
            "intro": [
                "झुमका पहचानना आसान है: कान के नीचे झूलता एक छोटा गुंबद या घंटी। यह सिल्क साड़ी, सादे कुर्ते और शर्ट तक के साथ जँचता है, इसलिए गहनों के डिब्बे से कभी बाहर नहीं होता।",
                "इंटरनेट पर इसकी शुरुआत की कई कहानियाँ पूरे भरोसे से लिखी मिलती हैं, पर वे आपस में मेल नहीं खातीं। इसलिए हम संग्रहालयों के रिकॉर्ड पर टिके रहेंगे और अनिश्चित तारीख़ें छोड़ देंगे।",
            ],
            "sections": [
                {"h": "भारत में कान के गहने बहुत पुराने हैं", "paras": [
                    "न्यूयॉर्क के मेट्रोपॉलिटन म्यूज़ियम में आंध्र प्रदेश के सोने के कर्ण-आभूषण रखे हैं, जो सातवाहन काल के हैं, लगभग ईसा पूर्व पहली सदी से ईस्वी पहली सदी तक। म्यूज़ियम के अनुसार औरत-मर्द दोनों बचपन से कान में गहने पहनते थे और भारी गहनों से कान की लौ खिंच जाती थी।",
                    "ये झुमके नहीं हैं, इनका आकार घूमती हुई बेल जैसा है। पर इनसे पता चलता है कि भारतीय सुनार कितने पहले से सोने की पतरी, तार और बारीक दानों से कान के लिए महीन काम कर रहे थे।",
                ]},
                {"h": "घंटी वाला आकार और उसका नाम", "paras": [
                    "मेट में उत्तर भारत के 18वीं-19वीं सदी के घंटी जैसे सोने के गहने भी हैं, और म्यूज़ियम बताता है कि इस घंटी वाले आकार को झुमका कहते हैं। किनारे पर छोटे मोती-दाने लटकते हैं, जो पहनने वाले के चलने पर हल्की आवाज़ करते होंगे।",
                    "एक और जाना-पहचाना नाम है कर्णफूल झुमका। कर्णफूल यानी कान का फूल: ऊपर फूल जैसा स्टड और नीचे लटकती घंटी। ब्रिटेन के रॉयल कलेक्शन में 19वीं सदी के मध्य की सोने, हीरे, माणिक, पन्ने और मोती वाली एक जोड़ी है, जिसका संबंध ओडिशा से बताया गया है।",
                ]},
                {"h": "भारी गहनों का वज़न कैसे संभलता था", "bullets": [
                    "मेट के 19वीं सदी के एक शिरोभूषण में सिर के ऊपर टिकने वाले गहने से कानों के पास फूल और घंटी वाले झुमके लटकते हैं।",
                    "वी एंड ए म्यूज़ियम की वाराणसी की एक भारी जोड़ी (जो घंटी के आकार की नहीं है) में मोती और मनकों की लड़ियाँ हैं, जिन्हें वज़न बाँटने के लिए बालों में अटकाया जाता था।",
                    "आज की ईयर चेन और बालों में लगने वाले सपोर्ट इसी सीधी सोच पर चलते हैं: पूरा वज़न सिर्फ़ कान की लौ पर न पड़े।",
                ]},
                {"h": "खरीदते समय ये कैसे काम आए", "bullets": [
                    "लिस्टिंग में वज़न और नाप देखें। चौड़ा गुंबद फ़ोटो में शानदार लगता है, पर घंटे भर बाद भारी लग सकता है।",
                    "स्टड के साथ झुमका कान को अच्छे से सजाता है। चेहरा छोटा हो तो छोटा स्टड और छोटी घंटी चुनें।",
                    "गोल्ड-टोन जोड़ी सिल्क और त्योहारी कपड़ों पर जँचती है, और ऑक्सिडाइज़्ड जोड़ी सूती कुर्तों और रोज़ के पहनावे पर।",
                    "पीछे का हिस्सा देखें। चौड़ा, मज़बूत बैक भारी झुमके को सीधा रखने में मदद करता है।",
                    "ज़्यादातर बजट जोड़ियाँ आर्टिफ़िशियल ज्वेलरी होती हैं। इन्हें सूखा रखें, परफ़्यूम पहनने से पहले लगाएँ और अलग-अलग रखें।",
                ]},
            ],
            "faq": [
                ("क्या झुमका हज़ारों साल पुराना है?", "भारत में कान के गहने ज़रूर बहुत पुराने हैं। घंटी वाले झुमके की शुरुआत पर कहानियाँ अलग-अलग हैं, इसलिए हम कोई तारीख़ नहीं बताते।"),
                ("कर्णफूल झुमका क्या होता है?", "आमतौर पर फूल जैसा स्टड और उसके नीचे घंटी वाला लटकन। दुकानदार यह नाम ढीले ढंग से लगाते हैं, इसलिए फ़ोटो और नाप ज़रूर देखें।"),
                ("लंबे फंक्शन में भारी झुमके कैसे पहनें?", "ईयर चेन या ईयर सपोर्ट पैच लगाएँ, मज़बूत बैक वाली जोड़ी चुनें और बीच-बीच में थोड़ी देर के लिए उतार दें।"),
            ],
        },
    },
    {
        "slug": "thermals-under-kurti-suit-saree",
        "date": "2026-12-21", "cat": "kurti", "photo": "u-plaid-scarf",
        "links": [("Thermal tops for women", "महिलाओं के थर्मल टॉप", "women thermal top full sleeve"),
                  ("Thermal leggings for women", "थर्मल लेगिंग", "women thermal leggings bottom wear"),
                  ("Low-neck thermal inners", "गहरे गले वाले थर्मल इनर", "women scoop neck thermal inner")],
        "related": ["winter-office-outfit-layering-women", "woollen-kurti-buying-guide", "warm-saree-winter-wedding"],
        "en": {
            "title": "Thermals under kurtis, suits and sarees, without them showing",
            "label": "Winter guide",
            "desc": "How to choose thermal inners for kurtis, salwar suits and sarees: neckline, sleeve length, colour, fit and fabric, plus how to wash them so they keep their shape.",
            "card": "Pick the right neckline, sleeve and colour so your thermal stays hidden.",
            "intro": [
                "A good thermal lets you wear your usual kurti or saree on a cold day without piling on three sweaters. The trouble starts when the neckline peeps out, the sleeve shows at the wrist or the whole outfit feels tight.",
                "Most of this can be solved before you order, if you match the inner to the clothes you actually wear.",
            ],
            "sections": [
                {"h": "Match the inner to your outfit", "bullets": [
                    "Round or boat-neck kurti: A regular crew-neck thermal is usually fine. Check that it sits below the kurti's neckline.",
                    "V-neck or deep neck: Choose a low scoop or V-neck inner, one step deeper than the kurti.",
                    "Three-quarter sleeves: Pick a matching three-quarter inner, or be ready for the cuff to show.",
                    "Churidar, pants or palazzo: Slim thermal leggings work under loose bottoms. Under a fitted churidar, try them together first.",
                    "Saree: A thermal can replace or sit under the blouse only if neckline and sleeves stay hidden. Thermal leggings can go under the petticoat.",
                ]},
                {"h": "Fabric, colour and fit", "bullets": [
                    "Fit: Close to the body but not tight. Folds and bunching show through thin kurtis.",
                    "Colour: Under light colours, a shade close to your skin usually shows less than bright white. Dark inners suit dark outfits.",
                    "Fabric: Read the fibre content. Cotton blends feel familiar on skin, wool blends are warmer but can itch some people, and synthetic blends dry faster.",
                    "Thickness: A thin inner plus a shawl or jacket is easier to adjust than one very thick layer.",
                ]},
                {"h": "Comfort and care", "paras": [
                    "Indoors, a warm room can make a thermal feel too much. Keep the outer layer removable, such as a shrug, shawl or jacket, so you can cool down without changing.",
                    "Follow the care label. In general, a gentle wash, mild soap, no hard wringing and drying away from harsh heat help an inner keep its stretch. Dry it fully before folding it away.",
                ]},
            ],
            "faq": [
                ("Which thermal is best under a kurti?", "A thin, close-fitting one with a neckline and sleeves shorter or lower than the kurti's, so it stays hidden."),
                ("Can thermals be worn all day?", "Many people do. If you feel itchy, sweaty or tight, switch to a softer or lighter fabric."),
                ("What size should I buy?", "Use the brand's size chart with your bust, waist and hip measurements. Do not size up too much, or the folds will show."),
            ],
        },
        "hi": {
            "title": "कुर्ती, सूट और साड़ी के नीचे थर्मल: गर्म रहें, दिखे भी नहीं",
            "label": "विंटर गाइड",
            "desc": "कुर्ती, सलवार सूट और साड़ी के लिए थर्मल इनर कैसे चुनें: गला, आस्तीन, रंग, फ़िटिंग और कपड़ा, साथ में धोने का सही तरीका।",
            "card": "सही गला, आस्तीन और रंग चुनें ताकि थर्मल छिपा रहे।",
            "intro": [
                "अच्छा थर्मल हो तो ठंड के दिन भी तीन स्वेटर लादे बिना अपनी रोज़ की कुर्ती या साड़ी पहन सकती हैं। दिक्कत तब होती है जब गला झाँकने लगे, कलाई पर आस्तीन दिखे या पूरा आउटफ़िट कसा लगे।",
                "अगर इनर को अपने असली कपड़ों के हिसाब से चुनें, तो ज़्यादातर परेशानी ऑर्डर से पहले ही सुलझ जाती है।",
            ],
            "sections": [
                {"h": "आउटफ़िट के हिसाब से इनर", "bullets": [
                    "गोल या बोट नेक कुर्ती: साधारण क्रू-नेक थर्मल आमतौर पर चल जाता है। बस वह कुर्ती के गले से नीचे रहे।",
                    "वी-नेक या गहरा गला: कुर्ती से थोड़ा और गहरा स्कूप या वी-नेक इनर लें।",
                    "थ्री-फ़ोर्थ आस्तीन: इनर भी थ्री-फ़ोर्थ लें, वरना कफ़ दिखेगा।",
                    "चूड़ीदार, पैंट या पलाज़ो: ढीले बॉटम के नीचे पतली थर्मल लेगिंग आराम से आ जाती है। फ़िट चूड़ीदार के साथ पहले पहनकर देखें।",
                    "साड़ी: थर्मल ब्लाउज़ की जगह या उसके नीचे तभी पहनें जब गला और आस्तीन ठीक से छिपें। पेटीकोट के नीचे थर्मल लेगिंग पहन सकती हैं।",
                ]},
                {"h": "कपड़ा, रंग और फ़िटिंग", "bullets": [
                    "फ़िटिंग: बदन से सटा हो पर कसा न हो। पतली कुर्ती में सिलवटें दिख जाती हैं।",
                    "रंग: हल्के कपड़ों के नीचे चमकीले सफ़ेद से ज़्यादा स्किन के करीब वाला शेड छिपता है। गहरे कपड़ों के साथ गहरा इनर रखें।",
                    "कपड़ा: फ़ाइबर पढ़ें। कॉटन मिक्स त्वचा पर सहज लगता है, ऊनी मिक्स ज़्यादा गर्म होता है पर कुछ लोगों को चुभ सकता है, और सिंथेटिक मिक्स जल्दी सूखता है।",
                    "मोटाई: बहुत मोटी एक परत से बेहतर है पतला इनर और ऊपर शॉल या जैकेट।",
                ]},
                {"h": "आराम और देखभाल", "paras": [
                    "घर या ऑफ़िस के गर्म कमरे में थर्मल ज़्यादा लग सकता है। ऊपर की परत ऐसी रखें जो उतर सके, जैसे श्रग, शॉल या जैकेट।",
                    "केयर लेबल मानें। आमतौर पर हल्के हाथ से धोना, माइल्ड साबुन, ज़ोर से न निचोड़ना और तेज़ गर्मी से दूर सुखाना इनर का खिंचाव बनाए रखता है। पूरी तरह सूखने पर ही तह करके रखें।",
                ]},
            ],
            "faq": [
                ("कुर्ती के नीचे कौन-सा थर्मल सबसे अच्छा है?", "पतला और फ़िट, जिसका गला कुर्ती से गहरा और आस्तीन कुर्ती से लंबी न हो, ताकि वह छिपा रहे।"),
                ("क्या थर्मल पूरा दिन पहन सकते हैं?", "बहुत लोग पहनते हैं। अगर खुजली, पसीना या कसाव लगे तो नरम या हल्का कपड़ा चुनें।"),
                ("कौन-सा साइज़ लें?", "ब्रांड के साइज़ चार्ट से अपनी बस्ट, कमर और हिप का नाप मिलाएँ। बहुत बड़ा साइज़ न लें, वरना सिलवटें दिखेंगी।"),
            ],
        },
    },
    {
        "slug": "dupatta-history-ancient-to-modern",
        "date": "2026-12-22", "cat": "kurti", "photo": "dupatta-palace",
        "photo_note": "illustrative", "og": "photos/dupatta-palace-og.jpg",
        "body_photos": [{"photo": "dupatta-table", "after": 1,
                         "alt": {"en": "Folded Banarasi zari and phulkari dupattas on a carved wooden table",
                                 "hi": "नक्काशीदार लकड़ी की मेज़ पर तह किए हुए बनारसी ज़री और फुलकारी दुपट्टे"}}],
        "links": [("Phulkari dupattas for women", "फुलकारी दुपट्टा", "phulkari dupatta for women"),
                  ("Bandhani dupattas for women", "बांधनी दुपट्टा", "bandhani dupatta for women"),
                  ("Dupattas to pair with a kurta set", "कुर्ता सेट के साथ दुपट्टा", "dupatta for women kurta set")],
        "related": ["saree-history-ancient-to-modern", "plain-kurta-set-four-ways", "lehenga-history-ancient-to-modern"],
        "en": {
            "title": "History of the dupatta: from shoulder cloth to style piece",
            "photo_alt": "Woman in a maroon zari dupatta in a carved sandstone palace courtyard",
            "label": "Fashion history",
            "desc": "Where the dupatta, chunni and odhni come from, what phulkari and bandhani add, how it is worn, and what this means when you pick one for your outfit.",
            "card": "Dupatta, chunni, odhni: a short history and how to choose one that lifts your outfit.",
            "intro": [
                "A plain kurta set can look finished or unfinished depending on one piece of cloth: the dupatta. It is one of the most worn garments in India, and one of the least explained.",
                "Historians do not agree on a single start date or place, so we leave out exact years. What the sources do agree on is the likely ancestry, the regional names and the crafts, and that is enough to help you choose better.",
            ],
            "sections": [
                {"h": "Where the word and the garment come from", "paras": [
                    "Wikipedia explains the word as coming from Sanskrit du (two) and patta (a strip of cloth), a shawl of doubled cloth. It says the dupatta is believed to have developed from the ancient uttariya, an upper cloth mentioned in Sanskrit and Pali literature, though the exact period is unknown. A fashion retailer's blog instead links it to long scarves seen on Indus Valley sculptures. These two accounts do not match, so treat the origin as open.",
                    "The same Wikipedia page says fine, almost see-through muslin dupattas suggest the garment existed in South Asia before the Mughals, and that men also wore dupattas, for example in 18th-century Mughal courts.",
                ]},
                {"h": "Many names, many ways to wear it", "paras": [
                    "Depending on region and language it is called dupatta, chunni, chunari or odhni. Odhni is the usual word in Rajasthan and Gujarat, where it goes with the ghagra choli, while the chunni is common with the Punjabi suit.",
                    "It has been worn over one shoulder, draped across the chest in a U or V, tucked at the waist over a skirt, or pulled over the head. A head and face covering is called a ghoonghat, and new brides traditionally wore one. Sikh women, Wikipedia notes, traditionally wore the chunni in place of a turban.",
                ]},
                {"h": "Two crafts you will see on dupattas", "bullets": [
                    "Phulkari (Punjab): the name means flower work. The Philadelphia Museum of Art describes it as embroidery on handspun, handwoven cotton called khaddar, using silk thread and mainly the darning stitch (straight stitches in parallel rows). Its pieces were shawls, veils and other cloths, and it was part of a dowry. Bagh is the dense, geometric style that covers the whole cloth.",
                    "Bandhani (Gujarat and Rajasthan): cloth is pinched into tiny points, tied with thread and then dyed, so the tied spots stay as dots. The AIACA craft note and Wikipedia agree on this method and the two states. Sources give different early dates for it, so we do not quote one.",
                    "Other weaves and crafts: Banarasi zari brocade and chikankari from Lucknow also appear on dupattas. The fabric can be cotton, silk, chiffon, georgette or organza.",
                ]},
                {"h": "What this means when you pick a dupatta", "bullets": [
                    "Plain outfit, rich dupatta. A solid kurta set with a phulkari, bandhani or zari dupatta looks complete without extra jewellery.",
                    "Printed or embroidered outfit, plain dupatta. Pick a solid in one colour from the outfit so the two do not compete.",
                    "Check the fabric. Chiffon and georgette drape softly but slip and snag easily. Cotton stays in place and suits long days. Heavier silk or brocade suits weddings.",
                    "Look at the size. A dupatta around two to two and a half metres long is easy to drape for daily wear. Longer ones suit cape or double-dupatta styles. Check the listed length.",
                    "Care: bandhani and phulkari often have colours that can bleed in the first wash, so wash separately in cold water or dry clean if the label says so.",
                    "Style it your way. A dupatta can also be belted at the waist, worn as a cape, or used as a scarf over a western top.",
                ]},
            ],
            "faq": [
                ("Are dupatta, chunni and odhni the same thing?", "Yes, they are regional names for the same kind of cloth. Dupatta and chunni are common in the north, odhni in Rajasthan and Gujarat."),
                ("What is the difference between phulkari and bandhani?", "Phulkari is embroidery stitched on cloth, mainly from Punjab. Bandhani is tie-and-dye, mainly from Gujarat and Rajasthan, where the pattern comes from tying the cloth before dyeing."),
                ("How do I stop a slippery dupatta from falling?", "Pin it at the shoulder with a small pin under a fold, or choose cotton or a slightly crisp fabric that grips the outfit."),
            ],
        },
        "hi": {
            "title": "दुपट्टे का इतिहास: प्राचीन कंधे के कपड़े से आज के स्टाइल पीस तक",
            "photo_alt": "नक्काशीदार बलुआ पत्थर के महल के आँगन में मैरून ज़री दुपट्टा ओढ़े एक महिला",
            "label": "फ़ैशन इतिहास",
            "desc": "दुपट्टा, चुन्नी और ओढ़नी कहाँ से आए, फुलकारी और बांधनी इसमें क्या जोड़ते हैं, इसे कैसे ओढ़ा जाता है, और अपने आउटफ़िट के लिए चुनते समय ये जानकारी कैसे काम आती है।",
            "card": "दुपट्टा, चुन्नी, ओढ़नी: छोटा-सा इतिहास और अपने आउटफ़िट के लिए सही दुपट्टा चुनने के टिप्स।",
            "intro": [
                "एक सादा कुर्ता सेट पूरा लगेगा या अधूरा, ये अक्सर एक ही कपड़े पर टिका होता है: दुपट्टा। ये भारत में सबसे ज़्यादा पहने जाने वाले कपड़ों में से है, फिर भी इसके बारे में कम ही बताया जाता है।",
                "इतिहासकार किसी एक शुरुआती तारीख़ या जगह पर एकमत नहीं हैं, इसलिए हम कोई साल नहीं लिख रहे। जिस पर स्रोत सहमत हैं, यानी संभावित पुरखे, इलाकाई नाम और कारीगरी, वो बेहतर चुनाव के लिए काफ़ी है।",
            ],
            "sections": [
                {"h": "शब्द और पहनावा कहाँ से आया", "paras": [
                    "विकिपीडिया के अनुसार शब्द संस्कृत के 'दु' (दो) और 'पट्ट' (कपड़े की पट्टी) से बना है, यानी दोहरे कपड़े की शॉल। उसी में लिखा है कि माना जाता है दुपट्टा प्राचीन उत्तरीय से विकसित हुआ, जिसका ज़िक्र संस्कृत और पाली साहित्य में मिलता है, हालाँकि सही समय पता नहीं। एक फ़ैशन रिटेलर के ब्लॉग में इसे सिंधु घाटी की मूर्तियों में दिखने वाले लंबे स्कार्फ़ से जोड़ा गया है। दोनों बातें मेल नहीं खातीं, इसलिए शुरुआत को खुला सवाल ही समझें।",
                    "उसी पेज पर ये भी है कि बहुत बारीक, लगभग पारदर्शी मलमल के दुपट्टे बताते हैं कि ये पहनावा मुग़लों से पहले भी दक्षिण एशिया में था, और पुरुष भी दुपट्टे ओढ़ते थे, जैसे 18वीं सदी के मुग़ल दरबारों में।",
                ]},
                {"h": "कई नाम, पहनने के कई तरीके", "paras": [
                    "इलाके और भाषा के हिसाब से इसे दुपट्टा, चुन्नी, चुनरी या ओढ़नी कहते हैं। राजस्थान और गुजरात में ओढ़नी चलता है, जो घाघरा चोली के साथ पहनी जाती है, जबकि चुन्नी पंजाबी सूट के साथ आम है।",
                    "इसे एक कंधे पर, छाती पर U या V आकार में, कमर पर स्कर्ट में खोंसकर या सिर पर ओढ़कर पहना जाता रहा है। सिर और चेहरा ढकने को घूँघट कहते हैं, और नई दुल्हनें पारंपरिक रूप से घूँघट रखती थीं। विकिपीडिया के अनुसार सिख महिलाएँ परंपरागत रूप से पगड़ी की जगह चुन्नी ओढ़ती थीं।",
                ]},
                {"h": "दुपट्टों पर दिखने वाली दो कारीगरियाँ", "bullets": [
                    "फुलकारी (पंजाब): नाम का मतलब है फूलों का काम। फ़िलाडेल्फ़िया म्यूज़ियम ऑफ़ आर्ट के अनुसार ये हाथ से काते-बुने मोटे सूती कपड़े खद्दर पर रेशमी धागे से, ज़्यादातर डार्निंग स्टिच (समानांतर सीधे टाँके) में की जाती है। इससे शॉल, घूँघट वाले कपड़े और दूसरे कपड़े बनते थे, और ये दहेज का हिस्सा भी होती थी। बाग़ वो घना, ज्यामितीय स्टाइल है जो पूरे कपड़े को ढक देता है।",
                    "बांधनी (गुजरात और राजस्थान): कपड़े को छोटे-छोटे बिंदुओं में चुटकी से पकड़कर धागे से बाँधा जाता है और फिर रंगा जाता है, जिससे बँधी जगह पर बिंदु बन जाते हैं। AIACA के क्राफ़्ट नोट और विकिपीडिया इस तरीके और इन दो राज्यों पर सहमत हैं। शुरुआती तारीख़ें अलग-अलग स्रोतों में अलग हैं, इसलिए हम कोई तारीख़ नहीं लिख रहे।",
                    "दूसरी कारीगरी: बनारसी ज़री ब्रोकेड और लखनऊ की चिकनकारी भी दुपट्टों पर मिलती है। कपड़ा सूती, रेशम, शिफ़ॉन, जॉर्जेट या ऑर्गेंज़ा हो सकता है।",
                ]},
                {"h": "दुपट्टा चुनते समय इसका मतलब", "bullets": [
                    "सादा आउटफ़िट, भरा हुआ दुपट्टा। सादे कुर्ता सेट के साथ फुलकारी, बांधनी या ज़री का दुपट्टा अलग से ज़्यादा गहनों के बिना भी पूरा लुक दे देता है।",
                    "प्रिंटेड या कढ़ाई वाला आउटफ़िट, सादा दुपट्टा। आउटफ़िट के किसी एक रंग का सॉलिड चुनें ताकि दोनों आपस में न टकराएँ।",
                    "कपड़ा देखें। शिफ़ॉन और जॉर्जेट नरम गिरते हैं पर फिसलते और फँसते भी हैं। सूती टिका रहता है और पूरे दिन के लिए अच्छा है। भारी सिल्क या ब्रोकेड शादी के लिए ठीक है।",
                    "लंबाई देखें। रोज़ के लिए करीब दो से ढाई मीटर का दुपट्टा आसानी से सँभलता है। केप या डबल दुपट्टा स्टाइल के लिए लंबा चाहिए। लिस्टिंग में लंबाई ज़रूर पढ़ें।",
                    "देखभाल: बांधनी और फुलकारी में पहली धुलाई में रंग छूट सकता है, इसलिए अलग से ठंडे पानी में धोएँ, या लेबल कहे तो ड्राई क्लीन कराएँ।",
                    "अपने तरीके से स्टाइल करें। दुपट्टे को कमर पर बेल्ट की तरह, केप की तरह या वेस्टर्न टॉप के ऊपर स्कार्फ़ की तरह भी पहन सकते हैं।",
                ]},
            ],
            "faq": [
                ("क्या दुपट्टा, चुन्नी और ओढ़नी एक ही चीज़ हैं?", "हाँ, ये एक ही तरह के कपड़े के इलाकाई नाम हैं। उत्तर में दुपट्टा और चुन्नी आम हैं, राजस्थान और गुजरात में ओढ़नी।"),
                ("फुलकारी और बांधनी में क्या फ़र्क है?", "फुलकारी कपड़े पर की गई कढ़ाई है, मुख्य रूप से पंजाब की। बांधनी रंगाई की कला है, मुख्य रूप से गुजरात और राजस्थान की, जिसमें रंगने से पहले कपड़ा बाँधकर डिज़ाइन बनता है।"),
                ("फिसलने वाला दुपट्टा गिरे नहीं, इसके लिए क्या करें?", "कंधे पर तह के नीचे छोटी पिन लगा लें, या सूती या थोड़ा कड़क कपड़ा चुनें जो आउटफ़िट पर टिका रहे।"),
            ],
        },
    },
    {
        "slug": "pack-outfits-wedding-trip-winter",
        "date": "2026-12-22", "cat": "bag", "photo": "g-wedding",
        "links": [("Travel pouches and organisers", "ट्रैवल पाउच और ऑर्गेनाइज़र", "travel organiser pouch set for women"),
                  ("Shawls for winter weddings", "शादी के लिए शॉल", "shawl for women winter"),
                  ("Juttis to wear with ethnic outfits", "एथनिक आउटफ़िट के साथ जूती", "jutti for women ethnic wear")],
        "related": ["warm-saree-winter-wedding", "wedding-guest-lehenga-saree-anarkali", "winter-footwear-with-ethnic-wear", "kids-ethnic-wear-wedding-diwali-republic-day"],
        "en": {
            "title": "How to pack for a winter wedding trip without crushed clothes",
            "label": "Style notes",
            "desc": "A packing plan for a two to four day winter wedding trip: outfits per function, layers, shoes, jewellery, and keeping sarees and lehengas crease-free.",
            "card": "Outfits for 3 functions in one bag: a packing plan with layers, shoes and jewellery.",
            "intro": [
                "In wedding season many of us travel for a few days to another city, with three or four functions and one bag. The usual result is too many outfits, not enough warm layers and creases on the one thing you wanted to wear.",
                "This plan works backwards from the functions, so every item in the bag has a job. Adjust it to your own trip.",
            ],
            "sections": [
                {"h": "Start with a function list", "bullets": [
                    "Write each function (for example haldi, sangeet, wedding, reception) with its time of day, whether it is indoors or outdoors, and any colour request from the family.",
                    "Choose one main outfit per function, and one spare for travel day or a surprise event.",
                    "Repeat what you can. A plain dupatta, shawl, or jewellery set can change the look of the same kurta set or saree, so you carry less.",
                ]},
                {"h": "Pack the warm layers first", "paras": [
                    "Winter weddings are often outdoors in the evening, and cold hits harder after sunset. Count one shawl or stole that goes with most outfits, one thin thermal if you feel the cold, and one jacket or cardigan for the travel and the late night.",
                    "Our guides on thermals under a kurti or saree and on shawl styling can help you plan the layers so they do not spoil the outfit.",
                ]},
                {"h": "Keep the clothes crease-free", "bullets": [
                    "Fold sarees along the existing pleats lengthwise, then into a flat square, and keep the pallu on top. Put a thin cloth between a zari border and the rest of the cloth.",
                    "Lehengas and heavy outfits: fold loosely or roll the soft parts and place them on top of the other clothes, not at the bottom. Keep embroidery facing inward.",
                    "Kurtas and suits: roll them if the fabric is cotton or rayon, fold them if it is silk or velvet.",
                    "Use one cloth bag or garment cover per function so you can pull out one outfit without unpacking everything.",
                    "When you reach, hang the outfits near the bathroom while you bathe, because steam relaxes light creases. Check the care label before using any iron on embellished or velvet fabric.",
                ]},
                {"h": "Shoes, jewellery and small things", "bullets": [
                    "Shoes: two pairs are usually enough, one comfortable pair you can walk and dance in, and one dressier pair. Juttis and flats pack flat. Put them in cloth bags and keep them away from clothes.",
                    "Jewellery: keep each set in a small pouch or a box with compartments so earrings, necklaces and chains do not tangle. Carry it in your hand luggage or your own bag, not in checked luggage.",
                    "Small kit: safety pins, a few hair pins, double-sided tape, a sewing kit, a small mirror, a charger and a spare dupatta pin.",
                    "Carry a small potli or sling for the function itself, and keep your phone, keys and a few essentials in it.",
                ]},
            ],
            "faq": [
                ("How many outfits should I pack for a three-day wedding trip?", "One main outfit per function plus one spare is a good rule. Reuse the same shawl, dupatta and jewellery in different combinations to carry less."),
                ("Should I pack a heavy lehenga in a suitcase?", "You can, if you fold it loosely and keep it on top of other clothes. Many people carry it in a garment cover instead, so check what suits your journey."),
                ("How do I stop jewellery from tangling?", "Keep each set in its own small pouch or in a box with compartments, and close earring hooks before storing."),
            ],
        },
        "hi": {
            "title": "सर्दी की शादी के सफ़र के लिए बिना सिलवट आउटफ़िट कैसे पैक करें",
            "label": "स्टाइल नोट्स",
            "desc": "दो से चार दिन की सर्दी की शादी के सफ़र के लिए आसान पैकिंग प्लान: हर फ़ंक्शन के आउटफ़िट, लेयर, जूते, गहने, और साड़ी, लहंगा और कुर्ता सेट को सिलवट से कैसे बचाएँ।",
            "card": "तीन फ़ंक्शन के आउटफ़िट एक बैग में: लेयर, जूते और गहनों के साथ पैकिंग प्लान।",
            "intro": [
                "शादी के सीज़न में कई बार हम दूसरे शहर कुछ दिन के लिए जाते हैं, तीन-चार फ़ंक्शन और एक ही बैग के साथ। नतीजा अक्सर ये होता है कि आउटफ़िट ज़्यादा, गर्म लेयर कम, और जो ड्रेस सबसे ज़्यादा पहननी थी उसी पर सिलवटें।",
                "ये प्लान फ़ंक्शन से शुरू होकर पीछे की तरफ़ चलता है, ताकि बैग की हर चीज़ का कोई काम हो। इसे अपने सफ़र के हिसाब से बदल लें।",
            ],
            "sections": [
                {"h": "पहले फ़ंक्शन की लिस्ट बनाएँ", "bullets": [
                    "हर फ़ंक्शन (जैसे हल्दी, संगीत, शादी, रिसेप्शन) के साथ लिखें कि दिन में है या शाम को, अंदर है या बाहर, और परिवार ने रंग की कोई माँग की है या नहीं।",
                    "हर फ़ंक्शन के लिए एक मुख्य आउटफ़िट चुनें, और एक एक्स्ट्रा सफ़र के दिन या अचानक किसी प्रोग्राम के लिए।",
                    "जो दोहरा सकते हैं, दोहराएँ। एक सादा दुपट्टा, शॉल या गहनों का सेट उसी कुर्ता सेट या साड़ी का लुक बदल देता है, तो सामान कम लगता है।",
                ]},
                {"h": "गर्म लेयर पहले पैक करें", "paras": [
                    "सर्दी की शादियाँ अक्सर शाम को खुले में होती हैं, और सूरज ढलने के बाद ठंड ज़्यादा लगती है। ज़्यादातर आउटफ़िट के साथ चलने वाला एक शॉल या स्टोल, ठंड ज़्यादा लगे तो एक पतला थर्मल, और सफ़र और देर रात के लिए एक जैकेट या कार्डिगन रखें।",
                    "कुर्ती या साड़ी के नीचे थर्मल और शॉल स्टाइलिंग वाली हमारी गाइड से आप लेयर इस तरह प्लान कर सकती हैं कि आउटफ़िट खराब न लगे।",
                ]},
                {"h": "कपड़े बिना सिलवट के रखने के तरीके", "bullets": [
                    "साड़ी को पहले से बनी प्लीट्स पर लंबाई में मोड़ें, फिर चौकोर तह करें, और पल्लू ऊपर रखें। ज़री के बॉर्डर और बाकी कपड़े के बीच एक पतला कपड़ा रख दें।",
                    "लहंगा और भारी आउटफ़िट: ढीला मोड़ें या नरम हिस्सों को रोल करें और बाकी कपड़ों के ऊपर रखें, सबसे नीचे नहीं। कढ़ाई वाला हिस्सा अंदर की तरफ़ रखें।",
                    "कुर्ते और सूट: सूती या रेयॉन हों तो रोल करें, सिल्क या वेलवेट हों तो तह करें।",
                    "हर फ़ंक्शन के लिए एक कपड़े का बैग या गारमेंट कवर रखें, ताकि पूरा बैग खोले बिना एक आउटफ़िट निकल सके।",
                    "पहुँचकर आउटफ़िट बाथरूम के पास टाँग दें जब आप नहाएँ, क्योंकि भाप हल्की सिलवटें ढीली कर देती है। कढ़ाईदार या वेलवेट कपड़े पर प्रेस करने से पहले केयर लेबल ज़रूर देखें।",
                ]},
                {"h": "जूते, गहने और छोटी चीज़ें", "bullets": [
                    "जूते: ज़्यादातर दो जोड़ी काफ़ी हैं, एक आरामदायक जिसमें चल और नाच सकें, और एक थोड़ी सजी हुई। जूती और फ़्लैट्स आसानी से चपटे पैक हो जाते हैं। उन्हें कपड़े के थैले में रखें और कपड़ों से अलग रखें।",
                    "गहने: हर सेट को छोटे पाउच में या खानों वाले डिब्बे में रखें ताकि झुमके, हार और चेन उलझें नहीं। इन्हें अपने हैंड बैग में रखें, चेक-इन सामान में नहीं।",
                    "छोटी किट: सेफ़्टी पिन, कुछ हेयर पिन, डबल साइड टेप, सुई-धागा, छोटा शीशा, चार्जर और एक एक्स्ट्रा दुपट्टा पिन।",
                    "फ़ंक्शन के लिए एक छोटा पोटली या स्लिंग रखें, जिसमें फ़ोन, चाबी और ज़रूरी चीज़ें आ जाएँ।",
                ]},
            ],
            "faq": [
                ("तीन दिन की शादी के सफ़र में कितने आउटफ़िट रखूँ?", "हर फ़ंक्शन के लिए एक मुख्य आउटफ़िट और एक एक्स्ट्रा, ये अच्छा नियम है। सामान कम रखने के लिए वही शॉल, दुपट्टा और गहने अलग-अलग मेल में दोहराएँ।"),
                ("क्या भारी लहंगा सूटकेस में रख सकते हैं?", "रख सकते हैं, अगर ढीला मोड़कर बाकी कपड़ों के ऊपर रखें। कई लोग इसे गारमेंट कवर में अलग ले जाते हैं, तो अपने सफ़र के हिसाब से तय करें।"),
                ("गहने उलझें नहीं, इसके लिए क्या करें?", "हर सेट को उसके अपने छोटे पाउच या खानों वाले डिब्बे में रखें, और झुमकों के हुक बंद करके रखें।"),
            ],
        },
    },
    {
        "slug": "banarasi-brocade-history-ancient-to-modern",
        "date": "2026-12-23", "cat": "saree", "photo": "banarasi-loom",
        "photo_note": "illustrative", "og": "photos/banarasi-loom-og.jpg",
        "links": [("Banarasi sarees for women", "बनारसी साड़ी", "banarasi saree for women"),
                  ("Zari border sarees", "ज़री बॉर्डर साड़ी", "zari border saree for women"),
                  ("Silk sarees for weddings", "शादी के लिए सिल्क साड़ी", "silk saree for wedding women")],
        "related": ["saree-history-ancient-to-modern", "warm-saree-winter-wedding", "saree-comfort-all-day-wedding"],
        "en": {
            "title": "History of Banarasi brocade: from Banaras looms to your saree",
            "photo_alt": "Woman in a red and purple Banarasi zari saree seated beside a wooden handloom in a carved palace courtyard",
            "label": "Fashion history",
            "desc": "Where Banarasi brocade comes from, what zari really is, how looms changed, what the GI tag covers, and how to choose and care for a Banarasi saree or dupatta.",
            "card": "Banarasi brocade and zari: a short, honest history and what to check before you buy one.",
            "intro": [
                "Banarasi is the saree many families buy once for a wedding and keep for decades. It is also one of the most copied names in Indian textiles, so knowing a little of the real story helps you read a listing better.",
                "Historians disagree on exact dates, so we leave most years out. Below is what the sources we read agree on, and where they say \"believed\" or \"legend\", we say so too.",
            ],
            "sections": [
                {"h": "Where Banarasi brocade comes from", "paras": [
                    "Sahapedia describes Banaras (Varanasi) as an ancient centre of textile making, going by Sanskrit sources. Brocade weaving there is linked to Persian or Iranian craft skill: Sahapedia says local weavers are believed to have learnt brocading from Iranian craftsmen, and puts the likely start in the Sultanate period, in the 14th century. The Incredible India tourism page says the art is believed to have been brought by Persian artisans in the Mughal era.",
                    "So the two sources differ on the period but agree on the Persian connection and on the word \"believed\". That is as far as the evidence goes, and anyone quoting an exact year is guessing.",
                    "Sahapedia also mentions a legend that weavers from Gujarat moved to Banaras between the 14th and 16th centuries, fleeing famines, floods and fires. It says there is no firm evidence, though similarities with Gujarat textile styles lend the story some support.",
                ]},
                {"h": "What zari is, and how the weave works", "paras": [
                    "Brocade means patterns woven into the cloth itself, not printed or stitched on afterwards. In Banarasi weaving the shine comes from zari, which Sahapedia defines as metallic threads of gold and silver wrapped around a cotton or silk core.",
                    "Sahapedia notes the old pit looms are still seen today, but jacquard attachments that read punched cards have been added, and powerlooms run on electricity are in use too. Later, lurex and artificial silk also entered the trade. This is why two sarees both called \"Banarasi\" can be very different in quality and in how they were made.",
                ]},
                {"h": "Motifs and the modern era", "paras": [
                    "Sahapedia lists patterns found in Banaras brocades: hunting scenes (shikargah), the tree of life, pomegranate flowers, paisley on the pallu and lattice layouts. Silk and zari brocades from Banaras were shown at the Great Exhibition in London in 1851.",
                    "In 2009, weavers' associations of the Banaras region obtained a Geographical Indication (GI) for \"Banaras Brocades and Sarees\". A GI protects the name for goods from that region made in the recognised way, so it is worth knowing it exists when you read a seller's claims.",
                ]},
                {"h": "What this means when you buy and style it", "bullets": [
                    "Read the fabric line. Pure silk, silk blend and synthetic are priced and feel very differently. A listing that does not say which one it is deserves a question or a skip.",
                    "Read the words handloom and powerloom. Both exist. Neither is automatically bad, but you should know which one you are buying.",
                    "Ask about the zari, not just the shine. The listing should say if it is real zari or imitation, since this affects weight, tarnish and resale.",
                    "Let the saree be the star. A heavy brocade pallu needs simple jewellery, a plain or lightly worked blouse and a clean hairstyle.",
                    "Heavy fabric needs more pleat support. Use pins, a good petticoat and stitch a fall at the bottom so it hangs well.",
                    "Cheaper ways to wear the craft: a Banarasi dupatta over a plain kurta set, or a brocade blouse with a plain saree.",
                    "Care: dry clean or follow the label. Store folded in a soft cotton or muslin cloth, away from damp, and refold along different lines every few months so the zari does not crack at the creases.",
                ]},
            ],
            "faq": [
                ("Is every Banarasi saree handwoven?", "No. Sahapedia notes that handcrafted pit looms, jacquard attachments and powerlooms all exist in Banaras today, so check whether the listing says handloom or powerloom."),
                ("What is zari made of?", "Sahapedia describes it as metallic threads of gold and silver wrapped around a cotton or silk core. Cheaper imitation zari also exists, so read the listing."),
                ("How do I store a Banarasi saree?", "Fold it in soft cotton or muslin, keep it dry and away from direct sun, and change the fold lines now and then so the zari does not break at one crease."),
            ],
        },
        "hi": {
            "title": "बनारसी ब्रोकेड का इतिहास: बनारस के करघों से आपकी शादी की साड़ी तक",
            "photo_alt": "नक्काशीदार महल के आँगन में लकड़ी के हथकरघे के पास लाल-बैंगनी बनारसी ज़री साड़ी पहने बैठी एक महिला",
            "label": "फ़ैशन इतिहास",
            "desc": "बनारसी ब्रोकेड कहाँ से आया, ज़री असल में क्या है, करघे कैसे बदले, GI टैग क्या कवर करता है, और बनारसी साड़ी या दुपट्टा कैसे चुनें और सँभालें।",
            "card": "बनारसी ब्रोकेड और ज़री: छोटा और ईमानदार इतिहास, और खरीदने से पहले क्या देखें।",
            "intro": [
                "बनारसी वो साड़ी है जो कई परिवार शादी के लिए एक बार लेते हैं और दशकों तक सँभालकर रखते हैं। ये भारतीय कपड़ों के सबसे ज़्यादा नकल किए जाने वाले नामों में भी है, इसलिए असली कहानी थोड़ी पता हो तो लिस्टिंग पढ़ना आसान हो जाता है।",
                "इतिहासकार सटीक सालों पर एकमत नहीं हैं, इसलिए हम ज़्यादातर साल नहीं लिख रहे। नीचे वही है जिस पर हमारे पढ़े हुए स्रोत सहमत हैं, और जहाँ वे \"माना जाता है\" या \"किंवदंती\" कहते हैं, वहाँ हम भी वही कह रहे हैं।",
            ],
            "sections": [
                {"h": "बनारसी ब्रोकेड कहाँ से आया", "paras": [
                    "सहापीडिया के अनुसार संस्कृत स्रोतों के हिसाब से बनारस (वाराणसी) कपड़ा बनाने का प्राचीन केंद्र रहा है। वहाँ की ब्रोकेड बुनाई को फ़ारसी या ईरानी हुनर से जोड़ा जाता है: सहापीडिया कहता है कि माना जाता है स्थानीय बुनकरों ने ब्रोकेड का काम ईरानी कारीगरों से सीखा, और इसकी संभावित शुरुआत सल्तनत काल, यानी 14वीं सदी बताता है। इनक्रेडिबल इंडिया का पेज कहता है कि माना जाता है ये कला मुग़ल दौर में फ़ारसी कारीगर लेकर आए।",
                    "यानी दोनों स्रोत समय पर अलग हैं, लेकिन फ़ारसी जुड़ाव और \"माना जाता है\" वाली भाषा पर एक जैसे हैं। सबूत यहीं तक जाते हैं, और जो कोई पक्का साल बताए वो अंदाज़ा लगा रहा है।",
                    "सहापीडिया एक किंवदंती भी बताता है कि 14वीं से 16वीं सदी के बीच अकाल, बाढ़ और आग से बचकर गुजरात के बुनकर बनारस आए। वो साफ़ कहता है कि इसके पक्के सबूत नहीं हैं, हालाँकि गुजरात के कपड़ों से मिलती-जुलती शैलियाँ इस कहानी को कुछ सहारा देती हैं।",
                ]},
                {"h": "ज़री क्या है और बुनाई कैसे होती है", "paras": [
                    "ब्रोकेड का मतलब है कि डिज़ाइन कपड़े में ही बुना गया है, बाद में छापा या सिला नहीं गया। बनारसी में चमक ज़री से आती है, जिसे सहापीडिया सोने और चाँदी के धात्विक धागे बताता है जो सूती या रेशमी कोर पर लिपटे होते हैं।",
                    "सहापीडिया के अनुसार पुराने गड्ढे वाले करघे आज भी दिखते हैं, लेकिन उनमें पंच कार्ड पढ़ने वाले जैकार्ड अटैचमेंट जुड़ गए हैं, और बिजली से चलने वाले पावरलूम भी इस्तेमाल होते हैं। बाद में लूरेक्स और आर्टिफ़िशियल सिल्क भी आए। इसीलिए दो साड़ियाँ जिन्हें \"बनारसी\" कहा जाता है, क्वालिटी और बनावट में बहुत अलग हो सकती हैं।",
                ]},
                {"h": "डिज़ाइन और आज का दौर", "paras": [
                    "सहापीडिया बनारसी ब्रोकेड के जो पैटर्न बताता है: शिकारगाह (शिकार के दृश्य), जीवन वृक्ष, अनार के फूल, पल्लू पर पेस्ली और जालीदार लेआउट। 1851 की लंदन की ग्रेट एग्ज़िबिशन में बनारस के सिल्क और ज़री ब्रोकेड दिखाए गए थे।",
                    "2009 में बनारस क्षेत्र के बुनकर संघों को \"बनारस ब्रोकेड्स एंड सारीज़\" के लिए भौगोलिक संकेतक (GI) मिला। GI उस इलाके में मान्य तरीके से बने सामान के नाम को सुरक्षा देता है, इसलिए विक्रेता के दावे पढ़ते समय इसके बारे में जानना काम आता है।",
                ]},
                {"h": "खरीदते और पहनते समय इसका मतलब", "bullets": [
                    "कपड़े की लाइन पढ़ें। प्योर सिल्क, सिल्क ब्लेंड और सिंथेटिक का एहसास और दाम बहुत अलग होता है। जो लिस्टिंग बताए ही नहीं कि कौन-सा है, उससे सवाल पूछें या छोड़ दें।",
                    "हैंडलूम और पावरलूम शब्द देखें। दोनों होते हैं। कोई अपने-आप बुरा नहीं, पर आपको पता होना चाहिए कि आप क्या ले रहे हैं।",
                    "सिर्फ़ चमक नहीं, ज़री के बारे में पूछें। लिस्टिंग में लिखा होना चाहिए कि असली ज़री है या इमिटेशन, क्योंकि इससे वज़न, काला पड़ना और दोबारा बेचने की क़ीमत पर असर पड़ता है।",
                    "साड़ी को ही स्टार रहने दें। भारी ब्रोकेड पल्लू के साथ सादे गहने, सादा या हल्के काम वाला ब्लाउज़ और साफ़-सुथरा हेयरस्टाइल अच्छा लगता है।",
                    "भारी कपड़े को प्लीट्स में ज़्यादा सहारा चाहिए। पिन, अच्छा पेटीकोट और नीचे फ़ॉल लगवाएँ ताकि साड़ी ठीक गिरे।",
                    "कम खर्च में इस कला को पहनने के तरीके: सादे कुर्ता सेट के साथ बनारसी दुपट्टा, या सादी साड़ी के साथ ब्रोकेड ब्लाउज़।",
                    "देखभाल: ड्राई क्लीन कराएँ या लेबल की सलाह मानें। मुलायम सूती या मलमल के कपड़े में तह करके नमी से दूर रखें, और हर कुछ महीने में तह की जगह बदलें ताकि ज़री एक ही सिलवट पर टूटे नहीं।",
                ]},
            ],
            "faq": [
                ("क्या हर बनारसी साड़ी हाथ से बुनी होती है?", "नहीं। सहापीडिया के अनुसार आज बनारस में हाथ के गड्ढे वाले करघे, जैकार्ड अटैचमेंट और पावरलूम, तीनों हैं, इसलिए देखें कि लिस्टिंग में हैंडलूम लिखा है या पावरलूम।"),
                ("ज़री किससे बनती है?", "सहापीडिया इसे सोने और चाँदी के धात्विक धागे बताता है जो सूती या रेशमी कोर पर लिपटे होते हैं। सस्ती इमिटेशन ज़री भी मिलती है, इसलिए लिस्टिंग ध्यान से पढ़ें।"),
                ("बनारसी साड़ी को कैसे रखें?", "मुलायम सूती या मलमल में तह करें, सूखी जगह और सीधी धूप से दूर रखें, और बीच-बीच में तह की जगह बदलें ताकि ज़री एक ही सिलवट पर न टूटे।"),
            ],
        },
    },
    {
        "slug": "colour-combinations-kurta-dupatta-jewellery",
        "date": "2026-12-23", "cat": "kurti", "photo": "kurta-sets-table",
        "photo_note": "illustrative", "og": "photos/kurta-sets-table-og.jpg",
        "links": [("Kurta sets with dupatta", "दुपट्टे वाला कुर्ता सेट", "kurta set with dupatta for women"),
                  ("Contrast dupattas for kurta sets", "कॉन्ट्रास्ट दुपट्टा", "plain dupatta for women"),
                  ("Jhumkas for kurta sets", "कुर्ता सेट के लिए झुमके", "jhumka earrings for women")],
        "related": ["plain-kurta-set-four-ways", "jewellery-according-to-neckline", "dupatta-history-ancient-to-modern", "basant-panchami-yellow-outfit-ideas"],
        "en": {
            "title": "Kurta set colour combinations: dupatta, jewellery and footwear",
            "photo_alt": "Woman in a green embroidered kurta set holding a pink dupatta beside a table of folded kurta sets, juttis and bangles",
            "label": "Style notes",
            "desc": "Simple colour rules for kurta sets in wedding season: how to pick a dupatta, jewellery and footwear that match without looking matchy, with combinations to try.",
            "card": "Which dupatta, jhumka and footwear colour suits your kurta set: easy rules, no guesswork.",
            "intro": [
                "Wedding season means many functions and little time to plan. A kurta set you already own can look new if the dupatta, jewellery and footwear are chosen well, and it can look off if they are not.",
                "You do not need a colour wheel. Three simple rules and a few safe combinations cover most outfits.",
            ],
            "sections": [
                {"h": "Three rules that work almost every time", "bullets": [
                    "One star. Let one item carry the colour or shine, either the outfit, the dupatta or the jewellery, and keep the other two quieter.",
                    "Repeat a colour. If the kurta has a print or border, pick the dupatta or footwear in one small colour from it. This ties everything together without matching exactly.",
                    "Contrast gently. A dupatta that is one or two shades deeper or lighter than the kurta looks planned. A very different colour should be a deliberate choice, not an accident.",
                ]},
                {"h": "Combinations you can try", "bullets": [
                    "Mustard or yellow kurta: with a maroon, green or off-white dupatta. Gold-toned jewellery and tan or gold footwear.",
                    "Maroon or wine: with a beige, gold or dusty pink dupatta. Antique-gold or oxidised silver jewellery both work.",
                    "Bottle green or teal: with a soft gold, cream or pink dupatta. Gold jhumkas and gold or tan footwear.",
                    "Pastels such as powder blue, mint or blush: with a slightly deeper shade of the same colour, or an off-white dupatta. Pearl or light jewellery keeps it soft.",
                    "Black or navy: gets the most from a bright or embroidered dupatta, such as red, pink or gold. Keep jewellery simple.",
                    "White or off-white: very flexible. Almost any bright dupatta works, and it is the easiest base for oxidised jewellery.",
                ]},
                {"h": "Jewellery and footwear", "paras": [
                    "Pick metal tone first. Gold-tone suits warm colours like yellow, maroon, green and cream. Silver or oxidised looks good with black, navy, white, grey and cooler pastels. Mixing is fine if you keep the rest simple.",
                    "Footwear is easiest in a neutral. Tan, gold, beige or black juttis or flats go with most colours. Match an accent colour only when you are sure it is in the dupatta or the print.",
                ]},
                {"h": "Mistakes to avoid", "bullets": [
                    "Matching everything exactly. A full matching set of dupatta, jewellery and bag can look flat and old-fashioned.",
                    "Heavy print on heavy print. If the kurta is busy, choose a plain dupatta, and the other way round.",
                    "Judging colour from the listing alone. Studio lighting changes shades, so read customer photos and the colour name in the description.",
                ]},
            ],
            "faq": [
                ("Can I wear gold and silver jewellery together?", "Yes, if the rest of the look is simple. One bold piece with a few small pieces in the other tone looks intentional. If you are unsure, keep to one tone."),
                ("Which dupatta colour goes with a printed kurta?", "A plain dupatta in one colour taken from the print is the safest choice. It adds contrast without clashing."),
                ("What footwear colour is the safest?", "Tan, beige, gold or black. These neutrals go with most kurta sets, so you can reuse the same pair across several outfits."),
            ],
        },
        "hi": {
            "title": "कुर्ता सेट के रंगों का मेल: दुपट्टा, गहने और फुटवियर",
            "photo_alt": "हरे कढ़ाई वाले कुर्ता सेट में गुलाबी दुपट्टा पकड़े एक महिला, पास की मेज़ पर तह किए कुर्ता सेट, जूतियाँ और चूड़ियाँ",
            "label": "स्टाइल नोट्स",
            "desc": "शादी के सीज़न में कुर्ता सेट के लिए आसान रंग-नियम: दुपट्टा, गहने और फुटवियर ऐसे चुनें कि मैचिंग भी न लगे और बेमेल भी नहीं, साथ में आज़माने लायक कॉम्बिनेशन।",
            "card": "आपके कुर्ता सेट के साथ किस रंग का दुपट्टा, झुमका और फुटवियर जँचेगा: आसान नियम, बिना अंदाज़े के।",
            "intro": [
                "शादी का सीज़न यानी कई फ़ंक्शन और तैयारी का कम वक़्त। आपके पास पहले से जो कुर्ता सेट है, वो दुपट्टे, गहनों और फुटवियर के सही चुनाव से नया लग सकता है, और गलत चुनाव से बेमेल भी।",
                "इसके लिए कलर व्हील की ज़रूरत नहीं। तीन आसान नियम और कुछ सुरक्षित कॉम्बिनेशन ज़्यादातर आउटफ़िट के लिए काफ़ी हैं।",
            ],
            "sections": [
                {"h": "तीन नियम जो लगभग हर बार चलते हैं", "bullets": [
                    "एक स्टार। रंग या चमक का भार एक ही चीज़ उठाए: आउटफ़िट, दुपट्टा या गहने। बाकी दो को शांत रखें।",
                    "एक रंग दोहराएँ। अगर कुर्ते में प्रिंट या बॉर्डर है, तो दुपट्टा या फुटवियर उसी में से किसी एक छोटे रंग का लें। बिल्कुल मैचिंग के बिना भी सब जुड़ा हुआ लगता है।",
                    "हल्का कॉन्ट्रास्ट। कुर्ते से एक-दो शेड गहरा या हल्का दुपट्टा सोचा-समझा लगता है। बिल्कुल अलग रंग जानबूझकर चुनें, इत्तेफ़ाक से नहीं।",
                ]},
                {"h": "आज़माने लायक कॉम्बिनेशन", "bullets": [
                    "सरसों या पीला कुर्ता: मैरून, हरे या ऑफ़-व्हाइट दुपट्टे के साथ। गोल्ड-टोन गहने और टैन या गोल्डन फुटवियर।",
                    "मैरून या वाइन: बेज, गोल्डन या डस्टी पिंक दुपट्टे के साथ। एंटीक गोल्ड और ऑक्सीडाइज़्ड सिल्वर, दोनों जँचते हैं।",
                    "बॉटल ग्रीन या टील: हल्के सुनहरे, क्रीम या गुलाबी दुपट्टे के साथ। सोने जैसे झुमके और गोल्डन या टैन फुटवियर।",
                    "पाउडर ब्लू, मिंट या ब्लश जैसे पेस्टल: उसी रंग के थोड़े गहरे शेड या ऑफ़-व्हाइट दुपट्टे के साथ। मोती या हल्के गहने इसे कोमल रखते हैं।",
                    "काला या नेवी: चटक या कढ़ाई वाले दुपट्टे, जैसे लाल, गुलाबी या सुनहरे, के साथ सबसे खिलता है। गहने सादे रखें।",
                    "सफ़ेद या ऑफ़-व्हाइट: सबसे लचीला। लगभग हर चटक दुपट्टा चलता है और ऑक्सीडाइज़्ड गहनों के लिए सबसे आसान बेस है।",
                ]},
                {"h": "गहने और फुटवियर", "paras": [
                    "पहले धातु का टोन चुनें। गोल्ड-टोन पीले, मैरून, हरे और क्रीम जैसे गर्म रंगों पर जँचता है। सिल्वर या ऑक्सीडाइज़्ड काले, नेवी, सफ़ेद, ग्रे और ठंडे पेस्टल के साथ अच्छा लगता है। बाकी लुक सादा हो तो दोनों मिलाना भी ठीक है।",
                    "फुटवियर न्यूट्रल रंग में सबसे आसान रहता है। टैन, गोल्डन, बेज या काली जूतियाँ और फ़्लैट्स ज़्यादातर रंगों के साथ चलते हैं। किसी एक्सेंट रंग से तभी मिलाएँ जब पक्का हो कि वो दुपट्टे या प्रिंट में है।",
                ]},
                {"h": "इन गलतियों से बचें", "bullets": [
                    "हर चीज़ बिल्कुल मैच करना। दुपट्टा, गहने और बैग का पूरा मैचिंग सेट फीका और पुराने ढंग का लग सकता है।",
                    "भारी प्रिंट पर भारी प्रिंट। कुर्ता भरा हुआ हो तो दुपट्टा सादा लें, और उल्टा भी।",
                    "सिर्फ़ लिस्टिंग देखकर रंग तय करना। स्टूडियो की रोशनी में शेड बदल जाता है, इसलिए ग्राहकों की फ़ोटो और विवरण में रंग का नाम पढ़ें।",
                ]},
            ],
            "faq": [
                ("क्या सोने और चाँदी के गहने साथ पहन सकते हैं?", "हाँ, अगर बाकी लुक सादा हो। एक बोल्ड पीस के साथ दूसरे टोन के कुछ छोटे पीस सोचे-समझे लगते हैं। उलझन हो तो एक ही टोन रखें।"),
                ("प्रिंटेड कुर्ते के साथ किस रंग का दुपट्टा लें?", "प्रिंट में से ही किसी एक रंग का सादा दुपट्टा सबसे सुरक्षित है। इससे कॉन्ट्रास्ट भी मिलता है और टकराव भी नहीं होता।"),
                ("किस रंग का फुटवियर सबसे सुरक्षित है?", "टैन, बेज, गोल्डन या काला। ये न्यूट्रल रंग ज़्यादातर कुर्ता सेट के साथ चलते हैं, इसलिए एक ही जोड़ी कई आउटफ़िट के साथ पहन सकते हैं।"),
            ],
        },
    },
    {'slug': 'kashmir-shawl-pashmina-history-ancient-to-modern',
     'date': '2026-12-24',
     'cat': 'jacket',
     'photo': 'u-grey-woollen-shawl',
     'photo_note': 'illustrative',
     'links': [('Pashmina-style shawls for women', 'पश्मीना स्टाइल शॉल', 'pashmina shawl for women'),
               ('Embroidered shawls', 'कढ़ाई वाली शॉल', 'embroidered shawl for women'),
               ('Paisley print stoles', 'पेस्ली प्रिंट स्टोल', 'paisley stole for women')],
     'related': ['how-to-style-shawl-with-suit-saree', 'winter-jacket-buying-guide-women', 'dupatta-history-ancient-to-modern'],
     'en': {'title': 'History of the Kashmir shawl and pashmina, from wool to paisley',
            'label': 'Fashion history',
            'desc': 'Where pashm wool comes from, how Kashmir shawls were woven and embroidered, how paisley got its name, and what to check when a listing says pashmina.',
            'card': 'Pashmina, kani and paisley: a short, honest history and what to check before you buy a shawl.',
            'intro': ['Winter shawls are everywhere right now, and the word pashmina is on almost every listing. It helps to know what the word originally meant, because today it is used for very '
                      'different things.',
                      'Historians disagree on early dates, so we leave out most years. What follows is what the three sources we read agree on: Encyclopedia of India (via Encyclopedia.com), Wikipedia '
                      'and Live History India. Where they differ, we say so.'],
            'sections': [{'h': 'Pashm: the wool behind the name',
                          'paras': ['All three sources describe pashm as the fine undercoat of goats that live on the high plateaus of Tibet and Ladakh. Pashmina is the cloth woven from that wool. Live '
                                    'History India says the word means "soft gold" in Kashmiri.',
                                    'Shahtoosh is a different, much rarer fibre from the Tibetan antelope. Wikipedia and Encyclopedia.com both note that trade in it is banned, so a shawl sold as '
                                    'shahtoosh today is a red flag, not a bargain.']},
                         {'h': 'How old is the Kashmir shawl? Sources differ',
                          'paras': ['Nobody can give one reliable start date. Wikipedia says the earliest known mentions of an established industry are from the 11th century and that some writers '
                                    'suggest it is much older. Live History India traces fine Kashmir shawls back to around the 2nd century BCE, without a primary source. Encyclopedia of India says the '
                                    'earliest clear documentation is from the late 16th century, in the Ain-i-Akbari, when the trade was already mature, and calls the true origin "lost in a haze of myth '
                                    'and legend".',
                                    'Kashmiri tradition credits a 15th-century sultan, Zain-ul-Abidin, with building up the craft and bringing in skilled weavers. Wikipedia places him in the 14th '
                                    'century, so even this date is not settled. The sources also mention Mughal courts valuing the shawls; Wikipedia notes that pairs of shawls were given as robes of '
                                    'honour.']},
                         {'h': 'Woven or embroidered: two ways to make a shawl',
                          'paras': ['The classic Kashmir shawl was woven with the pattern built into the cloth, using many small bobbins, one for each patch of colour. It is slow work, and Encyclopedia '
                                    'of India says it is called kani. Wikipedia links the name kani to the village of Kanihama, so the origin of the word is also disputed.',
                                    'Embroidery on plain pashmina was the faster alternative. Encyclopedia of India says it became common by the mid-19th century and kept the industry going when woven '
                                    'kani work nearly vanished in the early 20th century.']},
                         {'h': 'Paisley: how a Kashmir motif got a Scottish name',
                          'paras': ['The bent-tip teardrop motif is called buta or boteh. Shawls reached Britain and France in the late 18th century through officers and traders, and became high fashion '
                                    'in Europe. All three sources agree that the pattern is called paisley after the Scottish town whose weavers made cheaper copies. They give different dates for when '
                                    'that took off, so we have not picked one.',
                                    'Wikipedia adds that by the late 19th century imitations were eclipsing genuine shawls in advertising, and Encyclopedia of India links the decline of the woven shawl '
                                    'to changing fashion, taxes and weavers leaving Kashmir.']},
                         {'h': 'What this means when you buy and style a shawl',
                          'bullets': ['Read the fibre line. Wikipedia notes that from the late 1990s sellers used "pashmina" loosely, even for plain-weave cashmere. A listing should say pure pashmina, a '
                                      'blend or acrylic, and the feel and care are different for each.',
                                      'A printed paisley stole is a design, not proof of Kashmir wool. Enjoy the motif, but do not expect the same softness or warmth as real pashm.',
                                      'Woven pattern or embroidery? A woven pattern shows on both sides. Embroidery sits on the surface, and a listing should tell you which it is.',
                                      'Style it simply. A plain or paisley shawl over a plain kurta set, a simple saree or a coat lets the motif stand out. Pair a heavily embroidered shawl with solid '
                                      'colours.',
                                      'Care: follow the label. Fine wool is usually washed gently by hand or dry cleaned, dried flat, and stored folded with a cotton cloth, away from damp.',
                                      'Never buy anything sold as shahtoosh.']}],
            'faq': [('Is pashmina the same as cashmere?',
                     'Wikipedia describes both as coming from the same type of goat, with pashmina being a finer subset. In shops the words are often used loosely, so read the fibre details in the '
                     'listing.'),
                    ('Why is it called paisley?',
                     'Because Scottish weavers in the town of Paisley made copies of the Kashmiri buta pattern, and the name stuck in English. All three sources we read agree on this.'),
                    ('How should I store a woollen shawl?', 'Clean it first, fold it with a soft cotton cloth, and keep it dry. Avoid hanging it for long periods, which can stretch the fabric.')]},
     'hi': {'title': 'कश्मीरी शॉल और पश्मीना का इतिहास: पहाड़ी बकरियों से पेस्ली तक',
            'label': 'फ़ैशन इतिहास',
            'desc': 'पश्म ऊन कहाँ से आती है, कश्मीरी शॉल कैसे बुनी और काढ़ी जाती थीं, पेस्ली को ये नाम कैसे मिला, और लिस्टिंग में "पश्मीना" दिखे तो क्या जाँचें।',
            'card': 'पश्मीना, कानी और पेस्ली: छोटा और ईमानदार इतिहास, और शॉल खरीदने से पहले क्या देखें।',
            'intro': ['इन दिनों हर तरफ़ शॉल दिख रही हैं और लगभग हर लिस्टिंग में "पश्मीना" लिखा होता है। ये जानना काम आता है कि इस शब्द का असल मतलब क्या था, क्योंकि आज ये बहुत अलग-अलग चीज़ों के लिए '
                      'इस्तेमाल हो रहा है।',
                      'शुरुआती सालों पर इतिहासकार एकमत नहीं हैं, इसलिए हम ज़्यादातर साल नहीं लिख रहे। नीचे वही है जिस पर हमारे पढ़े तीन स्रोत सहमत हैं: एनसाइक्लोपीडिया ऑफ़ इंडिया (Encyclopedia.com के '
                      'ज़रिए), विकिपीडिया और लाइव हिस्ट्री इंडिया। जहाँ वे अलग कहते हैं, वहाँ हम बता रहे हैं।'],
            'sections': [{'h': 'पश्म: नाम के पीछे की ऊन',
                          'paras': ['तीनों स्रोत पश्म को तिब्बत और लद्दाख के ऊँचे पठारों की बकरियों का महीन अंदरूनी रोआँ बताते हैं। उस ऊन से बुने कपड़े को पश्मीना कहते हैं। लाइव हिस्ट्री इंडिया के '
                                    'अनुसार कश्मीरी में इसका मतलब "नरम सोना" है।',
                                    'शहतूश एक अलग और बहुत दुर्लभ रेशा है जो तिब्बती हिरण (चिरू) से मिलता है। विकिपीडिया और Encyclopedia.com, दोनों बताते हैं कि इसके व्यापार पर रोक है, इसलिए आज कोई शॉल '
                                    'शहतूश बताकर बिके तो वह सौदा नहीं, खतरे की घंटी है।']},
                         {'h': 'कश्मीरी शॉल कितनी पुरानी है? स्रोत अलग हैं',
                          'paras': ['कोई एक भरोसेमंद शुरुआती तारीख़ नहीं बताई जा सकती। विकिपीडिया कहता है कि जमे हुए उद्योग का सबसे पुराना ज्ञात ज़िक्र 11वीं सदी का है और कुछ लोग इसे कहीं ज़्यादा पुराना '
                                    'मानते हैं। लाइव हिस्ट्री इंडिया बिना किसी मूल स्रोत के इसे लगभग दूसरी सदी ईसा पूर्व तक ले जाता है। एनसाइक्लोपीडिया ऑफ़ इंडिया के अनुसार सबसे पुराना साफ़ दस्तावेज़ी '
                                    'ज़िक्र 16वीं सदी के आख़िर में आइन-ए-अकबरी में है, तब तक ये काम पूरी तरह विकसित हो चुका था, और असली शुरुआत को वह "मिथकों और किंवदंतियों के धुँधलके में खोई" बताता है।',
                                    'कश्मीरी परंपरा इस कला को बढ़ावा देने और कुशल बुनकर बुलाने का श्रेय 15वीं सदी के सुल्तान ज़ैनुल आबिदीन को देती है। विकिपीडिया उन्हें 14वीं सदी में रखता है, यानी ये '
                                    'तारीख़ भी तय नहीं है। स्रोत ये भी बताते हैं कि मुग़ल दरबारों में शॉलों की क़द्र थी; विकिपीडिया के अनुसार खिलअत यानी सम्मान-वस्त्र के रूप में शॉल की जोड़ी दी जाती '
                                    'थी।']},
                         {'h': 'बुनी हुई या काढ़ी हुई: शॉल बनाने के दो तरीके',
                          'paras': ['पुरानी कश्मीरी शॉल में डिज़ाइन कपड़े में ही बुना जाता था, हर रंग के टुकड़े के लिए छोटी-छोटी बॉबिन के साथ। ये बहुत धीमा काम है, और एनसाइक्लोपीडिया ऑफ़ इंडिया इसे '
                                    '"कानी" कहता है। विकिपीडिया इस नाम को कनिहामा गाँव से जोड़ता है, यानी शब्द की उत्पत्ति पर भी मतभेद है।',
                                    'सादी पश्मीना पर कढ़ाई तेज़ विकल्प थी। एनसाइक्लोपीडिया ऑफ़ इंडिया के अनुसार ये 19वीं सदी के बीच तक आम हो गई और जब बुनी हुई कानी का काम 20वीं सदी की शुरुआत तक लगभग '
                                    'ख़त्म हो गया, तब कढ़ाई वाली शॉलों ने इस उद्योग को ज़िंदा रखा।']},
                         {'h': 'पेस्ली: कश्मीर के डिज़ाइन को स्कॉटिश नाम कैसे मिला',
                          'paras': ['मुड़े सिरे वाली बूँद जैसी आकृति को बूटा या बोतेह कहते हैं। 18वीं सदी के आख़िर में अधिकारियों और व्यापारियों के ज़रिए शॉलें ब्रिटेन और फ़्रांस पहुँचीं और यूरोप में '
                                    'ऊँचा फ़ैशन बन गईं। तीनों स्रोत मानते हैं कि इस डिज़ाइन को पेस्ली स्कॉटलैंड के उस शहर के नाम पर कहते हैं जहाँ के बुनकरों ने सस्ती नकलें बनाईं। ये नकलें कब ज़ोर '
                                    'पकड़ीं, इस पर तारीख़ें अलग हैं, इसलिए हमने कोई एक नहीं चुनी।',
                                    'विकिपीडिया जोड़ता है कि 19वीं सदी के आख़िर तक नकलें असली शॉलों को विज्ञापनों में पीछे छोड़ चुकी थीं, और एनसाइक्लोपीडिया ऑफ़ इंडिया बुनी शॉल के पतन को बदलते फ़ैशन, '
                                    'करों और बुनकरों के कश्मीर छोड़ने से जोड़ता है।']},
                         {'h': 'शॉल खरीदते और पहनते समय इसका मतलब',
                          'bullets': ['रेशे की लाइन पढ़ें। विकिपीडिया बताता है कि 1990 के दशक के आख़िर से विक्रेता "पश्मीना" शब्द ढीले ढंग से इस्तेमाल करने लगे, सादी बुनाई की कैशमीयर के लिए भी। लिस्टिंग '
                                      'में लिखा होना चाहिए कि शुद्ध पश्मीना है, मिश्रण है या एक्रिलिक, क्योंकि हर एक का एहसास और देखभाल अलग है।',
                                      'प्रिंटेड पेस्ली स्टोल एक डिज़ाइन है, कश्मीरी ऊन का सबूत नहीं। डिज़ाइन का मज़ा लें, पर असली पश्म जैसी नरमी और गर्माहट की उम्मीद न रखें।',
                                      'बुनी हुई या काढ़ी हुई? बुना डिज़ाइन दोनों तरफ़ दिखता है। कढ़ाई सतह पर होती है, और लिस्टिंग में बताया होना चाहिए कि कौन-सी है।',
                                      'सादगी से पहनें। सादे कुर्ता सेट, सिंपल साड़ी या कोट पर सादी या पेस्ली शॉल डिज़ाइन को उभारती है। भारी कढ़ाई वाली शॉल के साथ एक ही रंग के कपड़े पहनें।',
                                      'देखभाल: लेबल की सलाह मानें। महीन ऊन आम तौर पर हल्के हाथ से धोई या ड्राई क्लीन कराई जाती है, सपाट सुखाई जाती है, और सूती कपड़े में तह करके नमी से दूर रखी जाती है।',
                                      'शहतूश बताकर बिकने वाली कोई चीज़ कभी न खरीदें।']}],
            'faq': [('क्या पश्मीना और कैशमीयर एक ही हैं?',
                     'विकिपीडिया दोनों को एक ही तरह की बकरी से बताता है, जिसमें पश्मीना ज़्यादा महीन हिस्सा है। दुकानों में शब्द ढीले ढंग से बोले जाते हैं, इसलिए लिस्टिंग में रेशे का ब्योरा पढ़ें।'),
                    ('इसे पेस्ली क्यों कहते हैं?',
                     'क्योंकि स्कॉटलैंड के पेस्ली शहर के बुनकरों ने कश्मीरी बूटा डिज़ाइन की नकल बनाई और अंग्रेज़ी में यही नाम चल पड़ा। हमारे पढ़े तीनों स्रोत इस पर सहमत हैं।'),
                    ('ऊनी शॉल को कैसे रखें?', 'पहले साफ़ करें, सूती कपड़े के साथ तह करें और सूखी जगह रखें। लंबे समय तक टाँगकर न रखें, इससे कपड़ा खिंच सकता है।')]}},
    {'slug': 'mix-and-match-ethnic-wardrobe-new-year',
     'date': '2026-12-24',
     'cat': 'kurti',
     'photo': 'u-kurta-sharara',
     'photo_note': 'illustrative',
     'links': [('Plain kurta sets', 'सादे कुर्ता सेट', 'plain kurta set for women'),
               ('Straight pants for kurtis', 'कुर्ती के लिए स्ट्रेट पैंट', 'straight pants for kurti women'),
               ('Plain dupattas', 'सादे दुपट्टे', 'plain dupatta for women')],
     'related': ['plain-kurta-set-four-ways', 'colour-combinations-kurta-dupatta-jewellery', 'how-to-style-shawl-with-suit-saree'],
     'en': {'title': 'Mix-and-match ethnic wardrobe: more outfits from fewer pieces',
            'label': 'Style notes',
            'desc': 'Start the year with a smaller, smarter ethnic wardrobe: how to audit what you own, which basics to add, and how a few pieces turn into many outfits.',
            'card': 'Fewer pieces, more outfits: a simple mix-and-match plan for kurtas, bottoms, dupattas and footwear.',
            'intro': ['After a season of weddings and parties, the wardrobe is usually full but nothing seems to go together. A small reset at the start of the year costs less than buying new outfits, '
                      'and it makes getting dressed faster.',
                      'The idea is simple: pick pieces that mix with each other. A plain kurta that goes with three bottoms and two dupattas gives you six outfits, not one.'],
            'sections': [{'h': 'Step 1: Look at what you already own',
                          'bullets': ['Take everything out and sort it into tops, bottoms, dupattas and footwear. Seeing it together shows what you have too many of.',
                                      'Keep a pile of pieces you wore recently and like. These tell you your real colours and fits.',
                                      'Put aside what is torn, too tight or never worn. Decide to repair, alter, pass on or let go.',
                                      'Note the gaps. Most people find they have many printed kurtas but few plain bottoms and dupattas.']},
                         {'h': 'Step 2: The basics worth having',
                          'bullets': ['Two or three plain or lightly printed kurtas in colours you wear often, such as one deep colour, one light and one neutral.',
                                      'Two bottoms that go with all of them: straight pants or palazzo in a neutral shade, plus leggings if you like them.',
                                      'Two plain dupattas, one light and one deep, ideally in soft fabric that drapes well.',
                                      'One festive kurta set that you can dress down or up.',
                                      'One warm layer, such as a shawl or a long jacket, that goes over everything.',
                                      'Footwear that works across colours: a tan or gold jutti and one comfortable flat sandal.']},
                         {'h': 'Step 3: Turn those pieces into outfits',
                          'bullets': ['Same kurta, different dupatta: a light dupatta for daytime and a deep one for evening changes the whole look.',
                                      'Same bottom, different kurta: a neutral straight pant works with almost every kurta you own.',
                                      'Change the finish, not the outfit: jhumkas and juttis make a daily kurta festive, and a plain stud and flats make a festive one office-ready.',
                                      'Layer for winter: a shawl or jacket in a neutral tone should go over every combination.']},
                         {'h': 'Buying tips so the pieces actually mix',
                          'paras': ['Choose colours from one family. If you favour warm shades like maroon, mustard and cream, everything will tend to go together. If you prefer cool shades, stay with '
                                    'navy, grey and pastels.',
                                    'Check the fabric as well as the colour. Pieces that you plan to mix should have a similar weight, or the combination will hang oddly. Read the size chart each time, '
                                    'since sizing differs between sellers, and look at customer photos for real colour.']}],
            'faq': [('How many ethnic outfits do I really need?',
                     'There is no fixed number. A few well-chosen kurtas, two or three bottoms and a couple of dupattas can make a dozen combinations. Start with what you already wear most.'),
                    ('Which colours mix most easily?', 'Neutrals such as white, beige, black and grey, plus one or two colours you love. Pick one metal tone for jewellery and stay with it.'),
                    ('Should I buy matching sets or separate pieces?', 'Sets are easy, but separate pieces mix better. A set in a plain colour gives you both: you can wear it together or break it up.')]},
     'hi': {'title': 'मिक्स-एंड-मैच एथनिक वॉर्डरोब: कम कपड़ों से ज़्यादा आउटफ़िट',
            'label': 'स्टाइल नोट्स',
            'desc': 'साल की शुरुआत छोटी और समझदार एथनिक वॉर्डरोब से करें: जो है उसे कैसे जाँचें, कौन-से बेसिक जोड़ें, और कुछ पीस से कई आउटफ़िट कैसे बनाएँ।',
            'card': 'कम पीस, ज़्यादा आउटफ़िट: कुर्ते, बॉटम, दुपट्टे और फुटवियर का आसान मिक्स-एंड-मैच प्लान।',
            'intro': ['शादी और पार्टियों के सीज़न के बाद अलमारी भरी होती है, फिर भी कुछ भी आपस में मैच होता नहीं लगता। साल की शुरुआत में थोड़ी छँटाई नए कपड़े खरीदने से सस्ती पड़ती है और तैयार होना भी '
                      'तेज़ हो जाता है।',
                      'बात सीधी है: ऐसे पीस रखें जो आपस में मिल जाएँ। एक सादा कुर्ता जो तीन बॉटम और दो दुपट्टों के साथ चले, वो एक नहीं, छह आउटफ़िट देता है।'],
            'sections': [{'h': 'पहला कदम: जो है, उसे देखिए',
                          'bullets': ['सब कुछ बाहर निकालें और टॉप, बॉटम, दुपट्टे और फुटवियर में बाँट दें। एक साथ देखने पर पता चलता है कि क्या ज़रूरत से ज़्यादा है।',
                                      'हाल में पहने हुए और पसंद आए पीस अलग रखें। इनसे आपके असली रंग और फिट का पता चलता है।',
                                      'जो फटा हो, तंग हो या कभी पहना न गया हो, उसे अलग करें। तय करें कि सिलवाना है, ठीक कराना है, किसी को देना है या छोड़ना है।',
                                      'कमी नोट करें। ज़्यादातर लोगों के पास प्रिंटेड कुर्ते बहुत होते हैं, पर सादे बॉटम और दुपट्टे कम।']},
                         {'h': 'दूसरा कदम: ज़रूरी बेसिक',
                          'bullets': ['दो-तीन सादे या हल्के प्रिंट वाले कुर्ते, उन रंगों में जो आप अक्सर पहनती हैं: एक गहरा, एक हल्का और एक न्यूट्रल।',
                                      'दो बॉटम जो सबके साथ चलें: न्यूट्रल रंग की स्ट्रेट पैंट या पलाज़ो, और पसंद हो तो लेगिंग।',
                                      'दो सादे दुपट्टे, एक हल्का और एक गहरा, अच्छा हो कि मुलायम फैब्रिक के जो अच्छे से लटकें।',
                                      'एक फ़ेस्टिव कुर्ता सेट जिसे सादा या सजा, दोनों तरह पहना जा सके।',
                                      'एक गर्म लेयर, जैसे शॉल या लंबी जैकेट, जो हर चीज़ के ऊपर चले।',
                                      'ऐसे फुटवियर जो सब रंगों पर चलें: टैन या गोल्डन जूती और एक आरामदायक फ़्लैट सैंडल।']},
                         {'h': 'तीसरा कदम: इन पीस से आउटफ़िट बनाइए',
                          'bullets': ['वही कुर्ता, अलग दुपट्टा: दिन में हल्का और शाम को गहरा दुपट्टा पूरा लुक बदल देता है।',
                                      'वही बॉटम, अलग कुर्ता: न्यूट्रल स्ट्रेट पैंट आपके लगभग हर कुर्ते के साथ चलती है।',
                                      'आउटफ़िट नहीं, फ़िनिश बदलें: झुमके और जूतियाँ रोज़ के कुर्ते को फ़ेस्टिव बना देते हैं, और सादे टॉप्स और फ़्लैट्स फ़ेस्टिव कुर्ते को ऑफ़िस लायक।',
                                      'सर्दी में लेयर करें: न्यूट्रल रंग की शॉल या जैकेट हर कॉम्बिनेशन के ऊपर चलनी चाहिए।']},
                         {'h': 'खरीदारी के टिप्स, ताकि पीस सच में आपस में मिलें',
                          'paras': ['रंग एक ही परिवार से चुनें। अगर आपको मैरून, सरसों और क्रीम जैसे गर्म रंग पसंद हैं तो सब कुछ आपस में चल जाएगा। ठंडे रंग पसंद हों तो नेवी, ग्रे और पेस्टल पर टिकें।',
                                    'रंग के साथ फैब्रिक भी देखें। जिन पीस को मिलाना है उनका वज़न मिलता-जुलता होना चाहिए, वरना कॉम्बिनेशन अजीब लटकता है। हर बार साइज़ चार्ट पढ़ें क्योंकि अलग-अलग '
                                    'विक्रेताओं के साइज़ अलग होते हैं, और असली रंग के लिए ग्राहकों की फ़ोटो देखें।']}],
            'faq': [('मुझे असल में कितने एथनिक आउटफ़िट चाहिए?',
                     'कोई तय संख्या नहीं है। कुछ सोच-समझकर चुने कुर्ते, दो-तीन बॉटम और कुछ दुपट्टे दर्जन भर कॉम्बिनेशन दे सकते हैं। शुरुआत उन चीज़ों से करें जो आप सबसे ज़्यादा पहनती हैं।'),
                    ('कौन-से रंग सबसे आसानी से मिलते हैं?', 'सफ़ेद, बेज, काला और ग्रे जैसे न्यूट्रल, और एक-दो पसंदीदा रंग। गहनों के लिए एक ही धातु का टोन चुनकर उसी पर टिकें।'),
                    ('मैचिंग सेट लें या अलग-अलग पीस?', 'सेट आसान होते हैं, पर अलग पीस ज़्यादा मिक्स होते हैं। सादे रंग का सेट दोनों काम करता है: साथ पहनें या अलग-अलग।')]}},
    {
        "slug": "salwar-kameez-history-ancient-to-modern",
        "date": "2026-12-25", "cat": "kurti", "photo": "u-black-embroidered-suit",
        "photo_note": "illustrative",
        "links": [("Salwar suits for women", "सलवार सूट", "salwar suit for women"),
                  ("Churidar kurta sets", "चूड़ीदार कुर्ता सेट", "churidar kurta set for women"),
                  ("Patiala salwar suits", "पटियाला सलवार सूट", "patiala salwar suit for women")],
        "related": ["dupatta-history-ancient-to-modern", "kurti-neckline-sleeve-guide", "plain-kurta-set-four-ways"],
        "en": {
            "title": "History of the salwar kameez: from the Mughal era to today",
            "label": "Fashion history",
            "desc": "Where the salwar kameez comes from, how it spread across India, what churidar, Patiala and dhoti salwar mean, and what to check when you buy a suit today.",
            "card": "Salwar kameez history, plainly told, and how to choose the right bottom and kameez length.",
            "intro": [
                "The salwar kameez is probably the most worn outfit in India today, from school uniforms to office wear. Its story is older than most people think, but historians do not agree on every date, so we only write what our sources agree on.",
                "We read an encyclopaedia entry, Singapore's National Library infopedia and a feature in The Tribune. Where they differ or say \"believed\", we say so too.",
            ],
            "sections": [
                {"h": "Where it comes from", "paras": [
                    "The infopedia entry calls the salwar kameez the traditional dress of women in the Punjab region, which is why it is also known as the Punjabi suit. It says the outfit is believed to have come from the costumes of the Mughals. Wikipedia says the shalwar and kameez were introduced into northern South Asia by arriving Muslims in the 13th century, and adds that loose trousers of this kind were worn across a wide region including Central and West Asia.",
                    "The words themselves point the same way: the Concise Oxford dictionary traces salwar to Persian, and kameez to Arabic. The Tribune also says kameez is Arabic in origin.",
                    "One caution: Wikipedia notes that at least one scholar, J. P. S. Uberoi, sees Punjabi dress as partly a constructed tradition rather than something with a clear, unbroken history. So treat any very confident origin story with care.",
                ]},
                {"h": "How it spread across India", "paras": [
                    "Wikipedia says the suit was at first worn by Muslim women and gradually spread, and that many Hindu women later adopted it. The Tribune quotes 19th-century writers and district gazetteers describing Punjabi women's dress as a suthan or pyjama, a short kurti and a chaddar or dupatta.",
                    "In the 20th century it moved well beyond Punjab. Wikipedia says its popularity in India grew in the 1960s through Hindi cinema, and later became the accepted dress of female college students across the subcontinent. The infopedia entry says that from the 1980s it was adopted as a uniform for girls aged 12 to 16 in government schools in India. The Tribune adds that many states moved to the salwar kameez as school uniform, and that women in Tamil Nadu have shifted from sarees to it in recent decades.",
                ]},
                {"h": "Bottoms, kameez and dupatta: what changed", "paras": [
                    "The basic idea is a long tunic over loose trousers that narrow at the ankle, with a dupatta over the shoulders or head. Wikipedia lists many regional trousers, among them the Patiala salwar, which has many folds and takes its name from the city of Patiala, and the churidar, a close-fitting version. It also mentions dhoti shalwars as a modern equivalent of the loose Punjabi suthan.",
                    "The infopedia entry notes that kameez length has gone up and down with fashion, from mid-thigh to well below the knee, and that trouser cuffs have ranged from very wide to very narrow. The Tribune says the dupatta has changed from a wide, long cloth to a narrow modern one, and in some schools it was replaced by a koti, a sleeveless jacket.",
                ]},
                {"h": "What this means when you buy and style it", "bullets": [
                    "Pick the bottom for the occasion. Churidar is neat and good for work and travel. Patiala and dhoti salwar are roomy and comfortable but add volume, so keep the kameez simple.",
                    "Balance volume. Loose bottom with a fitted or straight kameez looks tidy. If both are voluminous, the outfit can feel heavy.",
                    "Check kameez length against your height and the bottom. Mid-thigh kameez with churidar looks different from a knee-length one with palazzo or straight pants.",
                    "Read the size chart for bust, waist and hip, and for churidar also the ankle opening and bottom length, so it does not bunch up or ride short.",
                    "The dupatta is optional today. A suit with a dupatta suits weddings and festivals, and many people skip it for office or college.",
                    "Fabric: cotton is easy for daily wear, georgette and chanderi-type blends suit parties. Read the fabric line in the listing.",
                    "Mix and match. A plain kameez with a contrast dupatta, or a printed kameez with plain bottoms, gives you more outfits from fewer pieces.",
                ]},
            ],
            "faq": [
                ("Is the salwar kameez only a Punjabi dress?", "It is traditionally linked with Punjab, and sources such as Singapore's infopedia call it the Punjabi suit. But it has spread across India and is worn in many regions today."),
                ("What is the difference between churidar and Patiala salwar?", "Churidar is a close-fitting trouser that gathers at the ankle. The Patiala salwar has many folds and is much fuller. Both go with a kameez."),
                ("Do I have to wear a dupatta with a salwar kameez?", "No. Traditionally it is part of the outfit, but today many women wear suits without one, especially for office or college. For weddings and festivals it adds a finished look."),
            ],
        },
        "hi": {
            "title": "सलवार कमीज़ का इतिहास: पंजाब और मुग़ल दौर से रोज़ के पहनावे तक",
            "label": "फ़ैशन इतिहास",
            "desc": "सलवार कमीज़ कहाँ से आई, भारत भर में कैसे फैली, चूड़ीदार, पटियाला और धोती सलवार का मतलब क्या है, और आज सूट खरीदते समय क्या देखें।",
            "card": "सलवार कमीज़ का सीधा-सादा इतिहास, और सही बॉटम व कमीज़ की लंबाई कैसे चुनें।",
            "intro": [
                "सलवार कमीज़ शायद आज भारत में सबसे ज़्यादा पहना जाने वाला आउटफ़िट है, स्कूल यूनिफ़ॉर्म से लेकर ऑफ़िस तक। इसकी कहानी जितना लोग सोचते हैं उससे पुरानी है, पर इतिहासकार हर तारीख़ पर एकमत नहीं हैं, इसलिए हम सिर्फ़ वही लिख रहे हैं जिस पर हमारे स्रोत सहमत हैं।",
                "हमने एक एनसाइक्लोपीडिया पेज, सिंगापुर की नेशनल लाइब्रेरी का इन्फ़ोपीडिया और द ट्रिब्यून का एक फ़ीचर पढ़ा। जहाँ ये अलग बातें कहते हैं या \"माना जाता है\" लिखते हैं, वहाँ हम भी वही लिख रहे हैं।",
            ],
            "sections": [
                {"h": "ये कहाँ से आई", "paras": [
                    "इन्फ़ोपीडिया इसे पंजाब क्षेत्र की महिलाओं का पारंपरिक पहनावा बताता है, इसीलिए इसे पंजाबी सूट भी कहते हैं। उसके मुताबिक माना जाता है कि ये मुग़लों के पहनावे से आई है। विकिपीडिया कहता है कि शलवार और कमीज़ को 13वीं सदी में उत्तरी दक्षिण एशिया में आने वाले मुसलमान लेकर आए, और ये भी जोड़ता है कि इस तरह की ढीली पतलूनें मध्य और पश्चिम एशिया समेत एक बड़े इलाके में पहनी जाती थीं।",
                    "शब्द भी यही इशारा करते हैं: कॉन्साइज़ ऑक्सफ़ोर्ड डिक्शनरी सलवार को फ़ारसी और कमीज़ को अरबी से जोड़ती है। ट्रिब्यून भी कहता है कि कमीज़ शब्द अरबी मूल का है।",
                    "एक सावधानी: विकिपीडिया बताता है कि कम से कम एक विद्वान, जे. पी. एस. उबेरोई, पंजाबी पहनावे को कुछ हद तक गढ़ी हुई परंपरा मानते हैं, यानी उसका कोई साफ़ और अटूट इतिहास नहीं। इसलिए बहुत पक्के लहजे वाली किसी भी उत्पत्ति की कहानी को सोच-समझकर लें।",
                ]},
                {"h": "भारत भर में कैसे फैली", "paras": [
                    "विकिपीडिया के अनुसार शुरू में ये मुस्लिम महिलाएँ पहनती थीं और धीरे-धीरे फैली, और बाद में कई हिंदू महिलाओं ने भी इसे अपनाया। ट्रिब्यून 19वीं सदी के लेखकों और ज़िला गज़ेटियर का हवाला देता है, जिनमें पंजाबी महिलाओं का पहनावा सुथन या पायजामा, छोटी कुर्ती और चादर या दुपट्टा बताया गया है।",
                    "20वीं सदी में ये पंजाब से बहुत आगे निकल गई। विकिपीडिया कहता है कि 1960 के दशक में हिंदी सिनेमा के ज़रिए भारत में इसकी लोकप्रियता बढ़ी, और बाद में ये पूरे उपमहाद्वीप में कॉलेज की लड़कियों का आम पहनावा बन गई। इन्फ़ोपीडिया के अनुसार 1980 के दशक से भारत के सरकारी स्कूलों में 12 से 16 साल की लड़कियों के लिए ये यूनिफ़ॉर्म बनी। ट्रिब्यून जोड़ता है कि कई राज्यों ने स्कूल यूनिफ़ॉर्म में सलवार कमीज़ अपनाई, और तमिलनाडु में पिछले दशकों में महिलाएँ साड़ी से इसकी ओर आई हैं।",
                ]},
                {"h": "बॉटम, कमीज़ और दुपट्टा: क्या बदला", "paras": [
                    "बुनियादी ढाँचा वही है: लंबी कमीज़, टखने पर सँकरी होती ढीली सलवार, और कंधों या सिर पर दुपट्टा। विकिपीडिया कई इलाकाई सलवारों की सूची देता है, जैसे पटियाला सलवार, जिसमें बहुत सारी चुन्नटें होती हैं और जिसका नाम पटियाला शहर पर है, और चूड़ीदार, जो तंग फ़िट होता है। वो धोती सलवार को ढीली पंजाबी सुथन का आज का रूप भी बताता है।",
                    "इन्फ़ोपीडिया के अनुसार कमीज़ की लंबाई फ़ैशन के साथ ऊपर-नीचे होती रही है, जाँघ के बीच से घुटने के काफ़ी नीचे तक, और पायचों की चौड़ाई भी बहुत चौड़ी से बहुत सँकरी तक रही है। ट्रिब्यून कहता है कि दुपट्टा चौड़े और लंबे कपड़े से आज के पतले दुपट्टे में बदल गया है, और कुछ स्कूलों में उसकी जगह कोटी, यानी बिना बाँह की जैकेट, ने ले ली।",
                ]},
                {"h": "खरीदते और पहनते समय इसका मतलब", "bullets": [
                    "मौके के हिसाब से बॉटम चुनें। चूड़ीदार साफ़-सुथरा है और ऑफ़िस व सफ़र में ठीक रहता है। पटियाला और धोती सलवार खुले और आरामदायक हैं, पर वॉल्यूम बढ़ाते हैं, इसलिए कमीज़ सादी रखें।",
                    "वॉल्यूम का संतुलन रखें। ढीले बॉटम के साथ फ़िटेड या सीधी कमीज़ सुथरी लगती है। दोनों ही भारी हों तो आउटफ़िट भारी लग सकता है।",
                    "कमीज़ की लंबाई अपनी हाइट और बॉटम के हिसाब से देखें। चूड़ीदार के साथ जाँघ तक की कमीज़ और पलाज़ो या सीधी पैंट के साथ घुटने तक की कमीज़ अलग लुक देती है।",
                    "साइज़ चार्ट में बस्ट, कमर और हिप देखें, और चूड़ीदार के लिए टखने का घेरा और बॉटम की लंबाई भी, ताकि वो सिकुड़े नहीं या छोटा न पड़े।",
                    "दुपट्टा आज वैकल्पिक है। शादी और त्योहार में दुपट्टे वाला सूट अच्छा लगता है, ऑफ़िस या कॉलेज के लिए कई लोग उसे छोड़ देती हैं।",
                    "कपड़ा: रोज़ के लिए सूती आसान है, पार्टी के लिए जॉर्जेट और चंदेरी जैसे ब्लेंड अच्छे हैं। लिस्टिंग में कपड़े की लाइन ज़रूर पढ़ें।",
                    "मिक्स-मैच करें। सादी कमीज़ के साथ अलग रंग का दुपट्टा, या प्रिंट वाली कमीज़ के साथ सादा बॉटम, कम पीस में ज़्यादा आउटफ़िट देता है।",
                ]},
            ],
            "faq": [
                ("क्या सलवार कमीज़ सिर्फ़ पंजाबी पहनावा है?", "पारंपरिक रूप से इसे पंजाब से जोड़ा जाता है, और सिंगापुर का इन्फ़ोपीडिया जैसे स्रोत इसे पंजाबी सूट कहते हैं। पर आज ये पूरे भारत में और कई इलाकों में पहनी जाती है।"),
                ("चूड़ीदार और पटियाला सलवार में क्या फ़र्क है?", "चूड़ीदार तंग फ़िट होता है और टखने पर सिकुड़ता है। पटियाला सलवार में बहुत चुन्नटें होती हैं और वो काफ़ी खुली होती है। दोनों कमीज़ के साथ पहनी जाती हैं।"),
                ("क्या सलवार कमीज़ के साथ दुपट्टा ज़रूरी है?", "नहीं। पारंपरिक रूप से ये आउटफ़िट का हिस्सा है, पर आज कई महिलाएँ इसके बिना पहनती हैं, ख़ासकर ऑफ़िस या कॉलेज में। शादी और त्योहार में दुपट्टा लुक पूरा करता है।"),
            ],
        },
    },
    {
        "slug": "republic-day-26-january-outfit-ideas-women",
        "date": "2026-12-25", "cat": "kurti", "photo": "u-white-blockprint-kurta",
        "photo_note": "illustrative",
        "links": [("Cotton kurta sets for women", "महिलाओं के कॉटन कुर्ता सेट", "cotton kurta set for women"),
                  ("White kurti for women", "सफ़ेद कुर्ती", "white kurti for women"),
                  ("Dupatta for kurta set", "कुर्ता सेट के लिए दुपट्टा", "dupatta for kurta set women")],
        "related": ["gift-ideas-for-women-under-500-1000-2000", "plain-kurta-set-four-ways", "colour-combinations-kurta-dupatta-jewellery", "winter-office-outfit-layering-women", "basant-panchami-yellow-outfit-ideas", "holi-white-outfit-guide", "kids-ethnic-wear-wedding-diwali-republic-day"],
        "en": {
            "title": "Republic Day outfit ideas for women: easy looks for 26 January",
            "label": "Seasonal style",
            "desc": "Simple 26 January outfit ideas for school, office and society events: white and saffron kurtas, tricolour dupattas, winter layers and comfortable footwear.",
            "card": "Republic Day looks that are comfortable in winter and not over the top.",
            "intro": [
                "Republic Day falls on 26 January, in the middle of winter in most of India. Flag hoisting is often early in the morning, so the outfit has to be warm, easy to sit and stand in, and neat enough for photos.",
                "You do not need a head-to-toe tricolour. A few small touches usually look better and are easier to wear again afterwards.",
            ],
            "sections": [
                {"h": "Easy colour ideas", "bullets": [
                    "White kurta or kurti with a saffron or green dupatta: clean, simple, and the dupatta can be reused with other outfits.",
                    "Saffron or orange kurta set with white bottoms: bright but still simple. Add a plain white or off-white dupatta.",
                    "Green kurta with white pants and a light orange accent, such as a stole or earrings.",
                    "A white saree or a plain saree with a coloured border works well for office or school functions. Keep the blouse simple.",
                    "If you prefer not to wear the colours, white, cream or any plain solid is always fine.",
                ]},
                {"h": "Make it work for a cold morning", "paras": [
                    "Wear a thin thermal under your kurta, and carry a plain shawl or stole that matches one of the colours. A white or cream cardigan or a neutral jacket goes with everything.",
                    "Choose socks with closed shoes or comfortable juttis if the ground may be damp. Avoid very thin sandals if you will stand outdoors for a long time.",
                ]},
                {"h": "Keep it simple and respectful", "paras": [
                    "Use the colours as accents, such as a dupatta, a stole, a bindi or a small piece of jewellery. Avoid printing the flag on clothes or wearing it as a garment, and keep any badge or small flag pin neat and properly placed.",
                    "Jewellery can stay light: small jhumkas or studs and a few bangles. Heavy earrings are tiring if you stand for a long time.",
                ]},
                {"h": "What to check before you buy", "bullets": [
                    "Order early. Delivery can slow down in the weeks before a holiday, so give yourself some time.",
                    "Check the fabric line. Cotton and cotton blends are comfortable for daytime functions, while thin synthetic fabric can feel cold in the morning.",
                    "Read the size chart and the colour description. White can be sheer, so check whether it needs a slip or inner.",
                    "Choose a dupatta in a colour you will reuse. A saffron or green dupatta works with many plain kurtas.",
                ]},
            ],
            "faq": [
                ("Do I have to wear saffron, white and green on Republic Day?", "No. It is a popular choice, but plain white, cream or any neat solid colour is fine. Use the tricolour as an accent if you like."),
                ("What should I wear if I will stand outside in the morning?", "A kurta with a thermal underneath, a shawl or jacket, closed footwear and socks. Keep the outfit simple so you are not adjusting it all morning."),
                ("Can I reuse the outfit after Republic Day?", "Yes, if you choose plain pieces. A white kurti, a plain dupatta in saffron or green and a neutral jacket can be worn many other times."),
            ],
        },
        "hi": {
            "title": "गणतंत्र दिवस पर महिलाओं के आउटफ़िट: 26 जनवरी के आसान लुक",
            "label": "मौसमी स्टाइल",
            "desc": "स्कूल, ऑफ़िस और सोसाइटी के कार्यक्रमों के लिए 26 जनवरी के आसान आउटफ़िट: सफ़ेद और केसरिया कुर्ते, तिरंगे रंग के दुपट्टे, सर्दी की लेयरिंग और आरामदायक फ़ुटवियर।",
            "card": "सर्दी में आरामदायक और ज़्यादा भड़कीले नहीं, ऐसे गणतंत्र दिवस लुक।",
            "intro": [
                "गणतंत्र दिवस 26 जनवरी को आता है, जो भारत के ज़्यादातर हिस्सों में सर्दी के बीच पड़ता है। झंडा फहराना अक्सर सुबह जल्दी होता है, इसलिए आउटफ़िट गरम हो, बैठने-खड़े होने में आरामदायक हो और फ़ोटो में सुथरा दिखे।",
                "सिर से पाँव तक तिरंगा पहनना ज़रूरी नहीं। कुछ छोटे रंग-स्पर्श अक्सर बेहतर लगते हैं और बाद में दोबारा पहनना भी आसान रहता है।",
            ],
            "sections": [
                {"h": "आसान रंग आइडिया", "bullets": [
                    "सफ़ेद कुर्ता या कुर्ती के साथ केसरिया या हरा दुपट्टा: साफ़, सादा, और दुपट्टा दूसरे आउटफ़िट के साथ भी चल जाता है।",
                    "केसरिया या नारंगी कुर्ता सेट के साथ सफ़ेद बॉटम: चटक लेकिन सादा। साथ में सादा सफ़ेद या ऑफ़-व्हाइट दुपट्टा लें।",
                    "हरा कुर्ता, सफ़ेद पैंट और हल्का नारंगी टच, जैसे स्टोल या कान की बालियाँ।",
                    "ऑफ़िस या स्कूल के कार्यक्रम के लिए सफ़ेद साड़ी, या रंगीन बॉर्डर वाली सादी साड़ी अच्छी लगती है। ब्लाउज़ सादा रखें।",
                    "अगर रंग नहीं पहनने हैं तो सफ़ेद, क्रीम या कोई भी सादा एक रंग हमेशा ठीक रहता है।",
                ]},
                {"h": "ठंडी सुबह के लिए तैयारी", "paras": [
                    "कुर्ते के नीचे पतला थर्मल पहनें, और किसी एक रंग से मिलती सादी शॉल या स्टोल साथ रखें। सफ़ेद या क्रीम कार्डिगन या न्यूट्रल जैकेट हर चीज़ के साथ चल जाती है।",
                    "अगर ज़मीन गीली हो सकती है तो मोज़े के साथ बंद जूते या आरामदायक जूतियाँ पहनें। अगर देर तक बाहर खड़ा रहना है तो बहुत पतली चप्पलों से बचें।",
                ]},
                {"h": "सादा और सम्मानजनक रखें", "paras": [
                    "रंगों को छोटे टच की तरह इस्तेमाल करें, जैसे दुपट्टा, स्टोल, बिंदी या छोटा गहना। कपड़ों पर झंडे की छपाई या उसे पहनावे की तरह पहनने से बचें, और कोई बैज या छोटा झंडा पिन लगाएँ तो उसे सलीके से और सही जगह लगाएँ।",
                    "गहने हल्के रखें: छोटे झुमके या स्टड और कुछ चूड़ियाँ। देर तक खड़े रहना हो तो भारी बालियाँ थका देती हैं।",
                ]},
                {"h": "खरीदने से पहले क्या देखें", "bullets": [
                    "जल्दी ऑर्डर करें। छुट्टी से पहले के हफ़्तों में डिलीवरी धीमी हो सकती है, इसलिए थोड़ा समय हाथ में रखें।",
                    "कपड़े की लाइन देखें। सूती और सूती ब्लेंड दिन के कार्यक्रम के लिए आरामदायक हैं, जबकि पतला सिंथेटिक कपड़ा सुबह ठंडा लग सकता है।",
                    "साइज़ चार्ट और रंग का विवरण पढ़ें। सफ़ेद कपड़ा पारदर्शी हो सकता है, इसलिए देखें कि अंदर स्लिप या इनर चाहिए या नहीं।",
                    "ऐसे रंग का दुपट्टा लें जिसे आप दोबारा पहनेंगी। केसरिया या हरा दुपट्टा कई सादे कुर्तों के साथ चलता है।",
                ]},
            ],
            "faq": [
                ("क्या गणतंत्र दिवस पर केसरिया, सफ़ेद और हरा पहनना ज़रूरी है?", "नहीं। ये लोकप्रिय चुनाव है, पर सादा सफ़ेद, क्रीम या कोई भी सुथरा एक रंग भी ठीक है। चाहें तो तिरंगे रंग छोटे टच की तरह रखें।"),
                ("अगर सुबह बाहर खड़ा रहना हो तो क्या पहनें?", "नीचे थर्मल के साथ कुर्ता, ऊपर शॉल या जैकेट, मोज़े के साथ बंद फ़ुटवियर। आउटफ़िट सादा रखें ताकि पूरी सुबह उसे ठीक न करना पड़े।"),
                ("क्या गणतंत्र दिवस के बाद आउटफ़िट दोबारा पहन सकती हैं?", "हाँ, अगर आप सादे पीस चुनें। सफ़ेद कुर्ती, केसरिया या हरा सादा दुपट्टा और न्यूट्रल जैकेट बाद में कई मौकों पर पहने जा सकते हैं।"),
            ],
        },
    },
    {
        "slug": "kurta-kurti-history-ancient-to-modern",
        "date": "2026-12-26", "cat": "kurti", "photo": "u-cream-printed-kurta",
        "photo_note": "illustrative",
        "links": [("Kurtis for women", "महिलाओं की कुर्ती", "kurti for women"),
                  ("Kurta sets with bottoms", "बॉटम के साथ कुर्ता सेट", "kurta set for women"),
                  ("Straight cut kurtis", "स्ट्रेट कट कुर्ती", "straight kurti for women")],
        "related": ["salwar-kameez-history-ancient-to-modern", "kurti-neckline-sleeve-guide", "plain-kurta-set-four-ways", "fabric-guide-cotton-rayon-georgette"],
        "en": {
            "title": "History of the kurta and kurti: from tunic to everyday wear",
            "label": "Fashion history",
            "desc": "Where the kurta comes from, how the Mughal court shaped it, what Lucknowi, Bhopali and kalidar mean, how the short kurti arrived, and what to check when you buy one.",
            "card": "Kurta and kurti history, plainly told, with tips on cut, length and fabric.",
            "intro": [
                "The kurta is in almost every Indian wardrobe, and the kurti is probably the most searched piece of clothing on this site. Its history is long, but historians do not agree on every date, so we only write what our sources agree on.",
                "We read an encyclopaedia entry (Wikipedia), a long feature on Homegrown and an article on IMP (a museum-style textile resource). Where they differ, we say so.",
            ],
            "sections": [
                {"h": "Where it comes from", "paras": [
                    "The English word comes from Urdu and Persian, where kurta means a tunic or a long loose shirt. Wikipedia traces the garment to the tunics worn by nomadic people of Central Asia in the late-ancient or early-medieval period. IMP likewise says it was probably inspired by a Central Asian tunic.",
                    "The sources differ on how it reached India. Wikipedia and Homegrown point to stitched clothing arriving from Central Asia and Persia over many centuries, with a big wave after the late 12th century. IMP stresses the Mughals. Both ideas can be true: stitched tunics came in stages, and the Mughal court made them fashionable.",
                ]},
                {"h": "The Mughal court and the kurta-pyjama", "paras": [
                    "Homegrown says kurta and pyjama became royal attire and that many variations were created in the Mughal period, with different bottoms such as churidar, salwar and gharara. Wikipedia says the Mughal court set the model for a refined, decorative urban costume that included the kurta, pyjama and salwar.",
                    "IMP adds that by the 18th century the kurta had become a garment worn on its own, and describes a style that was fitted on top and flared below the waist with gored panels and side slits.",
                ]},
                {"h": "Regional kurtas you will still see", "bullets": [
                    "Lucknowi: Today the name usually means a straight kurta with chikan embroidery, which is a speciality of Lucknow.",
                    "Kalidar: A kurta made of many panels, which gives a flare. It is worn by both men and women.",
                    "Bhopali: Known for pleats and a flowing, skirt-like fall. Our sources disagree on the exact length and pleat position, so go by the product photo rather than the name.",
                    "Hyderabadi: Wikipedia describes a short, traditionally white top with a keyhole neck.",
                    "Straight-cut: The plain, simple kurta. In Bangladesh, West Bengal and Assam it is called a panjabi.",
                ]},
                {"h": "How the kurti arrived", "paras": [
                    "Wikipedia says that in modern usage a short kurta for women is called a kurti, and that it was reinvented for women who had begun to wear jeans and trousers, with a version that covers the hips. IMP describes the kurti as much shorter than the kurta, often ending just below the waist. The sources give no exact year, and the older meaning of the word kurti also differs between them, so we do not give a date.",
                    "What they agree on is the result: kurtas and kurtis are now worn by men and women, in cotton, silk, linen and rayon, with churidars, salwars, palazzos, jeans or leggings.",
                ]},
                {"h": "What this means when you buy one", "bullets": [
                    "Length: A short kurti works with jeans, leggings and trousers. A knee-length or longer kurta needs a straight or churidar bottom to look balanced.",
                    "Cut: Straight cuts are easy for daily wear. Kalidar and flared cuts give movement but need more fabric, so check that the hem does not feel heavy.",
                    "Fabric: Cotton is easy in summer and for daily use. In winter look for a warmer blend or layer a jacket. Our fabric guide explains the common choices.",
                    "Embroidery: Chikan and other fine work look best on soft fabric. Hand-wash gently and dry in shade.",
                    "Fit: Check the shoulder and bust measurements on the size chart, since the kurti is a straight shape and a tight shoulder shows quickly.",
                ]},
            ],
            "faq": [
                ("What is the difference between a kurta and a kurti?", "In modern use a kurti is the shorter, usually women's version, often ending near the hip or knee. A kurta is longer, and is worn by men and women. Brands use the words loosely, so check the length in the size chart."),
                ("What does kalidar mean?", "It means a kurta made of several panels sewn together, which makes the lower part flare. Check the product photo for how much flare you get."),
                ("Which bottom goes best with a kurti?", "Leggings, churidar or straight pants suit most kurtis. Jeans work with shorter ones. A very flared kurta looks neat with a slim bottom."),
            ],
        },
        "hi": {
            "title": "कुर्ता और कुर्ती का इतिहास: ट्यूनिक से रोज़ के पहनावे तक",
            "label": "फ़ैशन इतिहास",
            "desc": "कुर्ता कहाँ से आया, मुग़ल दरबार ने उसे कैसे गढ़ा, लखनवी, भोपाली और कलीदार का मतलब, छोटी कुर्ती कैसे आई, और खरीदते समय क्या देखें।",
            "card": "कुर्ता और कुर्ती का इतिहास सरल भाषा में, कट, लंबाई और कपड़े की टिप्स के साथ।",
            "intro": [
                "कुर्ता लगभग हर भारतीय अलमारी में मिलता है, और कुर्ती शायद इस साइट पर सबसे ज़्यादा खोजा जाने वाला कपड़ा है। इसका इतिहास लंबा है, पर इतिहासकार हर तारीख़ पर एकमत नहीं हैं, इसलिए हम वही लिखते हैं जिस पर हमारे स्रोत सहमत हैं।",
                "हमने एक एनसाइक्लोपीडिया प्रविष्टि (विकिपीडिया), Homegrown का एक लंबा लेख और IMP का एक लेख (टेक्सटाइल पर म्यूज़ियम जैसा संसाधन) पढ़ा। जहाँ वो अलग बात कहते हैं, वहाँ हमने ये साफ़ लिखा है।",
            ],
            "sections": [
                {"h": "ये कहाँ से आया", "paras": [
                    "अंग्रेज़ी का शब्द उर्दू और फ़ारसी से आया है, जहाँ कुर्ता यानी ट्यूनिक या लंबी ढीली कमीज़। विकिपीडिया इसकी जड़ें मध्य एशिया के घुमंतू लोगों के ट्यूनिक में बताता है, जो देर-प्राचीन या शुरुआती-मध्यकालीन दौर के थे। IMP भी कहता है कि ये शायद मध्य एशिया के किसी ट्यूनिक से प्रेरित है।",
                    "भारत कैसे पहुँचा, इस पर स्रोत अलग हैं। विकिपीडिया और Homegrown कहते हैं कि सिले हुए कपड़े सदियों में मध्य एशिया और फ़ारस से आए, और 12वीं सदी के आख़िर के बाद बड़ी लहर आई। IMP मुग़लों पर ज़ोर देता है। दोनों बातें सही हो सकती हैं: सिले हुए ट्यूनिक चरणों में आए, और मुग़ल दरबार ने उन्हें फ़ैशन बनाया।",
                ]},
                {"h": "मुग़ल दरबार और कुर्ता-पायजामा", "paras": [
                    "Homegrown के अनुसार कुर्ता-पायजामा शाही पोशाक बना और मुग़ल दौर में इसके कई रूप बने, अलग-अलग बॉटम के साथ जैसे चूड़ीदार, सलवार और ग़रारा। विकिपीडिया कहता है कि मुग़ल दरबार ने सुसंस्कृत, सजावटी शहरी पोशाक का नमूना तय किया, जिसमें कुर्ता, पायजामा और सलवार शामिल थे।",
                    "IMP जोड़ता है कि 18वीं सदी तक कुर्ता अकेले पहनी जाने वाली पोशाक बन चुका था, और वो ऊपर से फिटेड तथा कमर के नीचे कलियों और साइड स्लिट के साथ फैला हुआ होता था।",
                ]},
                {"h": "क्षेत्रीय कुर्ते जो आज भी दिखते हैं", "bullets": [
                    "लखनवी: आज इसका मतलब आम तौर पर चिकनकारी वाला सीधा कुर्ता है, और चिकन लखनऊ की ख़ासियत है।",
                    "कलीदार: कई कलियों (पैनल) से बना कुर्ता, जिससे घेर बनता है। इसे पुरुष और महिलाएँ दोनों पहनते हैं।",
                    "भोपाली: प्लीट्स और बहते, स्कर्ट जैसे गिराव के लिए जाना जाता है। लंबाई और प्लीट्स की जगह पर हमारे स्रोत अलग हैं, इसलिए नाम से ज़्यादा प्रोडक्ट की फ़ोटो देखें।",
                    "हैदराबादी: विकिपीडिया इसे छोटा, पारंपरिक रूप से सफ़ेद टॉप बताता है जिसमें की-होल नेक होती है।",
                    "स्ट्रेट कट: सादा, सीधा कुर्ता। बांग्लादेश, पश्चिम बंगाल और असम में इसे पंजाबी कहते हैं।",
                ]},
                {"h": "कुर्ती कैसे आई", "paras": [
                    "विकिपीडिया के अनुसार आज के चलन में महिलाओं का छोटा कुर्ता कुर्ती कहलाता है, और उन महिलाओं के लिए नए सिरे से बना जो जींस और ट्राउज़र पहनने लगी थीं, ऐसा रूप जो हिप्स को ढके। IMP कुर्ती को कुर्ते से काफ़ी छोटा बताता है, जो अक्सर कमर के ठीक नीचे ख़त्म होती है। स्रोत कोई सटीक साल नहीं देते, और \"कुर्ती\" शब्द का पुराना मतलब भी उनमें अलग है, इसलिए हम कोई तारीख़ नहीं लिख रहे।",
                    "जिस पर वो सहमत हैं वो नतीजा है: कुर्ता और कुर्ती आज पुरुष और महिलाएँ दोनों पहनते हैं, कॉटन, सिल्क, लिनन और रेयॉन में, चूड़ीदार, सलवार, पलाज़ो, जींस या लेगिंग के साथ।",
                ]},
                {"h": "खरीदते समय इसका मतलब", "bullets": [
                    "लंबाई: छोटी कुर्ती जींस, लेगिंग और ट्राउज़र के साथ जँचती है। घुटने तक या उससे लंबे कुर्ते के साथ सीधा या चूड़ीदार बॉटम बैलेंस देता है।",
                    "कट: स्ट्रेट कट रोज़ के लिए आसान हैं। कलीदार और घेरदार कट में मूवमेंट मिलता है पर कपड़ा ज़्यादा लगता है, इसलिए देखें कि हेम भारी न लगे।",
                    "कपड़ा: गर्मी और रोज़ के लिए कॉटन आसान है। सर्दी में गर्म ब्लेंड देखें या ऊपर जैकेट पहनें। हमारी फ़ैब्रिक गाइड में आम विकल्प समझाए हैं।",
                    "कढ़ाई: चिकन और बारीक काम नरम कपड़े पर अच्छा लगता है। हल्के हाथ से धोएँ और छाँव में सुखाएँ।",
                    "फिटिंग: साइज़ चार्ट में कंधे और बस्ट का नाप देखें, क्योंकि कुर्ती सीधी शेप की होती है और तंग कंधा तुरंत दिखता है।",
                ]},
            ],
            "faq": [
                ("कुर्ता और कुर्ती में क्या फ़र्क़ है?", "आज के चलन में कुर्ती छोटा, आम तौर पर महिलाओं का रूप है, जो हिप या घुटने के पास ख़त्म होता है। कुर्ता लंबा होता है और पुरुष-महिला दोनों पहनते हैं। ब्रांड ये शब्द ढीले ढंग से इस्तेमाल करते हैं, इसलिए साइज़ चार्ट में लंबाई देखें।"),
                ("कलीदार का मतलब क्या है?", "यानी कई पैनल जोड़कर बना कुर्ता, जिससे नीचे का हिस्सा फैलता है। कितना घेर मिलेगा, ये प्रोडक्ट की फ़ोटो में देखें।"),
                ("कुर्ती के साथ कौन-सा बॉटम सबसे अच्छा लगता है?", "ज़्यादातर कुर्तियों के साथ लेगिंग, चूड़ीदार या स्ट्रेट पैंट जँचते हैं। छोटी कुर्ती के साथ जींस चलती है। बहुत घेरदार कुर्ती के साथ स्लिम बॉटम साफ़-सुथरा लगता है।"),
            ],
        },
    },
    {
        "slug": "get-the-look-jab-we-met-geet-patiala-kurti",
        "date": "2026-12-26", "cat": "kurti", "photo": "u-pink-kurta-set",
        "photo_note": "illustrative",
        "links": [("Patiala salwar suits", "पटियाला सलवार सूट", "patiala salwar suit for women"),
                  ("Juttis for women", "महिलाओं की जुत्ती", "jutti for women"),
                  ("Printed scarves and stoles", "प्रिंटेड स्कार्फ़ और स्टोल", "printed scarf for women")],
        "related": ["kurta-kurti-history-ancient-to-modern", "salwar-kameez-history-ancient-to-modern", "jutti-size-fit-break-in", "colour-combinations-kurta-dupatta-jewellery"],
        "en": {
            "title": "Get the look: Geet's patiala and short kurti from Jab We Met",
            "label": "Get the look",
            "desc": "Recreate the bright patiala and short kurti look from Jab We Met on a budget: colours, juttis, a scarf, a backpack and easy styling for winter.",
            "card": "Bright patiala, short kurti, jutti and a scarf: the Geet look in simple steps.",
            "intro": [
                "Jab We Met came out in 2007, and fashion writers still bring up the character Geet's wardrobe. ELLE India credits designer Manish Malhotra for the patiala salwars and short kurtas, and a SheThePeople column describes bright colours, a colourful scarf, juttis and a backpack.",
                "This is not about copying a costume piece by piece. It is about the idea: a bright patiala, a short kurti and easy accessories you can wear to college, a trip or a casual family event.",
            ],
            "sections": [
                {"h": "What makes the look", "bullets": [
                    "Patiala salwar: The wide, pleated bottom is the centre of the look. It gives movement and is comfortable for walking and travel.",
                    "Short kurti: Hip-length or a little longer, in a plain or lightly printed fabric, so the patiala stays the hero.",
                    "Bright colour: The column describes electric pink, yellow and blue. Pick one bold colour for the bottom and keep the top simpler or in white.",
                    "Juttis and a scarf: Flat juttis for comfort and a colourful scarf or dupatta around the neck.",
                    "A backpack: Easy for college or travel days, and it keeps the look casual.",
                ]},
                {"h": "How to put it together", "bullets": [
                    "Choose one bright patiala and a plain or small-print short kurti in white, cream or a soft shade that does not fight the colour.",
                    "Keep the scarf in a second colour that appears in the kurti print, or pick a neutral one.",
                    "Wear flat juttis. Read our jutti size and break-in guide first so your feet stay comfortable.",
                    "Keep jewellery small: studs or small jhumkas, and a thin bangle or two.",
                    "Fold the dupatta or scarf neatly rather than letting it trail, since patiala pleats and long travel days do not mix well with loose ends.",
                ]},
                {"h": "Making it work in winter", "paras": [
                    "The original look is bright and light, so for cold days add a plain cardigan, a denim or quilted jacket, or a shrug in a neutral colour over the kurti. A thin thermal underneath keeps you warm without adding bulk to the patiala, which already has a lot of fabric.",
                    "Keep the layers in neutral shades such as grey, black, beige or white, so the bright patiala still stands out.",
                ]},
                {"h": "A simple shopping list", "bullets": [
                    "One patiala salwar in a bold colour, with a matching or contrast dupatta if you like.",
                    "One plain or lightly printed short kurti in a neutral shade.",
                    "A pair of flat juttis and a printed scarf.",
                    "A neutral cardigan or jacket for winter, and a small backpack.",
                ]},
            ],
            "faq": [
                ("Which kurti length goes best with a patiala?", "A short or hip-length kurti works well because the patiala already has volume. A very long kurta with a patiala can look heavy unless it is straight and light."),
                ("Can I wear this look in winter?", "Yes. Add a plain jacket or cardigan in a neutral shade, wear a thin thermal underneath and keep the patiala as the one bright piece."),
                ("Is a patiala comfortable for travel?", "Usually yes, because it is loose and easy to walk in. Pick a soft fabric such as cotton or a cotton blend and check that the waist is comfortable for long hours."),
            ],
        },
        "hi": {
            "title": "गेट द लुक: जब वी मेट की गीत वाला पटियाला और छोटी कुर्ती",
            "label": "गेट द लुक",
            "desc": "जब वी मेट वाला चटक पटियाला और छोटी कुर्ती का लुक कम बजट में बनाएँ: रंग, जुत्ती, स्कार्फ़, बैकपैक और सर्दी के लिए आसान स्टाइलिंग।",
            "card": "चटक पटियाला, छोटी कुर्ती, जुत्ती और स्कार्फ़: गीत वाला लुक आसान स्टेप्स में।",
            "intro": [
                "जब वी मेट 2007 में आई थी, और फ़ैशन लेखक आज भी किरदार गीत की वार्डरोब का ज़िक्र करते हैं। ELLE इंडिया पटियाला सलवार और छोटे कुर्तों का श्रेय डिज़ाइनर मनीष मल्होत्रा को देता है, और SheThePeople के एक कॉलम में चटक रंग, रंगीन स्कार्फ़, जुत्ती और बैकपैक का ज़िक्र है।",
                "बात हर पीस की हूबहू नक़ल की नहीं है। बात उस आइडिया की है: चटक पटियाला, छोटी कुर्ती और आसान एक्सेसरीज़, जो आप कॉलेज, ट्रिप या कैज़ुअल पारिवारिक मौक़े पर पहन सकें।",
            ],
            "sections": [
                {"h": "लुक किससे बनता है", "bullets": [
                    "पटियाला सलवार: चौड़ा, प्लीट्स वाला बॉटम लुक का केंद्र है। इसमें मूवमेंट मिलता है और चलने-घूमने में आराम रहता है।",
                    "छोटी कुर्ती: हिप तक या थोड़ी लंबी, सादे या हल्के प्रिंट के कपड़े में, ताकि पटियाला ही हीरो रहे।",
                    "चटक रंग: कॉलम में इलेक्ट्रिक पिंक, पीले और नीले रंग का ज़िक्र है। बॉटम के लिए एक गहरा चटक रंग चुनें और ऊपर का हिस्सा सादा या सफ़ेद रखें।",
                    "जुत्ती और स्कार्फ़: आराम के लिए फ़्लैट जुत्ती और गले में रंगीन स्कार्फ़ या दुपट्टा।",
                    "बैकपैक: कॉलेज या सफ़र के दिनों के लिए आसान, और लुक को कैज़ुअल रखता है।",
                ]},
                {"h": "इसे कैसे बनाएँ", "bullets": [
                    "एक चटक पटियाला चुनें और उसके साथ सफ़ेद, क्रीम या हल्के शेड की सादी या छोटे प्रिंट वाली छोटी कुर्ती, जो रंग से टकराए नहीं।",
                    "स्कार्फ़ दूसरे रंग का रखें जो कुर्ती के प्रिंट में हो, या न्यूट्रल चुनें।",
                    "फ़्लैट जुत्ती पहनें। पहले हमारी जुत्ती साइज़ और ब्रेक-इन गाइड पढ़ लें ताकि पैर आराम में रहें।",
                    "ज्वेलरी छोटी रखें: स्टड या छोटे झुमके, और एक-दो पतली चूड़ियाँ।",
                    "दुपट्टा या स्कार्फ़ सलीक़े से मोड़कर रखें, खुला लटकता न छोड़ें, क्योंकि पटियाला की प्लीट्स और लंबा सफ़र ढीले सिरों के साथ ठीक नहीं बैठते।",
                ]},
                {"h": "सर्दी में कैसे निभाएँ", "paras": [
                    "असली लुक चटक और हल्का है, इसलिए ठंडे दिनों में कुर्ती के ऊपर न्यूट्रल रंग का सादा कार्डिगन, डेनिम या क्विल्टेड जैकेट, या श्रग डालें। नीचे पतला थर्मल गर्माहट देता है और पटियाला में, जिसमें पहले से काफ़ी कपड़ा होता है, भारीपन नहीं बढ़ाता।",
                    "लेयर्स ग्रे, काले, बेज या सफ़ेद जैसे न्यूट्रल शेड में रखें, ताकि चटक पटियाला फिर भी उभरकर दिखे।",
                ]},
                {"h": "खरीदारी की सरल सूची", "bullets": [
                    "गहरे चटक रंग में एक पटियाला सलवार, चाहें तो मैचिंग या कॉन्ट्रास्ट दुपट्टे के साथ।",
                    "न्यूट्रल शेड में एक सादी या हल्के प्रिंट की छोटी कुर्ती।",
                    "फ़्लैट जुत्ती की एक जोड़ी और एक प्रिंटेड स्कार्फ़।",
                    "सर्दी के लिए न्यूट्रल कार्डिगन या जैकेट, और एक छोटा बैकपैक।",
                ]},
            ],
            "faq": [
                ("पटियाला के साथ कितनी लंबी कुर्ती अच्छी लगती है?", "छोटी या हिप तक की कुर्ती अच्छी लगती है, क्योंकि पटियाला में पहले से घेर होता है। बहुत लंबा कुर्ता पटियाला के साथ भारी लग सकता है, जब तक वो सीधा और हल्का न हो।"),
                ("क्या ये लुक सर्दी में पहन सकते हैं?", "हाँ। न्यूट्रल शेड की सादी जैकेट या कार्डिगन डालें, नीचे पतला थर्मल पहनें और पटियाला को अकेला चटक पीस रहने दें।"),
                ("क्या सफ़र में पटियाला आरामदायक रहता है?", "आम तौर पर हाँ, क्योंकि वो ढीला होता है और चलने में आसान। कॉटन या कॉटन ब्लेंड जैसा नरम कपड़ा चुनें और देखें कि कमर लंबे समय तक आरामदायक रहे।"),
            ],
        },
    },
    {
        "slug": "gift-ideas-for-women-under-500-1000-2000",
        "date": "2026-12-26", "cat": "jhumka", "photo": "g-winter",
        "links": [("Gift sets for women", "महिलाओं के लिए गिफ़्ट सेट", "gift set for women"),
                  ("Jewellery gift box", "ज्वेलरी गिफ़्ट बॉक्स", "jewellery gift box for women"),
                  ("Woollen shawl for gifting", "तोहफ़े के लिए ऊनी शॉल", "women woollen shawl gift")],
        "related": ["lohri-makar-sankranti-outfit-ideas", "republic-day-26-january-outfit-ideas-women", "artificial-jewellery-care-storage", "valentines-day-outfit-ideas-indian-fusion", "gift-ideas-for-husband-father-under-500-1000-2000"],
        "en": {
            "title": "Gift ideas for women under ₹500, ₹1,000 and ₹2,000",
            "label": "Gift guide",
            "desc": "Gift ideas for your wife, sister, mother or a friend at three budgets, for Lohri, Republic Day or a January birthday, and how to pick a gift that needs no size.",
            "card": "Simple gift ideas at three budgets, and how to pick one she will actually use.",
            "intro": [
                "January brings Lohri and Makar Sankranti, the Republic Day holiday, and for many families a wedding or a birthday too. A small, thoughtful gift for your wife, sister, mother or a friend does not need a big budget. It needs a little thought about what she already wears.",
                "Below are ideas at three budgets. Each button opens an Amazon search in that price range, so you can compare designs and read reviews before you choose. These are general ideas, not tested products, so check the details on the product page.",
            ],
            "sections": [
                {"h": "Start with what she already uses", "paras": [
                    "Look at what she reaches for most: oxidised or gold-tone jewellery, bright or soft colours, kurtis or western wear. A gift that fits her existing style gets used. A gift that needs a new outfit to go with it often stays in the box.",
                    "Gifts that need no size are the safest: earrings, stoles, shawls, bags, watches and jewellery boxes. Clothes and footwear make lovely gifts only when you know her size, or when the seller allows an easy exchange.",
                ]},
                {"h": "Under ₹500", "bullets": [
                    "Oxidised jhumkas: They go with kurtis, cotton sarees and even jeans, and most women wear them often. Pick a light pair if she has sensitive ears.",
                    "A printed stole or dupatta: Easy to add to a plain kurta set. Choose a colour that appears in clothes she already owns.",
                    "A potli bag: Useful for weddings and festivals, and it needs no size.",
                    "Hair accessories: A set of claw clips or hair pins is small but used every day.",
                    "A jewellery organiser: Helps keep earrings in pairs and stops artificial pieces from tangling.",
                ]},
                {"h": "₹500 to ₹1,000", "bullets": [
                    "A woollen shawl or stole: A good winter gift that works over a suit, a saree or a coat.",
                    "A cotton kurti: Only if you know her size. A plain or lightly printed one is easiest to style.",
                    "Juttis: Comfortable for functions and everyday wear. Check the size chart carefully, because jutti sizes can vary between brands.",
                    "A sling bag: Handy for markets and outings, and it keeps both hands free.",
                    "Gold-tone or kundan jhumkas: A dressier pair for weddings and festivals.",
                ]},
                {"h": "₹1,000 to ₹2,000", "bullets": [
                    "A women's analog watch: A simple dial and a comfortable strap suit office and family events alike.",
                    "A kurta set with dupatta: A complete outfit she can wear right away, if you are sure of the size.",
                    "An office or college tote: A zip on top and an inner pocket make it useful every day.",
                    "A woollen cardigan: Works over kurtis and western wear through the winter.",
                    "A jewellery set with earrings: Pick the metal tone she usually wears, gold-tone or oxidised.",
                ]},
                {"h": "Before you order", "bullets": [
                    "Check the return and exchange window, and whether the seller allows an exchange for size.",
                    "Order a few days before the festival or birthday. Deliveries can take longer around holidays.",
                    "Read the product details for material, size and what is included in the box.",
                    "Look at customer photos where you can. Studio photos can change how a colour looks.",
                    "If the checkout offers gift wrap or a gift message, you can add it there.",
                ]},
            ],
            "faq": [
                ("What is a safe gift if I do not know her size?", "Jewellery, a stole or shawl, a bag, a watch or a jewellery box. None of these needs a size, and they suit most styles."),
                ("Is jewellery a good gift for a mother or mother-in-law?", "Yes, if it matches what she already wears. Many prefer a lighter, everyday pair of earrings or a simple set over a very heavy piece."),
                ("Can I gift clothes for Lohri or Republic Day?", "Yes. A warm kurta set, a shawl or a white or saffron dupatta fits both days. For clothes, choose a seller that allows easy size exchange."),
            ],
        },
        "hi": {
            "title": "महिलाओं के लिए ₹500, ₹1,000 और ₹2,000 तक के तोहफ़े",
            "label": "गिफ़्ट गाइड",
            "desc": "पत्नी, बहन, माँ या सहेली के लिए तीन बजट में तोहफ़ों के आइडिया, लोहड़ी, गणतंत्र दिवस या जनवरी के जन्मदिन के लिए, और बिना साइज़ वाला तोहफ़ा कैसे चुनें।",
            "card": "तीन बजट में आसान तोहफ़े, और ऐसा तोहफ़ा कैसे चुनें जो सच में इस्तेमाल हो।",
            "intro": [
                "जनवरी में लोहड़ी और मकर संक्रांति आती है, गणतंत्र दिवस की छुट्टी होती है, और कई परिवारों में शादी या जन्मदिन भी। पत्नी, बहन, माँ या सहेली के लिए छोटे और सोच-समझकर दिए गए तोहफ़े के लिए बड़ा बजट ज़रूरी नहीं। बस यह देखना होता है कि वो पहले से क्या पहनती हैं।",
                "नीचे तीन बजट के हिसाब से आइडिया हैं। हर बटन उसी दाम की रेंज में अमेज़न सर्च खोलता है, ताकि आप डिज़ाइन देख सकें और रिव्यू पढ़कर चुन सकें। ये आम आइडिया हैं, आज़माए हुए प्रोडक्ट नहीं, इसलिए प्रोडक्ट पेज पर पूरी जानकारी देख लें।",
            ],
            "sections": [
                {"h": "पहले देखें कि वो क्या इस्तेमाल करती हैं", "paras": [
                    "देखें कि वो सबसे ज़्यादा क्या पहनती हैं: ऑक्सीडाइज़्ड या गोल्ड-टोन ज्वेलरी, चटक या हल्के रंग, कुर्ती या वेस्टर्न कपड़े। जो तोहफ़ा उनके मौजूदा स्टाइल से मेल खाता है, वही इस्तेमाल होता है। जिसके साथ पहनने के लिए नया आउटफ़िट चाहिए, वो अक्सर डिब्बे में ही रह जाता है।",
                    "जिन तोहफ़ों में साइज़ नहीं लगता, वो सबसे सुरक्षित हैं: ईयररिंग, स्टोल, शॉल, बैग, घड़ी और ज्वेलरी बॉक्स। कपड़े और फुटवियर तभी अच्छे तोहफ़े हैं जब आपको साइज़ पता हो, या सेलर आसानी से बदलने देता हो।",
                ]},
                {"h": "₹500 तक", "bullets": [
                    "ऑक्सीडाइज़्ड झुमके: कुर्ती, कॉटन साड़ी और जींस, सबके साथ जँचते हैं और ज़्यादातर महिलाएँ इन्हें अक्सर पहनती हैं। अगर कान नाज़ुक हैं तो हल्की जोड़ी चुनें।",
                    "प्रिंटेड स्टोल या दुपट्टा: सादे कुर्ता सेट के साथ आसानी से जुड़ जाता है। ऐसा रंग चुनें जो उनके मौजूदा कपड़ों में हो।",
                    "पोटली बैग: शादी और त्योहार में काम आता है, और इसमें साइज़ की चिंता नहीं।",
                    "बालों की एक्सेसरी: क्लॉ क्लिप या हेयर पिन का सेट छोटा है, पर रोज़ काम आता है।",
                    "ज्वेलरी ऑर्गनाइज़र: ईयररिंग की जोड़ियाँ साथ रहती हैं और आर्टिफ़िशियल ज्वेलरी उलझती नहीं।",
                ]},
                {"h": "₹500 से ₹1,000", "bullets": [
                    "ऊनी शॉल या स्टोल: सर्दी का अच्छा तोहफ़ा, जो सूट, साड़ी या कोट के ऊपर चलता है।",
                    "कॉटन कुर्ती: सिर्फ़ तब, जब साइज़ पता हो। सादी या हल्के प्रिंट वाली कुर्ती को स्टाइल करना सबसे आसान है।",
                    "जूती: फ़ंक्शन और रोज़ के लिए आरामदायक। साइज़ चार्ट ध्यान से देखें, क्योंकि अलग-अलग ब्रांड में जूती का साइज़ बदल सकता है।",
                    "स्लिंग बैग: बाज़ार और घूमने के लिए आसान, और दोनों हाथ खाली रहते हैं।",
                    "गोल्ड-टोन या कुंदन झुमके: शादी और त्योहार के लिए थोड़ी सजी हुई जोड़ी।",
                ]},
                {"h": "₹1,000 से ₹2,000", "bullets": [
                    "महिलाओं की एनालॉग घड़ी: सादा डायल और आरामदायक स्ट्रैप ऑफ़िस और पारिवारिक मौकों, दोनों पर जँचता है।",
                    "दुपट्टे वाला कुर्ता सेट: पूरा आउटफ़िट, जो वो तुरंत पहन सकें, अगर साइज़ पक्का पता हो।",
                    "ऑफ़िस या कॉलेज टोट बैग: ऊपर ज़िप और अंदर जेब हो तो रोज़ काम आता है।",
                    "ऊनी कार्डिगन: पूरी सर्दी कुर्ती और वेस्टर्न कपड़ों, दोनों के ऊपर चलता है।",
                    "ईयररिंग के साथ ज्वेलरी सेट: वही मेटल टोन चुनें जो वो आम तौर पर पहनती हैं, गोल्ड-टोन या ऑक्सीडाइज़्ड।",
                ]},
                {"h": "ऑर्डर करने से पहले", "bullets": [
                    "रिटर्न और एक्सचेंज की अवधि देखें, और यह भी कि सेलर साइज़ बदलने देता है या नहीं।",
                    "त्योहार या जन्मदिन से कुछ दिन पहले ऑर्डर करें। छुट्टियों के आसपास डिलीवरी में ज़्यादा समय लग सकता है।",
                    "प्रोडक्ट की जानकारी में कपड़ा, साइज़ और डिब्बे में क्या-क्या आता है, यह पढ़ लें।",
                    "जहाँ हो सके, ग्राहकों की फ़ोटो देखें। स्टूडियो फ़ोटो में रंग अलग दिख सकता है।",
                    "अगर चेकआउट पर गिफ़्ट रैप या गिफ़्ट मैसेज का विकल्प हो, तो वहीं जोड़ सकते हैं।",
                ]},
            ],
            "faq": [
                ("साइज़ न पता हो तो कौन-सा तोहफ़ा सुरक्षित है?", "ज्वेलरी, स्टोल या शॉल, बैग, घड़ी या ज्वेलरी बॉक्स। इनमें साइज़ नहीं लगता और ये ज़्यादातर स्टाइल के साथ चल जाते हैं।"),
                ("क्या माँ या सास के लिए ज्वेलरी अच्छा तोहफ़ा है?", "हाँ, अगर वो उनकी पहनी जाने वाली ज्वेलरी से मेल खाती हो। कई लोग बहुत भारी पीस के बजाय रोज़ पहनने लायक हल्के ईयररिंग या सादा सेट पसंद करते हैं।"),
                ("क्या लोहड़ी या गणतंत्र दिवस पर कपड़े तोहफ़े में दे सकते हैं?", "हाँ। गर्म कुर्ता सेट, शॉल या सफ़ेद या केसरिया दुपट्टा दोनों दिनों के लिए ठीक है। कपड़ों के लिए ऐसा सेलर चुनें जो आसानी से साइज़ बदलने देता हो।"),
            ],
        },
    },
    {
        "slug": "basant-panchami-yellow-outfit-ideas",
        "date": "2026-12-26", "cat": "kurti", "photo": "u-paithani-saree",
        "links": [("Yellow kurta sets for women", "महिलाओं के पीले कुर्ता सेट", "yellow kurta set for women"),
                  ("Mustard yellow sarees", "सरसों रंग की पीली साड़ियाँ", "mustard yellow saree for women"),
                  ("Gold-tone jhumkas", "गोल्ड-टोन झुमके", "gold plated jhumka earrings")],
        "related": ["haldi-function-outfit-guide", "colour-combinations-kurta-dupatta-jewellery", "holi-white-outfit-guide", "republic-day-26-january-outfit-ideas-women"],
        "en": {
            "title": "Basant Panchami outfit ideas: easy yellow looks for 2027",
            "label": "Seasonal style",
            "desc": "What to wear on Basant Panchami (11 February 2027): yellow kurta sets, mustard sarees, Saraswati Puja looks for school and college, and colours that go with yellow.",
            "card": "Yellow for spring: easy looks for Saraswati Puja, college and kite flying.",
            "intro": [
                "In 2027, Basant Panchami (also called Vasant Panchami) falls on Thursday, 11 February, according to the panchang sources we checked. It marks the start of spring, and in many homes, schools and colleges it is also the day of Saraswati Puja.",
                "Yellow is the traditional colour of the day. It is linked with spring and with the mustard fields that bloom at this time, and many families offer yellow flowers and sweets. Here is how to wear it without fuss.",
            ],
            "sections": [
                {"h": "Pick a yellow that suits you", "paras": [
                    "Yellow comes in many shades, and you do not need the brightest one. Mustard and turmeric yellow look rich and festive. Lemon yellow is bright and fresh. Butter or pastel yellow is soft and easy for daytime. Marigold, a yellow with a little orange in it, looks warm in photos.",
                    "If a full yellow outfit feels like too much, a yellow dupatta over a white, cream or pastel suit still says Basant.",
                ]},
                {"h": "Outfit ideas that work", "bullets": [
                    "Yellow kurta set with a contrast dupatta: Pink, red, green or royal blue against yellow looks fresh. This is the easiest choice for most plans.",
                    "Mustard saree with a red or green border: A cotton silk or silk saree in mustard suits a puja at home or a family function. Pair it with a contrasting blouse.",
                    "White or cream kurta with a yellow dupatta: Simple, neat and easy to wear again.",
                    "Yellow kurti with jeans: A comfortable choice for college, with a printed scarf or a light jacket.",
                    "Yellow anarkali or sharara: For a cultural programme or an evening get-together, a flared outfit looks festive.",
                ]},
                {"h": "For Saraswati Puja at school or college", "bullets": [
                    "You may sit on the floor for the puja, so choose a kurta with straight pants, salwar or palazzo, or a saree you can manage while sitting.",
                    "Cotton and cotton silk are comfortable for a long morning. Avoid very heavy embroidery that scratches.",
                    "February mornings can still be cool in North India. Carry a cream shawl or a light cardigan that goes with yellow.",
                    "Keep jewellery light: small jhumkas, a few bangles and a bindi are enough.",
                ]},
                {"h": "Kite flying, hair and feet", "bullets": [
                    "In Punjab and other parts of North India, Basant is also a day for kite flying. Wear close-fitting sleeves and tie the dupatta back so it does not catch in the string.",
                    "Flowers in the hair suit the day: a small gajra, or yellow artificial flowers that last all day.",
                    "Footwear: Juttis, kolhapuris or flat sandals are comfortable on a terrace or a school ground.",
                ]},
            ],
            "faq": [
                ("Do I have to wear yellow on Basant Panchami?", "No. Yellow is a custom, not a rule. Any colour you like is fine, and many people add just a yellow dupatta or stole."),
                ("Which colours go with yellow?", "Pink, red, maroon, green, royal blue and white all look good with yellow. A pink or green dupatta is a classic pairing."),
                ("What should I wear to Saraswati Puja at college?", "A yellow or white kurta set, or a simple saree, with flat footwear and light jewellery. Carry a light layer for the morning."),
            ],
        },
        "hi": {
            "title": "बसंत पंचमी के आउटफ़िट आइडिया: 2027 के आसान पीले लुक",
            "label": "मौसमी स्टाइल",
            "desc": "बसंत पंचमी (11 फ़रवरी 2027) पर क्या पहनें: पीले कुर्ता सेट, सरसों रंग की साड़ी, स्कूल और कॉलेज की सरस्वती पूजा के लुक, और पीले के साथ जमने वाले रंग।",
            "card": "वसंत का पीला रंग: सरस्वती पूजा, कॉलेज और पतंगबाज़ी के आसान लुक।",
            "intro": [
                "2027 में बसंत पंचमी (जिसे वसंत पंचमी भी कहते हैं) गुरुवार, 11 फ़रवरी को है, हमने जो पंचांग स्रोत देखे उनके अनुसार। ये वसंत ऋतु की शुरुआत का दिन है, और कई घरों, स्कूलों और कॉलेजों में इसी दिन सरस्वती पूजा भी होती है।",
                "इस दिन का पारंपरिक रंग पीला है। ये वसंत से और इस समय खिलने वाले सरसों के खेतों से जुड़ा है, और कई परिवार पीले फूल और मिठाई चढ़ाते हैं। यहाँ बताया है कि इसे बिना झंझट के कैसे पहनें।",
            ],
            "sections": [
                {"h": "अपने लिए सही पीला चुनें", "paras": [
                    "पीले के कई शेड होते हैं, और सबसे चटक शेड ज़रूरी नहीं। सरसों और हल्दी वाला पीला भरा-भरा और त्योहारी लगता है। नींबू जैसा पीला चमकीला और ताज़ा है। मक्खन जैसा हल्का पीला नरम लगता है और दिन के लिए आसान है। गेंदे जैसा पीला, जिसमें थोड़ा नारंगी होता है, फ़ोटो में गर्माहट भरा लगता है।",
                    "अगर पूरा पीला आउटफ़िट ज़्यादा लगे, तो सफ़ेद, क्रीम या हल्के रंग के सूट पर पीला दुपट्टा भी बसंत का एहसास देता है।",
                ]},
                {"h": "काम के आउटफ़िट आइडिया", "bullets": [
                    "पीला कुर्ता सेट और कंट्रास्ट दुपट्टा: पीले के साथ गुलाबी, लाल, हरा या गहरा नीला ताज़ा लगता है। ज़्यादातर प्लान के लिए ये सबसे आसान चुनाव है।",
                    "लाल या हरे बॉर्डर वाली सरसों रंग की साड़ी: घर की पूजा या पारिवारिक फंक्शन में कॉटन-सिल्क या सिल्क की सरसों रंग की साड़ी अच्छी लगती है। साथ में कंट्रास्ट ब्लाउज़ पहनें।",
                    "सफ़ेद या क्रीम कुर्ता और पीला दुपट्टा: सादा, साफ़-सुथरा, और दोबारा पहनने में आसान।",
                    "जींस के साथ पीली कुर्ती: कॉलेज के लिए आरामदायक चुनाव, प्रिंटेड स्कार्फ़ या हल्की जैकेट के साथ।",
                    "पीली अनारकली या शरारा: सांस्कृतिक कार्यक्रम या शाम की मुलाक़ात में घेरदार आउटफ़िट त्योहारी लगता है।",
                ]},
                {"h": "स्कूल या कॉलेज की सरस्वती पूजा के लिए", "bullets": [
                    "पूजा में ज़मीन पर बैठना पड़ सकता है, इसलिए सीधी पैंट, सलवार या पलाज़ो वाला कुर्ता चुनें, या ऐसी साड़ी जिसे बैठकर संभाल सकें।",
                    "लंबी सुबह के लिए कॉटन और कॉटन-सिल्क आरामदायक रहते हैं। बहुत भारी कढ़ाई से बचें जो चुभे।",
                    "उत्तर भारत में फ़रवरी की सुबह अब भी ठंडी हो सकती है। पीले से मेल खाती क्रीम शॉल या हल्का कार्डिगन साथ रखें।",
                    "ज्वेलरी हल्की रखें: छोटे झुमके, कुछ चूड़ियाँ और बिंदी काफ़ी हैं।",
                ]},
                {"h": "पतंगबाज़ी, बाल और पैर", "bullets": [
                    "पंजाब और उत्तर भारत के कुछ हिस्सों में बसंत पर पतंग भी उड़ाई जाती है। कसी आस्तीन पहनें और दुपट्टा पीछे बाँधें ताकि वो डोर में न फँसे।",
                    "बालों में फूल इस दिन पर जँचते हैं: छोटा गजरा, या पीले नकली फूल जो दिन भर टिके रहें।",
                    "फुटवियर: छत या स्कूल के मैदान पर जूती, कोल्हापुरी या फ्लैट सैंडल आरामदायक रहते हैं।",
                ]},
            ],
            "faq": [
                ("क्या बसंत पंचमी पर पीला पहनना ज़रूरी है?", "नहीं। पीला एक परंपरा है, नियम नहीं। आपको जो रंग पसंद हो वो पहनें, और कई लोग सिर्फ़ पीला दुपट्टा या स्टोल जोड़ लेते हैं।"),
                ("पीले के साथ कौन-से रंग अच्छे लगते हैं?", "गुलाबी, लाल, मरून, हरा, गहरा नीला और सफ़ेद, सब पीले के साथ अच्छे लगते हैं। गुलाबी या हरा दुपट्टा पुरानी और पक्की जोड़ी है।"),
                ("कॉलेज की सरस्वती पूजा में क्या पहनें?", "पीला या सफ़ेद कुर्ता सेट, या सादी साड़ी, फ्लैट फुटवियर और हल्की ज्वेलरी के साथ। सुबह के लिए हल्की लेयर साथ रखें।"),
            ],
        },
    },
    {
        "slug": "valentines-day-outfit-ideas-indian-fusion",
        "date": "2026-12-26", "cat": "dress", "photo": "p-pinkpaisley",
        "links": [("Red and pink kurta sets", "लाल और गुलाबी कुर्ता सेट", "red kurta set for women"),
                  ("Midi dresses for a date", "डेट के लिए मिडी ड्रेस", "women midi dress"),
                  ("Short denim jackets", "छोटी डेनिम जैकेट", "women denim jacket")],
        "related": ["gift-ideas-for-women-under-500-1000-2000", "christmas-new-year-red-outfit-ideas", "winter-party-wear-dress-designs", "get-the-look-bollywood-chiffon-saree", "gift-ideas-for-husband-father-under-500-1000-2000", "family-couple-matching-outfits-weddings-festivals"],
        "en": {
            "title": "Valentine's Day outfit ideas: Indian and fusion looks",
            "label": "Seasonal style",
            "desc": "What to wear on Valentine's Day: kurta sets, sarees, dresses and fusion looks for a dinner, a day out or a quiet evening at home, plus colours beyond red.",
            "card": "Date-night and day-out looks, in Indian, fusion and western styles.",
            "intro": [
                "Valentine's Day is on 14 February, which is a Sunday in 2027. That makes a long lunch, a day out or a dinner more likely than a quick evening after work.",
                "The best outfit is one you feel like yourself in and can sit, walk and eat in comfortably. Here are easy ideas in Indian, fusion and western styles.",
            ],
            "sections": [
                {"h": "Start with the plan", "bullets": [
                    "Dinner at a restaurant: A kurta set with an organza or chiffon dupatta, a soft saree, or a dress with a jacket.",
                    "A day out or a café: A kurti with jeans, a co-ord set, or a midi dress with flat shoes for walking.",
                    "At home: A pretty kurta or a comfortable dress in a colour you love. Add earrings and you are done.",
                ]},
                {"h": "Indian looks", "bullets": [
                    "Red, pink or wine kurta set: Add a sheer or embroidered dupatta for the evening.",
                    "Chiffon or georgette saree: Light, easy to drape and soft in photos. A plain saree with a modern blouse looks fresh.",
                    "Short anarkali: Festive without being heavy, and easy to sit in at dinner.",
                ]},
                {"h": "Fusion and western looks", "bullets": [
                    "Short kurti with straight jeans and a denim jacket: Relaxed and right for a day out.",
                    "Co-ord set: A printed or solid co-ord looks put together with very little effort. Add a sling bag.",
                    "Midi or maxi dress: Wear it with a shrug or a short jacket, because February evenings can still be cool in North India.",
                    "Saree with a belt or a jacket blouse: For something different, if you already enjoy draping a saree.",
                ]},
                {"h": "Colours, shoes and finishing touches", "paras": [
                    "Red and pink are the usual Valentine's colours, but they are not required. Wine, maroon, blush, lavender, white and black all work well. Pick the shade you are happiest in.",
                    "Choose shoes you can walk in: block heels, juttis or neat flats. Keep jewellery to one focus, such as statement earrings or a fine chain, so the look feels easy.",
                ]},
            ],
            "faq": [
                ("Do I have to wear red on Valentine's Day?", "No. Red and pink are popular, but wine, lavender, white, black or any colour you like works just as well."),
                ("Can I wear ethnic wear on a Valentine's date?", "Yes. A kurta set, an anarkali or a light saree suits a dinner date. Choose a fabric you can sit in comfortably."),
                ("What should I wear on a first date?", "Something you already know is comfortable and suits you, such as a neat kurti with jeans, a co-ord set or a simple dress."),
            ],
        },
        "hi": {
            "title": "वैलेंटाइन डे के आउटफ़िट आइडिया: भारतीय और फ़्यूज़न लुक",
            "label": "मौसमी स्टाइल",
            "desc": "वैलेंटाइन डे पर क्या पहनें: डिनर, घूमने या घर पर सादी शाम के लिए कुर्ता सेट, साड़ी, ड्रेस और फ़्यूज़न लुक, और लाल के अलावा दूसरे रंग।",
            "card": "डेट और घूमने के लिए लुक, भारतीय, फ़्यूज़न और वेस्टर्न स्टाइल में।",
            "intro": [
                "वैलेंटाइन डे 14 फ़रवरी को है, जो 2027 में रविवार है। इसलिए काम के बाद की जल्दी वाली शाम की जगह लंबा लंच, दिन भर घूमना या डिनर ज़्यादा संभव है।",
                "सबसे अच्छा आउटफ़िट वो है जिसमें आप ख़ुद जैसा महसूस करें, और आराम से बैठ, चल और खा सकें। यहाँ भारतीय, फ़्यूज़न और वेस्टर्न स्टाइल के आसान आइडिया हैं।",
            ],
            "sections": [
                {"h": "प्लान से शुरू करें", "bullets": [
                    "रेस्टोरेंट में डिनर: ऑर्गेंज़ा या शिफॉन दुपट्टे के साथ कुर्ता सेट, मुलायम साड़ी, या जैकेट के साथ ड्रेस।",
                    "घूमना या कैफ़े: जींस के साथ कुर्ती, को-ऑर्ड सेट, या चलने के लिए फ्लैट जूतों के साथ मिडी ड्रेस।",
                    "घर पर: अपने पसंदीदा रंग का सुंदर कुर्ता या आरामदायक ड्रेस। ईयररिंग पहन लें, बस हो गया।",
                ]},
                {"h": "भारतीय लुक", "bullets": [
                    "लाल, गुलाबी या वाइन रंग का कुर्ता सेट: शाम के लिए पारदर्शी या कढ़ाई वाला दुपट्टा जोड़ें।",
                    "शिफॉन या जॉर्जेट साड़ी: हल्की, ड्रेप करने में आसान और फ़ोटो में नरम दिखती है। मॉडर्न ब्लाउज़ के साथ सादी साड़ी ताज़ा लगती है।",
                    "छोटी अनारकली: भारी हुए बिना त्योहारी, और डिनर पर बैठने में आसान।",
                ]},
                {"h": "फ़्यूज़न और वेस्टर्न लुक", "bullets": [
                    "सीधी जींस और डेनिम जैकेट के साथ छोटी कुर्ती: आरामदायक और घूमने के लिए सही।",
                    "को-ऑर्ड सेट: प्रिंटेड या सादा को-ऑर्ड बहुत कम मेहनत में तैयार लुक देता है। साथ में स्लिंग बैग लें।",
                    "मिडी या मैक्सी ड्रेस: श्रग या छोटी जैकेट के साथ पहनें, क्योंकि उत्तर भारत में फ़रवरी की शाम अब भी ठंडी हो सकती है।",
                    "बेल्ट या जैकेट ब्लाउज़ के साथ साड़ी: कुछ अलग के लिए, अगर आपको साड़ी ड्रेप करना पहले से पसंद है।",
                ]},
                {"h": "रंग, जूते और आख़िरी टच", "paras": [
                    "लाल और गुलाबी वैलेंटाइन के आम रंग हैं, पर ज़रूरी नहीं। वाइन, मरून, हल्का गुलाबी, लैवेंडर, सफ़ेद और काला भी अच्छे लगते हैं। वो शेड चुनें जिसमें आप सबसे ख़ुश रहें।",
                    "ऐसे जूते चुनें जिनमें चल सकें: ब्लॉक हील, जूती या साफ़-सुथरे फ्लैट। ज्वेलरी में एक ही चीज़ पर ध्यान रखें, जैसे स्टेटमेंट ईयररिंग या पतली चेन, ताकि लुक सहज लगे।",
                ]},
            ],
            "faq": [
                ("क्या वैलेंटाइन डे पर लाल पहनना ज़रूरी है?", "नहीं। लाल और गुलाबी लोकप्रिय हैं, पर वाइन, लैवेंडर, सफ़ेद, काला या आपका कोई भी पसंदीदा रंग उतना ही अच्छा है।"),
                ("क्या वैलेंटाइन डेट पर एथनिक पहन सकते हैं?", "हाँ। डिनर डेट के लिए कुर्ता सेट, अनारकली या हल्की साड़ी अच्छी रहती है। ऐसा कपड़ा चुनें जिसमें आराम से बैठ सकें।"),
                ("पहली डेट पर क्या पहनें?", "कुछ ऐसा जो आपको पता हो कि आरामदायक है और आप पर जँचता है, जैसे जींस के साथ साफ़-सुथरी कुर्ती, को-ऑर्ड सेट या सादी ड्रेस।"),
            ],
        },
    },
    {
        "slug": "holi-white-outfit-guide",
        "date": "2026-12-26", "cat": "kurti", "photo": "u-white-kurta-striped-pants",
        "links": [("White cotton kurtas", "सफ़ेद कॉटन कुर्ते", "white cotton kurta for women"),
                  ("Bandhani dupattas", "बंधनी दुपट्टे", "bandhani dupatta for women"),
                  ("Cotton leggings", "कॉटन लेगिंग्स", "cotton leggings for women")],
        "related": ["basant-panchami-yellow-outfit-ideas", "republic-day-26-january-outfit-ideas-women", "fabric-guide-cotton-rayon-georgette", "plain-kurta-set-four-ways"],
        "en": {
            "title": "Holi outfit guide: how to wear white for 2027",
            "label": "Seasonal style",
            "desc": "What to wear for Holi 2027 (23 March): a white outfit that stays modest when wet, fabrics, footwear, protecting hair and skin, and what to wear to a Holi party.",
            "card": "A white Holi outfit that stays comfortable and modest, even when soaked.",
            "intro": [
                "In 2027, Holi, the day of colours, falls on Tuesday, 23 March, with Holika Dahan on the evening before in most places, according to the calendars we checked. Some regional calendars list the dates a day earlier, so check your local panchang.",
                "White is the classic Holi outfit because every colour shows up brightly on it. It is a custom, not a rule. If you do wear white, a little planning keeps it comfortable through water, colour and a lot of hugging.",
            ],
            "sections": [
                {"h": "Choose a white that works when wet", "bullets": [
                    "Thin white cotton can turn see-through when it is wet. Hold the fabric up to the light before you choose it, and wear a slip, a camisole or a light-coloured inner layer underneath.",
                    "Cotton is the best choice: it is soft, it breathes and it is easy to wash. Avoid silk, net and delicate embroidery.",
                    "Full or three-quarter sleeves cover more skin, which means less colour to scrub off later.",
                    "Straight pants, cotton leggings or a churidar are easier than a wide palazzo, which gets heavy when soaked.",
                    "Pick an old white kurta or an inexpensive one. Strong colours may never wash out fully.",
                ]},
                {"h": "Dupatta, hair and accessories", "bullets": [
                    "A bright bandhani or cotton dupatta looks lovely against white, but tie it across your body or skip it while playing, so nothing trails or tangles.",
                    "Tie your hair in a braid or a bun, or cover it with a cotton scarf or bandana. Many people oil their hair before playing so colour washes out more easily.",
                    "Sunglasses help keep dry colour away from your eyes.",
                    "Leave real gold, silver and precious jewellery at home. Small pieces get lost easily in a crowd.",
                    "Keep your phone in a zip pouch or a waterproof cover.",
                ]},
                {"h": "Footwear and skin", "bullets": [
                    "Floors get wet and slippery. Wear flip-flops or sport sandals with a good grip, or old sneakers you do not mind ruining.",
                    "A layer of moisturiser or oil on your face, arms and feet before playing makes colour easier to wash off. Dark nail polish protects nails from staining.",
                    "Choose colours sold as skin-safe or herbal where you can, and wash off promptly if your skin feels itchy.",
                ]},
                {"h": "If you are going to a Holi party, not playing", "paras": [
                    "For a Holi milan or a family lunch where you will only get a little gulal, you can dress up a little more: a white chikankari kurta with a bright dupatta, a white or pastel saree with a coloured border, or a white kurta with a mirror-work jacket.",
                    "After playing, wash your Holi clothes separately in cold water, and keep a change of clothes and an old towel ready for the ride home.",
                ]},
            ],
            "faq": [
                ("Is it compulsory to wear white on Holi?", "No. White is popular because colours show up well on it, but any old cotton outfit in any colour is fine."),
                ("How do I stop a white kurta from turning see-through?", "Choose thicker cotton, check it against the light, and wear a slip, a camisole or a light-coloured inner layer underneath."),
                ("Will Holi colours wash out of white clothes?", "Often not completely. Wash them separately in cold water soon after playing, and treat the outfit as your Holi set for next year."),
            ],
        },
        "hi": {
            "title": "होली आउटफ़िट गाइड: 2027 में सफ़ेद कैसे पहनें",
            "label": "मौसमी स्टाइल",
            "desc": "होली 2027 (23 मार्च) पर क्या पहनें: ऐसा सफ़ेद आउटफ़िट जो भीगने पर भी शालीन रहे, कपड़ा, फुटवियर, बाल और त्वचा की हिफ़ाज़त, और होली पार्टी का लुक।",
            "card": "होली का सफ़ेद आउटफ़िट जो भीगने पर भी आरामदायक और शालीन रहे।",
            "intro": [
                "2027 में रंगों का त्योहार होली मंगलवार, 23 मार्च को है, और ज़्यादातर जगहों पर होलिका दहन उससे पहले की शाम को, हमने जो कैलेंडर देखे उनके अनुसार। कुछ इलाक़ों के कैलेंडर में तारीख़ एक दिन पहले बताई गई है, इसलिए अपना स्थानीय पंचांग देख लें।",
                "सफ़ेद होली का पुराना पसंदीदा आउटफ़िट है, क्योंकि उस पर हर रंग खिलकर दिखता है। ये परंपरा है, नियम नहीं। अगर आप सफ़ेद पहन रही हैं, तो थोड़ी तैयारी से पानी, रंग और ढेर सारे गले मिलने के बीच भी आराम बना रहता है।",
            ],
            "sections": [
                {"h": "ऐसा सफ़ेद चुनें जो भीगने पर भी ठीक रहे", "bullets": [
                    "पतला सफ़ेद कॉटन भीगने पर पारदर्शी हो सकता है। चुनने से पहले कपड़े को रोशनी के सामने रखकर देखें, और अंदर स्लिप, कैमिसोल या हल्के रंग की इनर लेयर पहनें।",
                    "कॉटन सबसे अच्छा है: नरम, हवादार और धोने में आसान। सिल्क, नेट और नाज़ुक कढ़ाई से बचें।",
                    "फुल या तीन-चौथाई आस्तीन ज़्यादा त्वचा ढकती है, यानी बाद में कम रंग रगड़ना पड़ता है।",
                    "चौड़े पलाज़ो की तुलना में सीधी पैंट, कॉटन लेगिंग्स या चूड़ीदार आसान रहते हैं, क्योंकि भीगा पलाज़ो भारी हो जाता है।",
                    "पुराना सफ़ेद कुर्ता या सस्ता वाला चुनें। गाढ़े रंग शायद पूरी तरह कभी न छूटें।",
                ]},
                {"h": "दुपट्टा, बाल और एक्सेसरी", "bullets": [
                    "सफ़ेद पर चटक बंधनी या कॉटन दुपट्टा बहुत सुंदर लगता है, पर खेलते समय उसे शरीर पर तिरछा बाँध लें या छोड़ दें, ताकि कुछ लटके या उलझे नहीं।",
                    "बालों की चोटी या जूड़ा बनाएँ, या कॉटन स्कार्फ़ या बंदाना से ढक लें। कई लोग खेलने से पहले बालों में तेल लगाते हैं ताकि रंग आसानी से छूटे।",
                    "धूप का चश्मा सूखे रंग को आँखों से दूर रखने में मदद करता है।",
                    "असली सोना, चाँदी और कीमती गहने घर पर छोड़ें। भीड़ में छोटे पीस आसानी से खो जाते हैं।",
                    "फ़ोन को ज़िप वाली थैली या वॉटरप्रूफ़ कवर में रखें।",
                ]},
                {"h": "फुटवियर और त्वचा", "bullets": [
                    "फ़र्श गीले और फिसलन भरे हो जाते हैं। अच्छी पकड़ वाली चप्पल या स्पोर्ट सैंडल पहनें, या पुराने जूते जिनके ख़राब होने की परवाह न हो।",
                    "खेलने से पहले चेहरे, बाँहों और पैरों पर मॉइस्चराइज़र या तेल की परत लगाने से रंग धोना आसान होता है। गहरी नेल पॉलिश नाख़ूनों पर दाग़ लगने से बचाती है।",
                    "जहाँ हो सके, त्वचा के लिए सुरक्षित या हर्बल बताए गए रंग चुनें, और त्वचा में खुजली लगे तो जल्दी धो लें।",
                ]},
                {"h": "अगर होली पार्टी में जा रही हैं, खेलने नहीं", "paras": [
                    "होली मिलन या पारिवारिक लंच में, जहाँ बस थोड़ा गुलाल लगेगा, आप थोड़ा और सज सकती हैं: चटक दुपट्टे के साथ सफ़ेद चिकनकारी कुर्ता, रंगीन बॉर्डर वाली सफ़ेद या हल्के रंग की साड़ी, या मिरर वर्क जैकेट के साथ सफ़ेद कुर्ता।",
                    "खेलने के बाद होली के कपड़े अलग से ठंडे पानी में धोएँ, और घर लौटने के लिए एक जोड़ी कपड़े और पुराना तौलिया तैयार रखें।",
                ]},
            ],
            "faq": [
                ("क्या होली पर सफ़ेद पहनना ज़रूरी है?", "नहीं। सफ़ेद इसलिए लोकप्रिय है क्योंकि उस पर रंग अच्छे दिखते हैं, पर किसी भी रंग का पुराना कॉटन आउटफ़िट ठीक है।"),
                ("सफ़ेद कुर्ता पारदर्शी होने से कैसे बचाएँ?", "मोटा कॉटन चुनें, रोशनी के सामने रखकर देखें, और अंदर स्लिप, कैमिसोल या हल्के रंग की इनर लेयर पहनें।"),
                ("क्या होली के रंग सफ़ेद कपड़ों से छूट जाते हैं?", "अक्सर पूरी तरह नहीं। खेलने के जल्दी बाद उन्हें अलग से ठंडे पानी में धोएँ, और उस आउटफ़िट को अगले साल का होली सेट मान लें।"),
            ],
        },
    },
    {
        "slug": "bangles-choodi-history-ancient-to-modern",
        "date": "2026-12-27", "cat": "jhumka", "photo": "u-pastel-bangles-stack",
        "photo_note": "illustrative",
        "body_photos": [{"photo": "u-bangle-stacks-colours", "after": 2,
                         "alt": {"en": "Tall columns of colourful bangles in blue, orange, green, red and yellow",
                                 "hi": "नीली, नारंगी, हरी, लाल और पीली रंग-बिरंगी चूड़ियों के ऊँचे ढेर"}}],
        "links": [("Bangles for women", "महिलाओं की चूड़ियाँ", "bangles for women"),
                  ("Glass bangles set", "काँच की चूड़ियों का सेट", "glass bangles set for women"),
                  ("Kada bracelet for women", "महिलाओं के लिए कड़ा", "kada bracelet for women")],
        "related": ["jhumka-history-ancient-to-modern", "jewellery-according-to-neckline", "artificial-jewellery-care-storage", "mehndi-function-outfit-guide"],
        "en": {
            "title": "History of bangles (choodi): from Indus shell to wedding chooda",
            "label": "Fashion history",
            "desc": "Where Indian bangles come from: Indus shell bangles, the Mehrgarh evidence, glass, lac and metal traditions, the wedding chooda, and how to buy and wear them today.",
            "card": "Bangle history plainly told, with tips on size, material and stacking.",
            "intro": [
                "Bangles are one of the oldest ornaments in South Asia and still one of the most worn. Some dates around them are debated, so we only write what our sources agree on and leave out the rest.",
                "We read a Harappa.com museum slide, an article on shell bangle-making on ThePrint, a feature on Enroute Indian History and a Smarthistory page on the Mohenjo-daro bronze figure. Where they differ, we say so.",
            ],
            "sections": [
                {"h": "The earliest bangles", "paras": [
                    "Two of our sources point to Mehrgarh, an early farming site in present-day Pakistan, as the place with the earliest evidence of bangles. ThePrint describes a grave there with shell bangles and calls it very old evidence of shell-working. The sources give the period loosely, so we do not state a year.",
                    "In the Indus cities, shell bangles were a major craft. ThePrint says the thick conch shell found off the Gulf of Kutch was mainly used to make bangles, and names shell-working sites such as Nageshwar, Bagasra, Dholavira, Lothal and a workshop at Mohenjo-daro. Enroute Indian History lists gold, silver, stoneware, copper, faience, shell and terracotta among the materials found in Indus bangle fragments. A Harappa.com slide shows two simple copper or bronze bangles made from a hammered rod bent into a circle.",
                ]},
                {"h": "The bronze figure with many bangles", "paras": [
                    "The small bronze figure from Mohenjo-daro, known as the Dancing Girl, is shown wearing many bangles on her arms. Smarthistory counts 24 on the left arm and 4 on the right, while another source says 29 in all, so the exact count is not settled. Her date is also given differently by different sources, and Smarthistory notes that scholars now question the name Dancing Girl itself. What we can safely say is that bangles were worn in layers in the Indus world, and layering is still how people wear them.",
                ]},
                {"h": "Glass, lac and metal traditions", "paras": [
                    "Enroute Indian History, our only source on this part, links lac bangles with Rajasthan and glass bangles with Firozabad in Uttar Pradesh, both from later periods. It also mentions silver bangles in Gujarat and Rajasthan, wood and clay bangles in West Bengal and Odisha, and conch shell and iron bangles worn by Bengali women. It ties meenakari and kundan bangles to the Mughal era.",
                    "Because this section rests on one article, treat it as a guide to regional styles you will still see in shops, not as exact dates.",
                ]},
                {"h": "Bangles and weddings", "paras": [
                    "Enroute Indian History describes the chooda, a set of red and white bangles, as part of the bride's sixteen adornments (solah singar), with glass bangles seen as a symbol of marriage. Customs differ by community and region, so ask your family what is followed in yours.",
                ]},
                {"h": "What this means when you buy and wear them", "bullets": [
                    "Size: Measure across the widest part of your hand, with the thumb folded in, and match it to the seller's size chart. Bangles come in sizes like 2.2, 2.4, 2.6 and 2.8 inches, but check each listing.",
                    "Material: Glass looks lovely but breaks on knocks, so keep a few spare sets for a function. Metal and kada styles are sturdier for daily wear. Lac and thread bangles are lighter.",
                    "Stacking: A stack of thin bangles on one wrist with a single plain one on the other keeps the look balanced, the way layered arms have been worn for ages.",
                    "Match: Pick a colour from your outfit or dupatta. Gold-tone bangles go with most colours. Our jewellery and neckline guide helps you decide what to keep light.",
                    "Care: Wipe artificial and plated bangles after wearing and store them apart from each other so they do not scratch.",
                ]},
            ],
            "faq": [
                ("How do I find my bangle size?", "Fold your thumb and fingers together and measure around the widest part of the hand, where the bangle has to pass. Compare it with the size chart on the listing, because sizing differs between sellers."),
                ("Are glass or metal bangles better for daily wear?", "Metal, kada and lac styles stand up better to daily knocks. Glass is good for functions and festivals, and it helps to carry a few spare sets."),
                ("How many bangles should I wear?", "There is no rule. A common balanced look is a stack on one wrist and one or two on the other. Heavy work on the outfit or a big watch usually means fewer bangles."),
            ],
        },
        "hi": {
            "title": "चूड़ी (बैंगल्स) का इतिहास: सिंधु के शंख से शादी के चूड़े तक",
            "label": "फ़ैशन इतिहास",
            "desc": "भारतीय चूड़ियाँ कहाँ से आईं: सिंधु शहरों की शंख की चूड़ियाँ, मेहरगढ़ के सबूत, बाद की काँच, लाख और धातु की परंपराएँ, शादी का चूड़ा, और आज इन्हें कैसे चुनें और पहनें।",
            "card": "चूड़ियों का इतिहास सरल भाषा में, साइज़, मटीरियल और स्टैकिंग की टिप्स के साथ।",
            "intro": [
                "चूड़ियाँ दक्षिण एशिया के सबसे पुराने गहनों में से हैं और आज भी सबसे ज़्यादा पहनी जाती हैं। इनसे जुड़ी कुछ तारीख़ों पर बहस है, इसलिए हम वही लिखते हैं जिस पर हमारे स्रोत सहमत हैं और बाक़ी छोड़ देते हैं।",
                "हमने Harappa.com की म्यूज़ियम स्लाइड, ThePrint का शंख की चूड़ियाँ बनाने पर लेख, Enroute Indian History का एक फ़ीचर और मोहनजोदड़ो की कांस्य मूर्ति पर Smarthistory का पेज पढ़ा। जहाँ वो अलग बात कहते हैं, वहाँ हमने साफ़ लिखा है।",
            ],
            "sections": [
                {"h": "सबसे पुरानी चूड़ियाँ", "paras": [
                    "हमारे दो स्रोत मेहरगढ़ को, जो आज के पाकिस्तान में खेती करने वाली शुरुआती बस्ती थी, चूड़ियों के सबसे पुराने सबूत वाली जगह बताते हैं। ThePrint वहाँ एक क़ब्र का ज़िक्र करता है जिसमें शंख की चूड़ियाँ मिलीं, और इसे शंख-शिल्प का बहुत पुराना सबूत कहता है। स्रोत काल को मोटे तौर पर बताते हैं, इसलिए हम कोई साल नहीं लिख रहे।",
                    "सिंधु के शहरों में शंख की चूड़ियाँ एक बड़ा शिल्प थीं। ThePrint के अनुसार कच्छ की खाड़ी के पास मिलने वाला मोटा शंख मुख्य रूप से चूड़ियाँ बनाने में इस्तेमाल होता था, और वो नागेश्वर, बगासरा, धोलावीरा, लोथल और मोहनजोदड़ो की एक वर्कशॉप जैसी जगहें गिनाता है। Enroute Indian History के मुताबिक़ सिंधु की चूड़ियों के टुकड़ों में सोना, चाँदी, स्टोनवेयर, तांबा, फ़ाएंस, शंख और टेराकोटा जैसी चीज़ें मिली हैं। Harappa.com की एक स्लाइड में तांबे या कांसे की दो सादी चूड़ियाँ दिखती हैं, जो हथौड़े से पीटी छड़ को गोल मोड़कर बनी हैं।",
                ]},
                {"h": "बहुत सारी चूड़ियों वाली कांस्य मूर्ति", "paras": [
                    "मोहनजोदड़ो की छोटी कांस्य मूर्ति, जिसे डांसिंग गर्ल कहा जाता है, बाँहों में कई चूड़ियाँ पहने दिखती है। Smarthistory बाएँ हाथ में 24 और दाएँ में 4 गिनता है, जबकि एक और स्रोत कुल 29 कहता है, यानी सटीक गिनती तय नहीं है। उसकी तारीख़ भी अलग-अलग स्रोतों में अलग है, और Smarthistory बताता है कि विद्वान अब \"डांसिंग गर्ल\" नाम पर ही सवाल उठाते हैं। जो हम पक्के तौर पर कह सकते हैं: सिंधु दुनिया में चूड़ियाँ परत-दर-परत पहनी जाती थीं, और आज भी लोग इन्हें इसी तरह पहनते हैं।",
                ]},
                {"h": "काँच, लाख और धातु की परंपराएँ", "paras": [
                    "इस हिस्से पर हमारा एकमात्र स्रोत Enroute Indian History है। वो लाख की चूड़ियों को राजस्थान से और काँच की चूड़ियों को उत्तर प्रदेश के फ़िरोज़ाबाद से जोड़ता है, दोनों बाद के दौर की। वो गुजरात और राजस्थान की चाँदी की चूड़ियों, पश्चिम बंगाल और ओडिशा की लकड़ी और मिट्टी की चूड़ियों, और बंगाली महिलाओं की शंख और लोहे की चूड़ियों का भी ज़िक्र करता है। मीनाकारी और कुंदन की चूड़ियों को वो मुग़ल दौर से जोड़ता है।",
                    "क्योंकि ये हिस्सा एक ही लेख पर टिका है, इसे दुकानों में मिलने वाली क्षेत्रीय शैलियों की जानकारी समझें, सटीक तारीख़ें नहीं।",
                ]},
                {"h": "चूड़ियाँ और शादी", "paras": [
                    "Enroute Indian History चूड़े को, यानी लाल और सफ़ेद चूड़ियों के सेट को, दुल्हन के सोलह श्रृंगार का हिस्सा बताता है, और काँच की चूड़ियों को सुहाग का प्रतीक मानता है। रीति-रिवाज समुदाय और इलाक़े के हिसाब से अलग होते हैं, इसलिए अपने परिवार में जो चलन है, वो बड़ों से पूछ लें।",
                ]},
                {"h": "खरीदते और पहनते समय इसका मतलब", "bullets": [
                    "साइज़: हाथ का सबसे चौड़ा हिस्सा, अँगूठा मोड़कर, नापें और विक्रेता के साइज़ चार्ट से मिलाएँ। चूड़ियाँ 2.2, 2.4, 2.6 और 2.8 इंच जैसे साइज़ में आती हैं, पर हर लिस्टिंग देख लें।",
                    "मटीरियल: काँच सुंदर लगता है पर टकराने से टूटता है, इसलिए फ़ंक्शन के लिए कुछ अतिरिक्त सेट रखें। धातु और कड़ा रोज़ के लिए ज़्यादा टिकाऊ हैं। लाख और धागे की चूड़ियाँ हल्की होती हैं।",
                    "स्टैकिंग: एक कलाई पर पतली चूड़ियों का ढेर और दूसरी पर एक सादी चूड़ी लुक को संतुलित रखती है, जैसे परतों में पहनने का पुराना तरीक़ा।",
                    "मैचिंग: अपने आउटफ़िट या दुपट्टे से कोई एक रंग उठा लें। गोल्ड-टोन चूड़ियाँ ज़्यादातर रंगों के साथ चलती हैं। क्या हल्का रखना है, ये तय करने में हमारी ज्वेलरी और नेकलाइन गाइड मदद करेगी।",
                    "देखभाल: आर्टिफ़िशियल और प्लेटेड चूड़ियाँ पहनने के बाद पोंछें और अलग-अलग रखें ताकि आपस में खरोंच न लगे।",
                ]},
            ],
            "faq": [
                ("अपनी चूड़ी का साइज़ कैसे पता करें?", "उँगलियाँ और अँगूठा जोड़कर हाथ का वो सबसे चौड़ा हिस्सा नापें जहाँ से चूड़ी गुज़रनी है। फिर लिस्टिंग के साइज़ चार्ट से मिलाएँ, क्योंकि विक्रेताओं के साइज़ अलग हो सकते हैं।"),
                ("रोज़ के लिए काँच की या धातु की चूड़ियाँ बेहतर हैं?", "धातु, कड़ा और लाख की चूड़ियाँ रोज़ की टक्कर बेहतर सह लेती हैं। काँच फ़ंक्शन और त्योहार के लिए अच्छा है, और कुछ अतिरिक्त सेट साथ रखना ठीक रहता है।"),
                ("कितनी चूड़ियाँ पहननी चाहिए?", "कोई नियम नहीं है। एक कलाई पर ढेर और दूसरी पर एक-दो चूड़ियाँ संतुलित लुक देती हैं। आउटफ़िट पर भारी काम हो या बड़ी घड़ी हो तो चूड़ियाँ कम रखें।"),
            ],
        },
    },
    {
        "slug": "new-years-eve-party-indian-wear-plan",
        "date": "2026-12-27", "cat": "dress", "photo": "u-red-jutti-gold-baubles",
        "photo_note": "illustrative",
        "body_photos": [{"photo": "u-sparkle-net-fabrics", "after": 1,
                         "alt": {"en": "Hanging sequin and beaded net fabrics in cream, navy, blush and gold",
                                 "hi": "क्रीम, नेवी, ब्लश और सुनहरे रंग के लटके हुए सीक्विन और बीड वाले नेट कपड़े"}}],
        "links": [("Party wear for women", "महिलाओं के लिए पार्टी वियर", "party wear for women"),
                  ("Sequin or embellished kurta sets", "सीक्विन या एम्बेलिश्ड कुर्ता सेट", "embellished kurta set for women party"),
                  ("Shrug or cape jacket for women", "महिलाओं के लिए श्रग या केप जैकेट", "cape jacket for women party wear")],
        "related": ["christmas-new-year-red-outfit-ideas", "winter-party-dress-stay-warm", "winter-party-wear-dress-designs", "mix-and-match-ethnic-wardrobe-new-year"],
        "en": {
            "title": "31 December party in Indian wear: pick the outfit by the venue",
            "label": "Seasonal guide",
            "desc": "A venue-wise plan for a 31 December party: house party, rooftop and hotel, with outfit shapes, shoes, jewellery and a warm layer that still looks planned.",
            "card": "Choose your New Year's Eve outfit by venue, with comfort and warmth sorted.",
            "intro": [
                "New Year's Eve is a few days away, and most of the outfit lists online are product-led. This guide works the other way round: decide the venue first, then the outfit shape, shoes and layer.",
                "We read several current New Year outfit guides from Indian fashion brands and kept only the points that came up in more than one. We do not list prices or claim any outfit is a trend winner.",
            ],
            "sections": [
                {"h": "Step 1: match the venue", "bullets": [
                    "House party or family dinner: A kurta set, anarkali or saree in a rich colour is easy to sit and eat in. Several guides also suggest pre-draped sarees for ease of movement.",
                    "Rooftop or terrace: It will be cold at midnight. Choose a closed shape such as a long kurta with trousers, or a co-ord, and plan a real layer rather than a thin dupatta.",
                    "Hotel or club: Sequin dresses, velvet and satin come up again and again. Pick one shiny element and keep the rest plain.",
                ]},
                {"h": "Step 2: pick colour and fabric", "paras": [
                    "Deep jewel shades such as maroon, emerald, royal blue and burgundy appear across the guides, along with black and gold. Velvet, satin, silk blends and organza are the usual party fabrics. Cotton is mentioned for long nights because it breathes, so it suits an indoor party where it will get warm.",
                    "If you already own a plain kurta set, our mix-and-match guide shows how to change its look with a different dupatta and jewellery.",
                ]},
                {"h": "Step 3: one focal point, not three", "paras": [
                    "Guides from both fashion and jewellery brands repeat the same idea: choose one statement piece. With a heavily embellished outfit, keep jewellery small or skip the necklace. With a plain outfit, use bold earrings or a striking necklace.",
                    "Warm tones such as maroon and rust usually sit well with yellow-gold tones, while cooler shades like emerald and navy look sharp with silver or white-metal tones.",
                ]},
                {"h": "Step 4: shoes, bag and warmth", "bullets": [
                    "Shoes: Block heels, embellished juttis or flats are the common suggestions for dancing and standing. Wear new shoes at home first. Our jutti fit guide explains how to break them in.",
                    "Bag: A small structured clutch or sling holds a phone and keys and stays on you while you dance.",
                    "Layer: A shrug, blazer, cape or jacket that matches the outfit looks planned. For a thermal under a kurta or saree, see our thermals guide.",
                    "Sit-and-dance test: Before the day, sit, climb a few stairs and lift your arms in the outfit. If something pulls, change it.",
                ]},
            ],
            "faq": [
                ("What is the easiest Indian outfit to dance in on New Year's Eve?", "Most guides lean towards flowing shapes such as an anarkali, a sharara or a pre-draped saree, or a co-ord set with straight or palazzo bottoms. Do the sit-and-dance test before the day."),
                ("How do I stay warm at a midnight terrace party without hiding the outfit?", "Pick a layer in the same colour family: a shrug, cape or blazer. A thermal under the outfit and closed shoes help more than a thin shawl."),
                ("Which colour is safe for a New Year party?", "Black, burgundy, maroon, emerald and royal blue come up repeatedly, and gold-toned jewellery works with most of them."),
            ],
        },
        "hi": {
            "title": "31 दिसंबर की पार्टी में इंडियन वियर: जगह देखकर आउटफ़िट चुनें",
            "label": "सीज़नल गाइड",
            "desc": "31 दिसंबर की पार्टी के लिए जगह के हिसाब से प्लान: घर की पार्टी, रूफ़टॉप और होटल, आउटफ़िट की शेप, जूते, ज्वेलरी और गर्म लेयर जो प्लान की हुई लगे।",
            "card": "न्यू ईयर ईव का आउटफ़िट जगह के हिसाब से चुनें, आराम और गर्माहट के साथ।",
            "intro": [
                "न्यू ईयर ईव में कुछ ही दिन बचे हैं, और ऑनलाइन ज़्यादातर आउटफ़िट लिस्ट प्रोडक्ट से शुरू होती हैं। ये गाइड उल्टा चलती है: पहले जगह तय करें, फिर आउटफ़िट की शेप, जूते और लेयर।",
                "हमने भारतीय फ़ैशन ब्रांड्स की कई ताज़ा न्यू ईयर आउटफ़िट गाइड पढ़ीं और सिर्फ़ वो बातें रखीं जो एक से ज़्यादा जगह मिलीं। हम कीमतें नहीं लिखते और किसी आउटफ़िट को ट्रेंड का विजेता नहीं बताते।",
            ],
            "sections": [
                {"h": "स्टेप 1: जगह के हिसाब से चुनें", "bullets": [
                    "घर की पार्टी या फ़ैमिली डिनर: गहरे रंग का कुर्ता सेट, अनारकली या साड़ी बैठने और खाने में आसान रहती है। कई गाइड आराम के लिए प्री-ड्रेप्ड साड़ी भी सुझाती हैं।",
                    "रूफ़टॉप या छत: आधी रात को ठंड होगी। लंबा कुर्ता ट्राउज़र के साथ या को-ऑर्ड जैसी ढकी हुई शेप चुनें, और पतले दुपट्टे की जगह असली लेयर का प्लान रखें।",
                    "होटल या क्लब: सीक्विन ड्रेस, वेलवेट और सैटिन बार-बार सुझाए गए हैं। एक ही चमकदार चीज़ चुनें और बाक़ी सादा रखें।",
                ]},
                {"h": "स्टेप 2: रंग और कपड़ा चुनें", "paras": [
                    "मरून, एमरल्ड, रॉयल ब्लू और बरगंडी जैसे गहरे रत्न-रंग, साथ में काला और सुनहरा, कई गाइड में दिखते हैं। वेलवेट, सैटिन, सिल्क ब्लेंड और ऑर्गेंज़ा आम पार्टी फ़ैब्रिक हैं। लंबी रात के लिए कॉटन का ज़िक्र है क्योंकि वो साँस लेता है, इसलिए गर्म इनडोर पार्टी में चलता है।",
                    "अगर आपके पास पहले से सादा कुर्ता सेट है, तो हमारी मिक्स-एंड-मैच गाइड बताती है कि अलग दुपट्टे और ज्वेलरी से उसका लुक कैसे बदलें।",
                ]},
                {"h": "स्टेप 3: एक फ़ोकस, तीन नहीं", "paras": [
                    "फ़ैशन और ज्वेलरी ब्रांड्स दोनों की गाइड में एक ही बात दोहराई गई है: एक स्टेटमेंट पीस चुनें। भारी एम्बेलिशमेंट वाले आउटफ़िट के साथ ज्वेलरी छोटी रखें या नेकलेस छोड़ दें। सादे आउटफ़िट के साथ बड़े झुमके या असरदार नेकलेस लें।",
                    "मरून और रस्ट जैसे गर्म रंग आम तौर पर पीले-सुनहरे टोन के साथ अच्छे लगते हैं, जबकि एमरल्ड और नेवी जैसे ठंडे शेड चाँदी या सफ़ेद-धातु टोन के साथ निखरते हैं।",
                ]},
                {"h": "स्टेप 4: जूते, बैग और गर्माहट", "bullets": [
                    "जूते: नाचने और खड़े रहने के लिए ब्लॉक हील, एम्बेलिश्ड जूती या फ़्लैट्स आम सुझाव हैं। नए जूते पहले घर पर पहनकर देखें। हमारी जूती फ़िट गाइड में उन्हें ढालने का तरीक़ा है।",
                    "बैग: छोटा स्ट्रक्चर्ड क्लच या स्लिंग फ़ोन और चाबी रखता है और नाचते समय साथ रहता है।",
                    "लेयर: आउटफ़िट से मेल खाता श्रग, ब्लेज़र, केप या जैकेट प्लान किया हुआ लगता है। कुर्ते या साड़ी के नीचे थर्मल के लिए हमारी थर्मल्स गाइड देखें।",
                    "बैठो-और-नाचो टेस्ट: पार्टी से पहले आउटफ़िट में बैठें, कुछ सीढ़ियाँ चढ़ें और हाथ ऊपर उठाएँ। कहीं खिंचे तो बदल लें।",
                ]},
            ],
            "faq": [
                ("न्यू ईयर ईव पर नाचने के लिए सबसे आसान इंडियन आउटफ़िट कौन-सा है?", "ज़्यादातर गाइड बहती शेप की तरफ़ झुकती हैं, जैसे अनारकली, शरारा या प्री-ड्रेप्ड साड़ी, या सीधे या पलाज़ो बॉटम वाला को-ऑर्ड सेट। पार्टी से पहले बैठो-और-नाचो टेस्ट कर लें।"),
                ("आउटफ़िट छुपाए बिना आधी रात की छत वाली पार्टी में गर्म कैसे रहें?", "उसी रंग-परिवार की लेयर चुनें: श्रग, केप या ब्लेज़र। पतली शॉल से ज़्यादा मदद नीचे थर्मल और बंद जूते करते हैं।"),
                ("न्यू ईयर पार्टी के लिए कौन-सा रंग सुरक्षित है?", "काला, बरगंडी, मरून, एमरल्ड और रॉयल ब्लू बार-बार आते हैं, और सुनहरे टोन की ज्वेलरी इनमें से ज़्यादातर के साथ चलती है।"),
            ],
        },
    },
    {
        "slug": "saree-blouse-choli-history",
        "date": "2026-12-28", "cat": "saree", "photo": "u-cream-lehenga-black-blouse",
        "photo_note": "illustrative",
        "links": [("Readymade saree blouses", "रेडीमेड साड़ी ब्लाउज़", "readymade saree blouse for women"),
                  ("Contrast blouses for sarees", "साड़ी के लिए कॉन्ट्रास्ट ब्लाउज़", "contrast blouse for saree"),
                  ("Blouse with lehenga", "लहंगे के साथ चोली", "choli for lehenga for women")],
        "related": ["saree-history-ancient-to-modern", "saree-blouse-fit-neck-sleeve-guide", "lehenga-history-ancient-to-modern", "saree-for-beginners"],
        "en": {
            "title": "History of the saree blouse and choli: how the fitted blouse came to be",
            "label": "Fashion history",
            "desc": "Where the saree blouse and choli come from: bare and bandeau-style beginnings, regional cholis, the 19th-century change, and what it means when you buy a blouse today.",
            "card": "The blouse story told plainly, with what is agreed and what is still debated.",
            "intro": [
                "The blouse feels like a fixed part of the saree today, but its history is more recent and more debated than most people think. Online accounts often disagree, and some repeat popular stories without proof.",
                "We read three feature articles (The Better India, Homegrown and Harper's Bazaar India) and kept only what they broadly agree on. Dates and details that the sources contradict are left out.",
            ],
            "sections": [
                {"h": "Before the fitted blouse", "bullets": [
                    "The saree itself is very old, but the sources say a stitched, fitted blouse worn under it is not. A textile writer quoted by Harper's Bazaar India says that in most regions the blouse was not worn until about the mid-19th century.",
                    "Earlier, women across regions wore different upper garments or cloths, such as a simple bandeau-style covering. Practice varied by region and community, and some communities did not wear a choli at all.",
                    "Regional stitched upper garments existed too: the kanchli of the Rajasthani kurti-kanchli set and the choli worn with the Gujarati chaniya or the lehenga are examples named in the sources.",
                ]},
                {"h": "The 19th-century change", "bullets": [
                    "In the 19th century, contact with the British and with trading communities such as the Parsis changed what many urban women wore, and blouses and petticoats under the saree became fashionable.",
                    "One writer quoted in Harper's makes a careful point: the blouse did not come directly from the British, but through interaction with them.",
                    "Jnanadanandini Devi, from the Tagore family of Bengal, is widely credited with popularising the modern combination of blouse, petticoat and pallu over the shoulder. Sources differ on how much she created herself, and the popular club-entry story is told by only some of them, so treat the details as unproven.",
                ]},
                {"h": "From bodice to fashion piece", "paras": [
                    "Once the blouse became standard, it also became a place for design: necklines, sleeve lengths, backs, embroidery, and contrast colours. Today a plain saree can look completely new with a different blouse.",
                    "Cholis for lehengas followed their own path, often cropped, embroidered and matched to the skirt and dupatta.",
                ]},
                {"h": "What this means when you buy or style it", "bullets": [
                    "Treat the blouse as the part that decides fit. A good saree with a badly fitting blouse looks off, so check the size chart for bust, shoulder and sleeve rather than guessing.",
                    "A contrast blouse is an easy way to refresh a saree you already own. Pick a colour that already appears in the border or pallu.",
                    "In winter, a full or elbow-length sleeve blouse is more practical, and you can layer a thermal underneath if it fits.",
                    "If you do not want to wait for stitching, readymade blouses and cholis in standard sizes are available, but check the fabric stretch and the hook or zip placement before ordering.",
                ]},
            ],
            "faq": [
                ("Did women always wear a blouse with the saree?", "No. The sources we read say the fitted blouse became common only around the 19th century, and in many regions and communities earlier practice was different."),
                ("Who invented the saree blouse?", "There is no single proven inventor. Jnanadanandini Devi of the Tagore family is widely credited with popularising the modern style, but accounts differ on the details."),
                ("Is a choli the same as a blouse?", "They are close. Choli is the usual word for the cropped top worn with a lehenga or ghagra, while blouse is the word most people use with a saree."),
            ],
        },
        "hi": {
            "title": "साड़ी ब्लाउज़ और चोली का इतिहास: फ़िट ब्लाउज़ कैसे आया",
            "label": "फ़ैशन इतिहास",
            "desc": "साड़ी ब्लाउज़ और चोली कहाँ से आए: शुरुआती पहनावे, क्षेत्रीय चोलियाँ, 19वीं सदी का बदलाव, और आज ब्लाउज़ खरीदते समय इससे क्या सीख मिलती है।",
            "card": "ब्लाउज़ की कहानी सीधी भाषा में: क्या पक्का है और क्या अब भी बहस में।",
            "intro": [
                "आज ब्लाउज़ साड़ी का पक्का हिस्सा लगता है, पर इसका इतिहास ज़्यादातर लोगों की सोच से नया है और उस पर बहस भी है। इंटरनेट पर कई बातें एक-दूसरे से मेल नहीं खातीं, और कुछ किस्से बिना सबूत के दोहराए जाते हैं।",
                "हमने तीन फ़ीचर लेख पढ़े (द बेटर इंडिया, होमग्रोन और हार्पर्स बाज़ार इंडिया) और सिर्फ़ वही लिखा है जिस पर वे मोटे तौर पर सहमत हैं। जहाँ स्रोत आपस में टकराते हैं, वो तारीख़ें और बातें हमने छोड़ दी हैं।",
            ],
            "sections": [
                {"h": "फ़िट ब्लाउज़ से पहले", "bullets": [
                    "साड़ी बहुत पुरानी है, पर स्रोत बताते हैं कि उसके नीचे पहना जाने वाला सिला, फ़िट ब्लाउज़ पुराना नहीं है। हार्पर्स बाज़ार इंडिया में एक वस्त्र लेखिका के हवाले से लिखा है कि ज़्यादातर इलाकों में ब्लाउज़ लगभग 19वीं सदी के मध्य से पहले पहना ही नहीं जाता था।",
                    "उससे पहले अलग-अलग इलाकों में महिलाएँ अलग ऊपरी वस्त्र या कपड़े पहनती थीं, जैसे बैंडो जैसा सादा आवरण। रिवाज इलाके और समुदाय के हिसाब से बदलता था, और कुछ समुदायों में चोली पहनी ही नहीं जाती थी।",
                    "क्षेत्रीय सिले हुए ऊपरी पहनावे भी थे: राजस्थान की कुर्ती-कंचली वाली कंचली, और गुजराती चनिया या लहंगे के साथ पहनी जाने वाली चोली, जिनके नाम स्रोतों में आते हैं।",
                ]},
                {"h": "19वीं सदी का बदलाव", "bullets": [
                    "19वीं सदी में अंग्रेज़ों और पारसी जैसे व्यापारी समुदायों से मेल-जोल के बाद शहरी महिलाओं का पहनावा बदला, और साड़ी के नीचे ब्लाउज़ और पेटीकोट का चलन बढ़ा।",
                    "हार्पर्स में एक लेखिका बहुत सोच-समझकर कहती हैं कि ब्लाउज़ सीधे अंग्रेज़ों से नहीं आया, बल्कि उनसे मेल-जोल के ज़रिए आया।",
                    "बंगाल के टैगोर परिवार की ज्ञानदानंदिनी देवी को आधुनिक ब्लाउज़, पेटीकोट और कंधे पर पल्लू वाले मेल को लोकप्रिय बनाने का श्रेय दिया जाता है। उन्होंने खुद कितना कुछ गढ़ा, इस पर स्रोत एकमत नहीं हैं, और क्लब में रोके जाने वाला किस्सा सिर्फ़ कुछ ही स्रोत सुनाते हैं, इसलिए उसे पक्का न मानें।",
                ]},
                {"h": "अंदर के कपड़े से फ़ैशन तक", "paras": [
                    "ब्लाउज़ आम होने के बाद डिज़ाइन का भी मौका बन गया: नेकलाइन, आस्तीन, पीठ, कढ़ाई और कॉन्ट्रास्ट रंग। आज सादी साड़ी भी अलग ब्लाउज़ से बिल्कुल नई लग सकती है।",
                    "लहंगे की चोली का सफ़र थोड़ा अलग रहा, ज़्यादातर छोटी, कढ़ाईदार और स्कर्ट व दुपट्टे से मेल खाती हुई।",
                ]},
                {"h": "खरीदते या पहनते समय इसका मतलब", "bullets": [
                    "ब्लाउज़ को फ़िट तय करने वाला हिस्सा मानिए। अच्छी साड़ी के साथ ढीला या तंग ब्लाउज़ बेकार लगता है, इसलिए अंदाज़े से नहीं, साइज़ चार्ट में बस्ट, कंधे और आस्तीन की नाप देखकर लें।",
                    "कॉन्ट्रास्ट ब्लाउज़ पुरानी साड़ी को नया दिखाने का आसान तरीका है। ऐसा रंग चुनिए जो साड़ी के बॉर्डर या पल्लू में पहले से हो।",
                    "सर्दियों में पूरी या कोहनी तक की आस्तीन ज़्यादा काम की है, और फ़िट आए तो नीचे थर्मल भी पहन सकती हैं।",
                    "अगर सिलाई का इंतज़ार नहीं करना, तो स्टैंडर्ड साइज़ में रेडीमेड ब्लाउज़ और चोली मिलते हैं, पर ऑर्डर से पहले कपड़े का स्ट्रेच और हुक या ज़िप की जगह देख लें।",
                ]},
            ],
            "faq": [
                ("क्या महिलाएँ हमेशा साड़ी के साथ ब्लाउज़ पहनती थीं?", "नहीं। हमारे पढ़े स्रोत बताते हैं कि फ़िट ब्लाउज़ लगभग 19वीं सदी में आम हुआ, और कई इलाकों व समुदायों में पहले रिवाज अलग था।"),
                ("साड़ी ब्लाउज़ किसने बनाया?", "कोई एक पक्का आविष्कारक नहीं बताया जा सकता। टैगोर परिवार की ज्ञानदानंदिनी देवी को आधुनिक रूप लोकप्रिय करने का श्रेय दिया जाता है, पर ब्यौरों पर अलग-अलग बातें मिलती हैं।"),
                ("क्या चोली और ब्लाउज़ एक ही हैं?", "दोनों काफ़ी मिलते हैं। चोली आम तौर पर लहंगे या घाघरे के साथ पहने जाने वाले छोटे टॉप को कहते हैं, और साड़ी के साथ ज़्यादातर लोग ब्लाउज़ कहते हैं।"),
            ],
        },
    },
    {
        "slug": "engagement-sagai-outfit-guest-winter",
        "date": "2026-12-28", "cat": "kurti", "photo": "p-mehndi-friends",
        "photo_note": "illustrative",
        "links": [("Anarkali suits for women", "महिलाओं के अनारकली सूट", "anarkali suit for women"),
                  ("Kurta set with dupatta", "दुपट्टे वाला कुर्ता सेट", "kurta set with dupatta for women"),
                  ("Embroidered shrug for women", "महिलाओं के लिए कढ़ाईदार श्रग", "embroidered shrug for women")],
        "related": ["wedding-guest-lehenga-saree-anarkali", "winter-sangeet-outfit-easy-to-dance", "warm-saree-winter-wedding", "colour-combinations-kurta-dupatta-jewellery"],
        "en": {
            "title": "What to wear to an engagement (sagai) or ring ceremony in winter",
            "label": "Style notes",
            "desc": "Engagement or sagai outfit ideas for women guests in winter: what to wear, colours to avoid, warm layers that still look dressy, and a simple checklist before you buy.",
            "card": "Sagai guest outfit guide: colours, fabrics and warm layers that look festive.",
            "intro": [
                "December and January are busy months for wedding functions, and engagements are often held in the evening, outdoors or in a cold banquet hall. Guests need an outfit that looks festive but also keeps them warm.",
                "This guide is for guests, not the bride or her close family, and it focuses on practical choices rather than rules. Family customs differ, so when in doubt, ask the host family.",
            ],
            "sections": [
                {"h": "Pick the outfit type", "bullets": [
                    "Anarkali or long kurta set with dupatta: Easy to move in, easy to layer, and dressy enough for an evening ceremony.",
                    "Saree: A lovely choice, but plan for the cold. Choose a heavier fabric and a full or elbow-sleeve blouse.",
                    "Lehenga: Fine for close relatives and evening events, but a heavy one is tiring if you will be standing for hours.",
                    "Indo-western co-ord set: A comfortable option if you want a modern look without much weight.",
                ]},
                {"h": "Colours that work", "bullets": [
                    "Jewel tones such as maroon, bottle green, royal blue and plum look rich in evening light and suit winter.",
                    "Pastels like powder pink or mint work for a daytime ceremony.",
                    "Avoid head-to-toe white or cream, and be careful with bridal red, because these can clash with what the bride or her family may wear. A quick message to a friend in the family is a good check.",
                ]},
                {"h": "Staying warm without hiding the outfit", "bullets": [
                    "Wear a thermal or full-sleeve inner under a thin kurta or blouse. Choose a neckline so it does not show.",
                    "Use a velvet or embroidered shrug, a cape-style jacket, or a pashmina-style shawl as part of the look.",
                    "Closed footwear such as juttis with socks if the floor is cold, and keep a small stole in the bag.",
                    "Carry a potli or small sling that holds a phone, a lip balm and a hand cream.",
                ]},
                {"h": "Checklist before you buy", "paras": [
                    "Check the fabric: velvet, brocade and heavier crepe hold warmth better than thin georgette. Read the size chart for bust and sleeve, because winter layers make a tight fit uncomfortable.",
                    "Keep jewellery simple and light, since you will be sitting and clicking photos. A pair of jhumkas and a bangle or two is enough if the outfit is embroidered.",
                ]},
            ],
            "faq": [
                ("Can I wear a saree to a winter engagement?", "Yes. Pick a heavier fabric, a full or elbow-sleeve blouse, and add a shawl or a warm wrap that fits the look."),
                ("Is black okay for a sagai?", "Many people avoid it for auspicious functions, though it is increasingly common in some families. Check with the host family, or pick a jewel tone instead."),
                ("What is easiest to wear for a long evening?", "An anarkali or a kurta set with a dupatta is usually the most comfortable, because it is easy to sit in, easy to layer and does not need constant adjusting."),
            ],
        },
        "hi": {
            "title": "सर्दियों में सगाई या रिंग सेरेमनी में क्या पहनें",
            "label": "स्टाइल नोट्स",
            "desc": "सर्दियों की सगाई में महिला मेहमानों के लिए आउटफ़िट आइडिया: क्या पहनें, कौन से रंग टालें, गर्म लेयर जो फिर भी ड्रेसी लगें, और खरीदने से पहले की चेकलिस्ट।",
            "card": "सगाई में मेहमान का आउटफ़िट: रंग, कपड़े और गर्म लेयर जो फ़ेस्टिव लगें।",
            "intro": [
                "दिसंबर और जनवरी में शादी के फ़ंक्शन खूब होते हैं, और सगाई अक्सर शाम को, खुले में या ठंडे बैंक्वेट हॉल में होती है। मेहमान को ऐसा आउटफ़िट चाहिए जो फ़ेस्टिव भी लगे और ठंड से भी बचाए।",
                "ये गाइड मेहमानों के लिए है, दुल्हन या उसके करीबी परिवार के लिए नहीं, और इसमें नियमों से ज़्यादा काम की सलाह है। हर परिवार के रीति-रिवाज अलग होते हैं, इसलिए शक हो तो मेज़बान परिवार से पूछ लें।",
            ],
            "sections": [
                {"h": "आउटफ़िट का प्रकार चुनें", "bullets": [
                    "अनारकली या लंबा कुर्ता सेट दुपट्टे के साथ: चलने-बैठने में आसान, ऊपर लेयर करना आसान, और शाम के समारोह के लिए काफ़ी ड्रेसी।",
                    "साड़ी: बहुत सुंदर विकल्प है, पर ठंड का ध्यान रखें। भारी कपड़ा और पूरी या कोहनी तक की आस्तीन वाला ब्लाउज़ चुनें।",
                    "लहंगा: करीबी रिश्तेदारों और शाम के फ़ंक्शन के लिए ठीक है, पर घंटों खड़े रहना हो तो भारी लहंगा थका देता है।",
                    "इंडो-वेस्टर्न को-ऑर्ड सेट: बिना ज़्यादा वज़न के मॉडर्न लुक चाहिए तो आरामदायक विकल्प।",
                ]},
                {"h": "ऐसे रंग जो जँचते हैं", "bullets": [
                    "मरून, बॉटल ग्रीन, रॉयल ब्लू और प्लम जैसे गहरे रंग शाम की रोशनी में रिच लगते हैं और सर्दी में जँचते हैं।",
                    "पाउडर पिंक या मिंट जैसे पेस्टल दिन के समारोह के लिए ठीक हैं।",
                    "पूरा सफ़ेद या क्रीम न पहनें, और दुल्हन वाले लाल रंग में सावधानी रखें, क्योंकि ये दुल्हन या उसके परिवार के रंगों से टकरा सकते हैं। परिवार में किसी जान-पहचान वाली से एक मैसेज करके पूछ लेना अच्छा रहता है।",
                ]},
                {"h": "आउटफ़िट छिपाए बिना गर्म रहना", "bullets": [
                    "पतले कुर्ते या ब्लाउज़ के नीचे थर्मल या फ़ुल-स्लीव इनर पहनें, और नेकलाइन का ध्यान रखें ताकि वो दिखे नहीं।",
                    "वेलवेट या कढ़ाईदार श्रग, केप स्टाइल जैकेट या पश्मीना जैसी शॉल को लुक का हिस्सा बनाइए।",
                    "फ़र्श ठंडा हो तो मोज़े के साथ बंद जूती या फ़ुटवेयर पहनें, और बैग में एक छोटा स्टोल रखें।",
                    "छोटा पोटली या स्लिंग लें जिसमें फ़ोन, लिप बाम और हैंड क्रीम आ जाए।",
                ]},
                {"h": "खरीदने से पहले चेकलिस्ट", "paras": [
                    "कपड़ा देखिए: वेलवेट, ब्रोकेड और भारी क्रेप पतले जॉर्जेट से ज़्यादा गर्मी रोकते हैं। बस्ट और आस्तीन की नाप साइज़ चार्ट में देखें, क्योंकि सर्दी की लेयर के साथ तंग फ़िट परेशान करता है।",
                    "ज्वेलरी सादी और हल्की रखें, क्योंकि आप बैठेंगी भी और फ़ोटो भी खिंचवाएँगी। आउटफ़िट कढ़ाईदार हो तो एक जोड़ी झुमके और एक-दो चूड़ियाँ काफ़ी हैं।",
                ]},
            ],
            "faq": [
                ("क्या सर्दियों की सगाई में साड़ी पहन सकती हूँ?", "हाँ। भारी कपड़ा चुनें, पूरी या कोहनी तक की आस्तीन का ब्लाउज़ लें, और लुक से मेल खाती शॉल या गर्म रैप जोड़ें।"),
                ("क्या सगाई में काला रंग ठीक है?", "कई लोग शुभ फ़ंक्शन में काले से बचते हैं, हालाँकि कुछ परिवारों में अब ये आम है। मेज़बान परिवार से पूछ लें, या उसकी जगह कोई गहरा रंग चुन लें।"),
                ("लंबी शाम के लिए सबसे आसान क्या रहेगा?", "अनारकली या दुपट्टे वाला कुर्ता सेट आमतौर पर सबसे आरामदायक रहता है, क्योंकि उसमें बैठना, लेयर करना आसान है और बार-बार ठीक नहीं करना पड़ता।"),
            ],
        },
    },
    {
        "slug": "bandhani-history-ancient-to-modern",
        "date": "2026-12-29", "cat": "saree", "photo": "u-bandhani-saree-blue-pink",
        "photo_note": "illustrative",
        "links": [("Bandhani sarees", "बांधनी साड़ी", "bandhani saree for women"),
                  ("Bandhani dupattas", "बांधनी दुपट्टे", "bandhani dupatta for women"),
                  ("Bandhani kurtis", "बांधनी कुर्ती", "bandhani kurti for women")],
        "related": ["saree-history-ancient-to-modern", "dupatta-history-ancient-to-modern", "banarasi-brocade-history-ancient-to-modern", "colour-combinations-kurta-dupatta-jewellery"],
        "en": {
            "title": "History of bandhani (bandhej): the tie-dye of Gujarat and Rajasthan",
            "label": "Fashion history",
            "desc": "Where bandhani comes from: the tied-dot technique, early references, the Khatri craftspeople of Kutch, colours and meanings, the gharchola, and how to buy real bandhani.",
            "card": "Bandhani history plainly told, with tips to spot real tie-dye and care for it.",
            "intro": [
                "Bandhani, also called bandhej, is cloth dotted with thousands of tiny tied knots before dyeing. Its early history is not fully settled, so we write only what our sources agree on and say where they differ.",
                "We read an encyclopaedia entry on Bandhani, a Deccan Herald feature, a Google Arts and Culture object page and a page from Khamir, a Kachchh craft organisation. Some of these are general sources, so treat dates as broad pointers.",
            ],
            "sections": [
                {"h": "What bandhani is, and where the name comes from", "paras": [
                    "Our sources link the name to a Sanskrit root meaning to tie or bind. The technique is simple to describe: the cloth is tied tightly with thread at many points and then dyed, so the tied spots resist the colour and stay as dots. Groups of dots make flowers, peacocks, waves and other designs.",
                    "The encyclopaedia entry says a metre of cloth can carry thousands of tiny knots, traditionally tied with the fingernails, and that some craftspeople in Rajasthan use a metal ring with a pointed nail. Making a fine piece can take from a couple of days to well over a month, according to a producer quoted by Deccan Herald.",
                ]},
                {"h": "How old is it?", "paras": [
                    "Nobody can give one firm date. The encyclopaedia entry says dyeing was done at Indus Valley sites very early and that Mohenjo-daro may have early traces of bandhani, but it states this cautiously and the evidence is about dyeing in general. It also says dots like bandhani dots can perhaps be seen in 6th-century paintings at the Ajanta Caves, again with a hedge.",
                    "The same entry says the first mention of a bandhani sari is in Banabhatta's Harshacharita, at a royal wedding. It gives no year, and the Khamir page's own date for the craft is unclear in print, so we leave out any exact century. What the sources agree on is that it is an old craft and that it was well established by the 18th century, when Deccan Herald says spotted scarves became known in English as bandanas.",
                ]},
                {"h": "Who made it, and where", "paras": [
                    "Gujarat is the main region named. The encyclopaedia entry credits the Khatri community of Kutch and Saurashtra, and Khamir says the Khatris are today the main producers in Gujarat and that they are Hindu or Muslim. Khamir also says the Khatris came to Kachchh from Sindh.",
                    "Origins are told differently in different places. Deccan Herald says some believe Muslim Khatri women brought the craft to Kutch, while some in Rajasthan credit the Neelgar and Chippa communities. Towns named across the sources include Bhuj, Mandvi, Jamnagar and Pethapur in Gujarat, and Jaipur, Udaipur, Ajmer and Bikaner in Rajasthan. Rajasthan's colours and designs differ from Kutch and Saurashtra.",
                ]},
                {"h": "Colours and what they mean", "paras": [
                    "The encyclopaedia entry lists yellow, red, blue, green and black as the main colours. It says the lightest colour goes on first and the cloth is tied again and dyed darker. It cites a 19th-century source for natural dyes such as red and indigo from flowers and yellow from turmeric with buttermilk. Khamir says chemical dyes took over after the 1956 Kachchh earthquake, and Deccan Herald says synthetic colours are used today.",
                    "On meaning, the entry says red is linked to marriage and married women, yellow to spring and childbirth, and black and maroon to mourning. It adds that in Rajasthan a yellow sari with a broad red border is a gift for a new mother. Custom varies by family, so ask your elders if the colour matters for an occasion.",
                ]},
                {"h": "The gharchola and the wedding", "paras": [
                    "Several sources say Gujarati brides wear a bandhani gharchola (spelled several ways) for the wedding. Khamir calls it the traditional wedding odhani of Gujarati Hindu and Jain brides, while the encyclopaedia entry and Deccan Herald describe it as a sari. Khamir adds that the chandrokhani is worn by Muslim brides. The sources do not agree on whether it is a sari or an odhani, so we simply say it is a bandhani wedding garment.",
                ]},
                {"h": "What this means when you buy and style it", "bullets": [
                    "Spot the difference: Real bandhani is tied by hand, so the dots are slightly uneven and the cloth puckers a little at each dot. A perfectly flat, identical dot pattern is probably a printed imitation. Many listings do not say which it is, so read the description and customer photos.",
                    "Fabric: The traditional cloths named are georgette and malmal (a fine cotton), and chiffon and crepe are used now. Cotton-type fabric is more comfortable in warm weather, georgette drapes better for evening.",
                    "Colour fastness: The encyclopaedia entry says some traditional colours fade or wash off easily. Wash a new piece alone the first time, in cold water with mild soap, and dry it in shade.",
                    "Styling: Bandhani is already busy, so keep the rest simple: plain bottoms with a bandhani dupatta, or a bandhani kurti with plain palazzo, and light jewellery in gold or oxidised tones. Our colour combination guide helps with pairing.",
                    "Occasion: A bandhani dupatta or saree works for festivals, haldi and day functions. For a formal evening pick a deeper shade in a softer fabric.",
                ]},
            ],
            "faq": [
                ("What is the difference between bandhani and bandhej?", "They are two names for the same tie-dye craft. Both come from the idea of tying the cloth before dyeing it, and you will also see spellings like bandhni."),
                ("How do I know if bandhani is handmade?", "Look for small, slightly uneven dots and tiny puckers where the cloth was tied. A flat, perfectly uniform dot print is likely printed. Seller descriptions and customer photos help you decide."),
                ("How should I wash a bandhani dupatta or saree?", "Wash it separately in cold water with mild soap for the first few washes, because some colours can run. Do not soak it for long, and dry it in the shade."),
            ],
        },
        "hi": {
            "title": "बांधनी (बंधेज) का इतिहास: गुजरात और राजस्थान की टाई-डाई कला",
            "label": "फ़ैशन इतिहास",
            "desc": "बांधनी कहाँ से आई: गाँठें बाँधकर रंगने की तकनीक, शुरुआती ज़िक्र, कच्छ के खत्री कारीगर, रंग और उनके मायने, घरचोला, और असली बांधनी कैसे पहचानें।",
            "card": "बांधनी का इतिहास सरल भाषा में, असली टाई-डाई पहचानने और देखभाल की टिप्स के साथ।",
            "intro": [
                "बांधनी, जिसे बंधेज भी कहते हैं, वो कपड़ा है जिसे रंगने से पहले हज़ारों छोटी गाँठों से बाँधा जाता है। इसके शुरुआती इतिहास पर पूरी सहमति नहीं है, इसलिए हम वही लिखते हैं जिस पर हमारे स्रोत सहमत हैं और जहाँ फ़र्क़ है वहाँ बता देते हैं।",
                "हमने बांधनी पर एक ज्ञानकोश का लेख, Deccan Herald का एक फ़ीचर, Google Arts and Culture का एक पेज और कच्छ की शिल्प संस्था Khamir का एक पेज पढ़ा। इनमें कुछ आम स्रोत हैं, इसलिए तारीख़ों को मोटा संकेत ही समझें।",
            ],
            "sections": [
                {"h": "बांधनी क्या है और नाम कहाँ से आया", "paras": [
                    "हमारे स्रोत नाम को संस्कृत के उस मूल से जोड़ते हैं जिसका मतलब बाँधना है। तकनीक सीधी है: कपड़े को कई जगह धागे से कसकर बाँधा जाता है और फिर रंगा जाता है, इसलिए बँधी हुई जगहों पर रंग नहीं चढ़ता और वहाँ बिंदियाँ बन जाती हैं। इन बिंदियों के समूह से फूल, मोर, लहरें और दूसरे डिज़ाइन बनते हैं।",
                    "ज्ञानकोश के लेख के अनुसार एक मीटर कपड़े में हज़ारों छोटी गाँठें हो सकती हैं, जो पारंपरिक रूप से नाख़ूनों से बाँधी जाती थीं, और राजस्थान में कुछ कारीगर नुकीली कील वाली धातु की अँगूठी इस्तेमाल करते हैं। Deccan Herald में एक उत्पादक के हवाले से लिखा है कि बारीक टुकड़ा बनने में कुछ दिन से लेकर महीने भर से ज़्यादा लग सकता है।",
                ]},
                {"h": "कितनी पुरानी है?", "paras": [
                    "कोई एक पक्की तारीख़ नहीं बताई जा सकती। ज्ञानकोश का लेख कहता है कि सिंधु घाटी की जगहों पर रंगाई बहुत पहले हो चुकी थी और मोहनजोदड़ो में बांधनी के शुरुआती निशान हो सकते हैं, पर वो ये बात सावधानी से कहता है और सबूत आम रंगाई के हैं। वो ये भी कहता है कि बांधनी जैसी बिंदियाँ शायद अजंता गुफाओं की छठी सदी की चित्रकारी में दिखती हैं, ये भी अनिश्चितता के साथ।",
                    "उसी लेख के अनुसार बांधनी साड़ी का पहला ज़िक्र बाणभट्ट के हर्षचरित में एक शाही विवाह के प्रसंग में मिलता है। उसमें कोई साल नहीं दिया है, और Khamir के पेज पर शिल्प की अपनी तारीख़ छपाई में साफ़ नहीं है, इसलिए हम कोई सटीक सदी नहीं लिख रहे। स्रोत इस पर सहमत हैं कि ये पुराना शिल्प है और 18वीं सदी तक काफ़ी जमा हुआ था, जब Deccan Herald के अनुसार धब्बेदार स्कार्फ़ अंग्रेज़ी में \"बंडाना\" कहलाने लगे।",
                ]},
                {"h": "किसने बनाई और कहाँ", "paras": [
                    "मुख्य इलाक़ा गुजरात बताया गया है। ज्ञानकोश का लेख कच्छ और सौराष्ट्र के खत्री समुदाय को इसका श्रेय देता है, और Khamir के अनुसार आज गुजरात में खत्री ही मुख्य उत्पादक हैं, जो हिंदू या मुसलमान हैं। Khamir ये भी कहता है कि खत्री सिंध से कच्छ आए थे।",
                    "शुरुआत की कहानी अलग-अलग जगह अलग है। Deccan Herald के अनुसार कुछ लोग मानते हैं कि मुस्लिम खत्री महिलाएँ ये कला कच्छ लाईं, जबकि राजस्थान में कुछ लोग नीलगर और छीपा समुदायों को श्रेय देते हैं। स्रोतों में भुज, मांडवी, जामनगर और पेठापुर (गुजरात), और जयपुर, उदयपुर, अजमेर और बीकानेर (राजस्थान) जैसे शहर आते हैं। राजस्थान के रंग और डिज़ाइन कच्छ और सौराष्ट्र से अलग होते हैं।",
                ]},
                {"h": "रंग और उनके मायने", "paras": [
                    "ज्ञानकोश का लेख पीला, लाल, नीला, हरा और काला मुख्य रंग गिनाता है। वो बताता है कि सबसे हल्का रंग पहले चढ़ता है, फिर कपड़ा दोबारा बाँधकर गहरे रंग में रंगा जाता है। वो 19वीं सदी के एक स्रोत के हवाले से प्राकृतिक रंगों का ज़िक्र करता है, जैसे फूलों से लाल और नील, और छाछ के साथ हल्दी से पीला। Khamir के अनुसार 1956 के कच्छ भूकंप के बाद रासायनिक रंग हावी हो गए, और Deccan Herald कहता है कि आज सिंथेटिक रंग इस्तेमाल होते हैं।",
                    "मायनों के बारे में लेख कहता है कि लाल शादी और सुहागिनों से जुड़ा है, पीला वसंत और संतान जन्म से, और काला व मैरून शोक से। वो जोड़ता है कि राजस्थान में चौड़ी लाल किनारी वाली पीली साड़ी नई माँ को उपहार में दी जाती है। रीति परिवार के हिसाब से बदलती है, इसलिए किसी मौक़े पर रंग मायने रखता हो तो बड़ों से पूछ लें।",
                ]},
                {"h": "घरचोला और शादी", "paras": [
                    "कई स्रोत कहते हैं कि गुजराती दुल्हनें शादी में बांधनी का घरचोला पहनती हैं (इसकी वर्तनी कई तरह से लिखी जाती है)। Khamir इसे गुजराती हिंदू और जैन दुल्हनों की पारंपरिक शादी की ओढ़नी कहता है, जबकि ज्ञानकोश का लेख और Deccan Herald इसे साड़ी बताते हैं। Khamir ये भी जोड़ता है कि चंद्रोखानी मुस्लिम दुल्हनें पहनती हैं। साड़ी या ओढ़नी पर स्रोत एक राय नहीं रखते, इसलिए हम इतना ही कहते हैं कि ये बांधनी का शादी का परिधान है।",
                ]},
                {"h": "खरीदते और पहनते समय इसका मतलब", "bullets": [
                    "फ़र्क़ पहचानें: असली बांधनी हाथ से बाँधी जाती है, इसलिए बिंदियाँ थोड़ी ऊँची-नीची होती हैं और हर बिंदी पर कपड़ा हल्का सिकुड़ा दिखता है। बिल्कुल सपाट और एक जैसी बिंदियाँ शायद प्रिंटेड नक़ल हैं। कई लिस्टिंग में ये नहीं लिखा होता, इसलिए डिस्क्रिप्शन और ग्राहकों की फ़ोटो देखें।",
                    "कपड़ा: पारंपरिक रूप से जॉर्जेट और मलमल (बारीक सूती) बताए गए हैं, और आज शिफ़ॉन और क्रेप भी चलते हैं। गर्मी में सूती किस्म का कपड़ा आरामदेह है, शाम के लिए जॉर्जेट बेहतर गिरता है।",
                    "रंग पक्का है या नहीं: ज्ञानकोश के अनुसार कुछ पारंपरिक रंग आसानी से फीके पड़ते या धुल जाते हैं। नए कपड़े को पहली बार अकेले, ठंडे पानी और हल्के साबुन से धोएँ और छाँव में सुखाएँ।",
                    "स्टाइलिंग: बांधनी पहले से भरी-भरी होती है, इसलिए बाक़ी चीज़ें सादी रखें: सादे बॉटम के साथ बांधनी दुपट्टा, या बांधनी कुर्ती के साथ सादा पलाज़ो, और सुनहरे या ऑक्सीडाइज़्ड टोन के हल्के गहने। मैचिंग में हमारी कलर कॉम्बिनेशन गाइड मदद करेगी।",
                    "मौक़ा: बांधनी का दुपट्टा या साड़ी त्योहार, हल्दी और दिन के फ़ंक्शन में जँचती है। औपचारिक शाम के लिए नरम कपड़े में गहरा शेड चुनें।",
                ]},
            ],
            "faq": [
                ("बांधनी और बंधेज में क्या फ़र्क़ है?", "ये एक ही टाई-डाई शिल्प के दो नाम हैं। दोनों कपड़े को रंगने से पहले बाँधने के विचार से आते हैं, और आपको बांधनी की जगह \"बंधनी\" जैसी वर्तनी भी दिखेगी।"),
                ("कैसे पता करें कि बांधनी हाथ की बनी है?", "छोटी, थोड़ी ऊँची-नीची बिंदियाँ और हर बिंदी पर हल्की सिकुड़न देखें। सपाट और बिल्कुल एक जैसी बिंदियों वाला प्रिंट शायद छपा हुआ है। विक्रेता का डिस्क्रिप्शन और ग्राहकों की फ़ोटो मदद करती हैं।"),
                ("बांधनी दुपट्टा या साड़ी कैसे धोएँ?", "शुरू के कुछ वॉश में इसे अकेले, ठंडे पानी और हल्के साबुन से धोएँ, क्योंकि कुछ रंग छूट सकते हैं। देर तक भिगोएँ नहीं और छाँव में सुखाएँ।"),
            ],
        },
    },
    {
        "slug": "pongal-2027-outfit-ideas-cooking-kolam-family",
        "date": "2026-12-29", "cat": "kurti", "photo": "u-pongal-pot-kolam",
        "photo_note": "illustrative",
        "body_photos": [{"photo": "u-half-saree-green-pink", "after": 1,
                         "alt": {"en": "Woman twirling in a green and pink cotton half saree with jasmine flowers in her hair",
                                 "hi": "बालों में चमेली के फूलों के साथ हरी-गुलाबी सूती हाफ़ साड़ी में घूमती एक महिला"}}],
        "links": [("Cotton sarees for women", "महिलाओं की सूती साड़ियाँ", "cotton saree for women"),
                  ("Cotton kurta set with dupatta", "दुपट्टे वाला सूती कुर्ता सेट", "cotton kurta set with dupatta for women"),
                  ("Jutti or flats for women", "महिलाओं की जूती या फ्लैट्स", "jutti for women")],
        "related": ["lohri-makar-sankranti-outfit-ideas", "saree-comfort-all-day-wedding", "fabric-guide-cotton-rayon-georgette", "jutti-size-fit-break-in", "plain-kurta-set-four-ways"],
        "en": {
            "title": "Pongal 2027 outfit ideas: easy looks for cooking, kolam and family visits",
            "label": "Seasonal style",
            "desc": "What to wear for Pongal 2027 (14 to 17 January): comfortable cotton sarees and kurta sets for cooking outdoors, drawing kolam and visiting family, with footwear tips.",
            "card": "Cotton sarees and kurta sets that work for the pot, the kolam and the visits.",
            "intro": [
                "Pongal is a four-day harvest festival in mid-January. The two sources we read, redBus and HinduTone, give Thursday 14 January 2027 as Bhogi and Friday 15 January as Thai Pongal, the main day, followed by Mattu Pongal on Saturday 16 and Kaanum Pongal on Sunday 17. Another listing says only that Pongal falls on or around 14 January, so check your local panchang or calendar.",
                "Both sources say families bathe early and wear new or clean clothes. They do not set fixed colours, so this guide is about comfort and ease, not rules. You will be bending, sitting on the floor and standing near a fire, and the outfit should allow all that.",
            ],
            "sections": [
                {"h": "Thai Pongal morning: the pot and the kolam", "paras": [
                    "The sources describe a new clay pot of rice and milk cooked outdoors at sunrise until it boils over, and a kolam drawn in rice flour at the doorstep before sunrise. That means early hours, floor-level work and a flame nearby.",
                ], "bullets": [
                    "Fabric: Cotton or cotton-blend is the most comfortable for heat from the stove and for long hours. Avoid very flowy synthetic fabric near an open flame.",
                    "Dupatta: Pin it at the shoulder or tuck it in so it does not swing near the fire. Many people skip it for the cooking and add it later for photos and visits.",
                    "Saree: A cotton saree with pleats pinned at the waist and the pallu pinned to the blouse stays in place while you bend to draw the kolam. Our all-day saree comfort guide has more pinning tips.",
                    "Kurta set: A straight kurta with palazzo or pants and a light dupatta is quicker to put on and easier to sit in than a saree.",
                ]},
                {"h": "A simple plan for the four days", "bullets": [
                    "Bhogi (14 January): The sources describe a clearing-out day with a small fire before dawn. Wear something easy and comfortable, and keep a light shawl for the early cold.",
                    "Thai Pongal (15 January): Your best outfit of the festival, since this is the main day and the day for photos with family. A fresh cotton saree or a new kurta set fits the new-clothes custom.",
                    "Mattu Pongal (16 January): The sources describe cattle being bathed, decorated and fed. If you are going to a village or a farm, wear practical clothes and closed or easy flat footwear.",
                    "Kaanum Pongal (17 January): Family visits and outings. A lighter, brighter kurta set or saree with a bit of jewellery works well.",
                ]},
                {"h": "Colour and jewellery", "paras": [
                    "The pages we read do not prescribe colours. Retailers often suggest yellow, green and similar festive shades, and those suit the harvest feeling, but wear what you like. Cotton in a bright solid colour with a contrast border looks festive without needing heavy work.",
                    "Keep jewellery light for a day of cooking and sitting on the floor: small jhumkas, thin bangles and a simple chain. Heavy earrings can get tiring. Our guide on wearing heavy earrings comfortably helps if you want a bigger pair for the evening.",
                ]},
                {"h": "Footwear that works at a festival at home", "paras": [
                    "Many homes ask visitors to remove footwear at the door, and you may be walking across a courtyard or yard. Pick flats or jutti that slip on and off easily and are comfortable on rough ground. If you are buying a new pair, break them in at home first, as our jutti size and fit guide explains.",
                ]},
                {"h": "What this means when you buy", "bullets": [
                    "Read the fabric line in the description and choose pure cotton or cotton blend for the cooking day.",
                    "Check the length and the size chart if you plan to sit on the floor, since a very narrow kurta or straight skirt limits movement.",
                    "Order a few days early. Festival weeks can slow delivery, and you want time to wash and iron the outfit.",
                    "Wash new cotton once before wearing so any stiffness and extra dye come out.",
                ]},
            ],
            "faq": [
                ("When is Pongal in 2027?", "The sources we read give Thursday 14 January as Bhogi and Friday 15 January as Thai Pongal, with the festival running to 17 January. One source says Thai Pongal can fall a day earlier in some countries, so check a calendar for your location."),
                ("Is there a fixed colour for Pongal?", "The pages we read say families wear new or clean clothes but give no fixed colour. Yellow, green and bright solids are popular choices, but you can wear any colour you like."),
                ("What should I wear to cook Pongal outdoors?", "Pick breathable cotton, pin your dupatta or pallu so it stays away from the flame, and wear footwear that is easy to take off. A kurta set is often easier than a saree for this part of the day."),
            ],
        },
        "hi": {
            "title": "पोंगल 2027 आउटफ़िट आइडियाज़: खाना बनाने, कोलम और परिवार से मिलने के लिए आसान लुक",
            "label": "सीज़नल स्टाइल",
            "desc": "पोंगल 2027 (14 से 17 जनवरी) में क्या पहनें: बाहर पोंगल पकाने, कोलम बनाने और परिवार से मिलने के लिए आरामदेह सूती साड़ी और कुर्ता सेट, फ़ुटवियर टिप्स के साथ।",
            "card": "सूती साड़ी और कुर्ता सेट जो पोंगल की हांडी, कोलम और मुलाक़ातों में आरामदेह रहें।",
            "intro": [
                "पोंगल जनवरी के बीच में चार दिन चलने वाला फ़सल का त्योहार है। हमारे दो स्रोत, redBus और HinduTone, गुरुवार 14 जनवरी 2027 को भोगी और शुक्रवार 15 जनवरी को थाई पोंगल (मुख्य दिन) बताते हैं, फिर शनिवार 16 को मट्टू पोंगल और रविवार 17 को कनुम पोंगल। एक और लिस्टिंग सिर्फ़ इतना कहती है कि पोंगल 14 जनवरी के आसपास पड़ता है, इसलिए अपने इलाक़े का पंचांग या कैलेंडर देख लें।",
                "दोनों स्रोत कहते हैं कि परिवार जल्दी नहाकर नए या साफ़ कपड़े पहनते हैं। वो कोई तय रंग नहीं बताते, इसलिए ये गाइड आराम और सहूलियत के बारे में है, नियमों के बारे में नहीं। आप झुकेंगी, फ़र्श पर बैठेंगी और आग के पास खड़ी होंगी, और आउटफ़िट को इन सबकी छूट देनी चाहिए।",
            ],
            "sections": [
                {"h": "थाई पोंगल की सुबह: हांडी और कोलम", "paras": [
                    "स्रोत बताते हैं कि सूर्योदय के समय बाहर नई मिट्टी की हांडी में चावल और दूध उबाल आने तक पकाए जाते हैं, और सूरज निकलने से पहले दरवाज़े पर चावल के आटे से कोलम बनता है। यानी सुबह जल्दी, फ़र्श पर काम और पास में आग।",
                ], "bullets": [
                    "कपड़ा: चूल्हे की गर्मी और लंबे समय के लिए सूती या सूती मिक्स सबसे आरामदेह रहता है। खुली आग के पास बहुत लहराता सिंथेटिक कपड़ा न पहनें।",
                    "दुपट्टा: इसे कंधे पर पिन कर लें या खोंस लें ताकि आग के पास न झूले। कई लोग खाना बनाते समय दुपट्टा नहीं लेते और बाद में फ़ोटो और मुलाक़ात के लिए ओढ़ लेते हैं।",
                    "साड़ी: कमर पर पिन की हुई प्लीट्स और ब्लाउज़ पर पिन किया पल्लू वाली सूती साड़ी कोलम बनाने के लिए झुकते समय टिकी रहती है। पिन लगाने की और टिप्स हमारी सारा दिन आरामदेह साड़ी वाली गाइड में हैं।",
                    "कुर्ता सेट: पलाज़ो या पैंट के साथ सीधा कुर्ता और हल्का दुपट्टा साड़ी से जल्दी पहना जाता है और बैठने में आसान है।",
                ]},
                {"h": "चार दिनों का आसान प्लान", "bullets": [
                    "भोगी (14 जनवरी): स्रोत इसे सफ़ाई वाला दिन बताते हैं, जिसमें भोर से पहले छोटी आग जलती है। आसान और आरामदेह कपड़े पहनें और सुबह की ठंड के लिए हल्की शॉल रखें।",
                    "थाई पोंगल (15 जनवरी): त्योहार का आपका सबसे अच्छा आउटफ़िट, क्योंकि यही मुख्य दिन है और परिवार के साथ फ़ोटो का दिन है। नई सूती साड़ी या नया कुर्ता सेट नए कपड़े पहनने की रीति के साथ मेल खाता है।",
                    "मट्टू पोंगल (16 जनवरी): स्रोत बताते हैं कि इस दिन पशुओं को नहलाया, सजाया और खिलाया जाता है। गाँव या खेत जा रही हों तो व्यावहारिक कपड़े और बंद या आसान फ़्लैट फ़ुटवियर पहनें।",
                    "कनुम पोंगल (17 जनवरी): परिवार से मिलना और घूमना। हल्का, चटक कुर्ता सेट या साड़ी और थोड़ी ज्वेलरी अच्छी लगती है।",
                ]},
                {"h": "रंग और ज्वेलरी", "paras": [
                    "हमारे पढ़े पेजों में रंग तय नहीं किए गए हैं। दुकानें अक्सर पीला, हरा और ऐसे ही त्योहारी रंग सुझाती हैं, जो फ़सल के माहौल से मेल खाते हैं, पर जो पसंद हो वही पहनें। चटक सादे रंग की सूती साड़ी या सूट पर कंट्रास्ट बॉर्डर भारी काम के बिना भी त्योहारी लगता है।",
                    "खाना बनाने और फ़र्श पर बैठने वाले दिन ज्वेलरी हल्की रखें: छोटे झुमके, पतली चूड़ियाँ और सादी चेन। भारी बालियाँ थका देती हैं। शाम को बड़े झुमके पहनने हों तो हमारी भारी झुमके आराम से पहनने वाली गाइड काम आएगी।",
                ]},
                {"h": "घर के त्योहार में काम आने वाला फ़ुटवियर", "paras": [
                    "कई घरों में मेहमान दरवाज़े पर चप्पल उतारते हैं, और आपको आँगन या कच्ची ज़मीन पर भी चलना पड़ सकता है। ऐसे फ़्लैट या जूती चुनें जो आसानी से पहनी-उतारी जा सकें और खुरदरी ज़मीन पर आरामदेह हों। नई जोड़ी लें तो पहले घर पर पहनकर नरम कर लें, जैसा हमारी जूती साइज़ और फ़िट गाइड बताती है।",
                ]},
                {"h": "खरीदते समय इसका मतलब", "bullets": [
                    "डिस्क्रिप्शन में कपड़े की लाइन पढ़ें और खाना बनाने वाले दिन के लिए शुद्ध सूती या सूती मिक्स चुनें।",
                    "फ़र्श पर बैठना हो तो लंबाई और साइज़ चार्ट देखें, क्योंकि बहुत तंग कुर्ता या सीधी स्कर्ट चलने-बैठने में रुकावट बनती है।",
                    "कुछ दिन पहले ऑर्डर करें। त्योहार के हफ़्ते में डिलीवरी धीमी हो सकती है, और आपको धोने-प्रेस करने का समय चाहिए।",
                    "नया सूती कपड़ा पहनने से पहले एक बार धो लें ताकि अकड़न और ज़्यादा रंग निकल जाए।",
                ]},
            ],
            "faq": [
                ("2027 में पोंगल कब है?", "हमारे पढ़े स्रोत गुरुवार 14 जनवरी को भोगी और शुक्रवार 15 जनवरी को थाई पोंगल बताते हैं, और त्योहार 17 जनवरी तक चलता है। एक स्रोत कहता है कि कुछ देशों में थाई पोंगल एक दिन पहले पड़ सकता है, इसलिए अपने स्थान का कैलेंडर देख लें।"),
                ("क्या पोंगल का कोई तय रंग है?", "हमारे पढ़े पेज कहते हैं कि परिवार नए या साफ़ कपड़े पहनते हैं, पर कोई तय रंग नहीं बताते। पीला, हरा और चटक सादे रंग लोकप्रिय हैं, पर आप कोई भी पसंदीदा रंग पहन सकती हैं।"),
                ("बाहर पोंगल पकाते समय क्या पहनें?", "हवादार सूती कपड़ा चुनें, दुपट्टा या पल्लू पिन करें ताकि आग से दूर रहे, और आसानी से उतरने वाला फ़ुटवियर पहनें। दिन के इस हिस्से के लिए कुर्ता सेट अक्सर साड़ी से आसान रहता है।"),
            ],
        },
    },
    {
        "slug": "anarkali-history-ancient-to-modern",
        "date": "2026-12-30", "cat": "kurti", "photo": "p-anarkali",
        "photo_note": "illustrative",
        "links": [("Anarkali suits for women", "महिलाओं के अनारकली सूट", "anarkali suit for women"),
                  ("Anarkali kurtis", "अनारकली कुर्ती", "anarkali kurti for women"),
                  ("Churidar leggings", "चूड़ीदार लेगिंग्स", "churidar leggings for women")],
        "related": ["salwar-kameez-history-ancient-to-modern", "kurta-kurti-history-ancient-to-modern", "lehenga-history-ancient-to-modern", "wedding-guest-lehenga-saree-anarkali", "dupatta-history-ancient-to-modern"],
        "en": {
            "title": "History of the Anarkali suit: legend, court dress and the film that made it famous",
            "label": "Fashion history",
            "desc": "Where the Anarkali suit gets its name, the court dress it is linked to, how a 1960 film made it famous, and how to pick the right length, flare and fabric today.",
            "card": "The Anarkali story told plainly, with tips on length, flare and styling.",
            "intro": [
                "The Anarkali is a long kameez that fits close to the waist and then flares out. Its history is partly legend, and our sources do not fully agree, so we write only what they share and say where they differ.",
                "We read two Wikipedia articles (on the Anarkali salwar kameez and on the peshwaz), a DNA India feature, a Utsavpedia article on the film Mughal-e-Azam and a Financial Express (Bangladesh) feature. Several are general sources, so treat dates as broad pointers.",
            ],
            "sections": [
                {"h": "The name and the legend", "paras": [
                    "The suit is named after Anarkali, said in the legend to be a courtesan at the court of the Mughal emperor Akbar who was punished over her bond with Prince Salim, the future Jahangir. The name is usually translated as a pomegranate bud.",
                    "Whether she really lived is doubtful. The Peshwaj article says plainly that historically Anarkali did not exist, the Financial Express feature says there is no concrete evidence of her in the Ain-i-Akbari or the Tuzuk-i-Jahangiri, and Utsavpedia says many historians doubt the story. DNA India, by contrast, treats the naming as fact. So the safest way to put it is that the dress is named after a legendary figure.",
                ]},
                {"h": "The court dress it is linked to", "paras": [
                    "The Wikipedia article on the peshwaz describes it as a costume of Mughal and nawabi court ladies, popular in the 17th century among Hindu and Muslim women, with a fitted bodice, a flared floor-length skirt and long slim sleeves. It calls the peshwaz the ancestor of the modern Anarkali. The Financial Express adds that Bengal, especially Dhaka, later adapted the style in the 17th and 18th centuries, and it also links the look to long silk and velvet frocks in 16th-century courts, but gives no source for that.",
                    "So the sources point to a Mughal-era court style with a fitted top and flared skirt as the root, but they give different centuries and places. We do not claim a single exact origin.",
                ]},
                {"h": "How a 1960 film made it famous", "paras": [
                    "Three sources link the suit's fame to the film Mughal-e-Azam (1960), in which Madhubala plays Anarkali. Utsavpedia describes the film's costume as fitted to the waist with an umbrella-shaped lower half, and notes the costumes were made by Delhi tailors skilled in zardozi and embroidered by specialists from Surat.",
                    "The sources differ on timing. Utsavpedia says the look was revived and made popular with the public in the mid-1960s, while DNA India says it became a popular trend in the 1970s and 1980s. We therefore say only that the film made the silhouette widely known and that it stayed in fashion for decades.",
                ]},
                {"h": "The Anarkali today", "paras": [
                    "Wikipedia lists floor-length, cape, jacket, layered, gown-style and palazzo versions, and the Financial Express says it is often paired with churidar bottoms and a light dupatta. Utsavpedia mentions floor-length and midi-flared versions, and the Peshwaj article says designers such as Ritu Kumar and Manish Malhotra have made it a popular wedding costume. The Financial Express also reports a recent revival on social media, with pastel versions worn with sneakers or statement jewellery.",
                ]},
                {"h": "What this means when you buy and style it", "bullets": [
                    "Length: A floor-length Anarkali looks formal and dramatic, a calf or midi length is easier to walk, sit and travel in. Check the length in the size chart against your height.",
                    "Fit at the top: The style depends on a snug bodice, so check chest and waist measurements, not just the size letter. Our guide on measuring size for online clothes helps.",
                    "Flare: A very full flare looks grand but takes a lot of fabric. If you will dance or climb stairs, a moderate flare is more manageable.",
                    "Bottoms: Churidar or a slim straight pant keeps the look classic, palazzo gives a relaxed version. Plain leggings in a matching or contrast shade are the easy option.",
                    "Dupatta and jewellery: A heavily worked Anarkali needs a lighter dupatta and simple earrings, while a plain one can carry a statement dupatta or bigger jhumkas.",
                    "Fabric: Check the fabric line in the description. A flared skirt in a light fabric moves nicely, a stiffer fabric holds the shape but feels heavier through a long function.",
                ]},
            ],
            "faq": [
                ("Why is it called an Anarkali suit?", "It is named after Anarkali, a figure from a legend set in the Mughal court. Historians doubt she was a real person, so the name rests on the legend and on the 1960 film that made the style famous."),
                ("What is the difference between an Anarkali and a regular straight kurta set?", "An Anarkali is fitted at the bodice and flares out from the waist or just below it, while a straight kurta falls in a line from the shoulder. Anarkalis are usually paired with churidar or a slim bottom."),
                ("Which length of Anarkali is easier to wear all day?", "A calf or midi-length Anarkali with a moderate flare is easier to walk and sit in than a full floor-length one. Floor-length suits formal evenings, when you will not be moving around much."),
            ],
        },
        "hi": {
            "title": "अनारकली सूट का इतिहास: किस्सा, दरबारी पोशाक और वो फ़िल्म जिसने इसे मशहूर किया",
            "label": "फ़ैशन इतिहास",
            "desc": "अनारकली सूट का नाम कहाँ से आया, किस दरबारी पोशाक से जुड़ा है, 1960 की फ़िल्म ने इसे कैसे मशहूर किया, और आज सही लंबाई, घेर और कपड़ा कैसे चुनें।",
            "card": "अनारकली की कहानी सरल भाषा में, लंबाई, घेर और स्टाइलिंग की टिप्स के साथ।",
            "intro": [
                "अनारकली एक लंबा कुर्ता है जो कमर तक फ़िट रहता है और फिर नीचे फैल जाता है। इसका इतिहास कुछ हद तक किस्से-कहानी पर टिका है और हमारे स्रोत पूरी तरह एकमत नहीं हैं, इसलिए हम वही लिखते हैं जिस पर वे सहमत हैं और जहाँ फ़र्क़ है वहाँ बता देते हैं।",
                "हमने Wikipedia के दो लेख (अनारकली सलवार कमीज़ और पेशवाज़ पर), DNA India का एक फ़ीचर, फ़िल्म मुग़ल-ए-आज़म पर Utsavpedia का लेख और Financial Express (बांग्लादेश) का एक फ़ीचर पढ़ा। इनमें कई आम स्रोत हैं, इसलिए तारीख़ों को मोटा संकेत ही समझें।",
            ],
            "sections": [
                {"h": "नाम और किस्सा", "paras": [
                    "सूट का नाम अनारकली पर है, जिसके बारे में किस्सा कहता है कि वो मुग़ल बादशाह अकबर के दरबार की एक नर्तकी थी और शहज़ादे सलीम (आगे चलकर जहाँगीर) से रिश्ते के कारण उसे सज़ा मिली। नाम का आम तौर पर मतलब अनार की कली किया जाता है।",
                    "वो सचमुच थी या नहीं, इस पर शक है। Peshwaj वाला लेख साफ़ कहता है कि इतिहास में अनारकली का कोई अस्तित्व नहीं था, Financial Express कहता है कि अकबर के समय की आईन-ए-अकबरी और जहाँगीर की तुज़ुक-ए-जहाँगीरी में उसका कोई ठोस सबूत नहीं मिलता, और Utsavpedia के अनुसार कई इतिहासकार इस कहानी को नहीं मानते। वहीं DNA India नाम को एक तथ्य की तरह लिखता है। इसलिए सबसे सुरक्षित बात यही है कि ये पोशाक एक किस्सों वाली शख़्सियत के नाम पर है।",
                ]},
                {"h": "किस दरबारी पोशाक से जुड़ी है", "paras": [
                    "पेशवाज़ पर Wikipedia का लेख इसे मुग़ल और नवाबी दरबार की महिलाओं की पोशाक बताता है, जो 17वीं सदी में हिंदू और मुस्लिम दोनों महिलाओं में लोकप्रिय थी, जिसमें फ़िट चोली, फ़र्श तक फैला घेरदार निचला हिस्सा और लंबी पतली आस्तीनें होती थीं। वो पेशवाज़ को आज की अनारकली का पूर्वज कहता है। Financial Express जोड़ता है कि बाद में 17वीं-18वीं सदी में बंगाल, ख़ासकर ढाका, ने ये शैली अपनाई, और वो इसे 16वीं सदी के दरबारों के लंबे रेशमी और मख़मली फ़्रॉक से भी जोड़ता है, पर इसका कोई स्रोत नहीं देता।",
                    "यानी स्रोत इस ओर इशारा करते हैं कि जड़ में मुग़ल दौर की कोई दरबारी शैली थी जिसमें फ़िट ऊपरी हिस्सा और घेरदार स्कर्ट था, पर वो अलग-अलग सदी और जगह बताते हैं। हम कोई एक पक्की शुरुआत का दावा नहीं करते।",
                ]},
                {"h": "1960 की फ़िल्म और शोहरत", "paras": [
                    "तीन स्रोत इस सूट की शोहरत को फ़िल्म मुग़ल-ए-आज़म (1960) से जोड़ते हैं, जिसमें मधुबाला ने अनारकली का किरदार निभाया। Utsavpedia फ़िल्म की पोशाक को कमर तक फ़िट और नीचे छतरीनुमा घेर वाली बताता है, और ये भी कि पोशाकें दिल्ली के ज़रदोज़ी में माहिर दर्ज़ियों ने बनाईं और सूरत के कारीगरों ने उन पर कढ़ाई की।",
                    "समय को लेकर स्रोत अलग-अलग हैं। Utsavpedia कहता है कि ये लुक 1960 के दशक के बीच में दोबारा लोकप्रिय हुआ, जबकि DNA India इसे 1970 और 80 के दशक का ट्रेंड बताता है। इसलिए हम बस इतना कहते हैं कि फ़िल्म ने ये सिल्हूट घर-घर पहुँचाया और ये दशकों तक चलन में रहा।",
                ]},
                {"h": "आज की अनारकली", "paras": [
                    "Wikipedia फ़र्श तक की, केप, जैकेट, लेयर्ड, गाउन-स्टाइल और पलाज़ो वाली अनारकली गिनाता है, और Financial Express के अनुसार इसे अक्सर चूड़ीदार और हल्के दुपट्टे के साथ पहना जाता है। Utsavpedia फ़र्श तक और मिडी घेरदार किस्में बताता है, और Peshwaj वाला लेख कहता है कि रितु कुमार और मनीष मल्होत्रा जैसे डिज़ाइनरों ने इसे शादियों की लोकप्रिय पोशाक बनाया है। Financial Express सोशल मीडिया पर हाल के दौर की वापसी का भी ज़िक्र करता है, जिसमें पेस्टल अनारकली स्नीकर्स या स्टेटमेंट गहनों के साथ पहनी जाती है।",
                ]},
                {"h": "खरीदते और पहनते समय इसका मतलब", "bullets": [
                    "लंबाई: फ़र्श तक की अनारकली औपचारिक और भव्य लगती है, पिंडली या मिडी लंबाई में चलना, बैठना और सफ़र करना आसान रहता है। साइज़ चार्ट में लंबाई अपनी ऊँचाई से मिलाकर देखें।",
                    "ऊपर की फ़िटिंग: इस स्टाइल की जान फ़िट चोली है, इसलिए सिर्फ़ साइज़ का अक्षर नहीं, छाती और कमर का नाप भी देखें। हमारी ऑनलाइन कपड़ों का साइज़ नापने वाली गाइड काम आएगी।",
                    "घेर: बहुत घेरदार अनारकली शानदार लगती है पर उसमें कपड़ा बहुत लगता है। नाचना हो या सीढ़ियाँ चढ़नी हों तो मध्यम घेर संभालना आसान रहता है।",
                    "बॉटम: चूड़ीदार या स्लिम सीधी पैंट लुक को क्लासिक रखती है, पलाज़ो आरामदेह वर्ज़न देता है। मैचिंग या कंट्रास्ट रंग की सादी लेगिंग आसान विकल्प है।",
                    "दुपट्टा और गहने: भारी काम वाली अनारकली के साथ हल्का दुपट्टा और सादे झुमके रखें, जबकि सादी अनारकली पर भारी दुपट्टा या बड़े झुमके जँचते हैं।",
                    "कपड़ा: डिस्क्रिप्शन में कपड़े की लाइन पढ़ें। हल्के कपड़े का घेर अच्छा लहराता है, कड़क कपड़ा शेप पकड़ता है पर लंबे फ़ंक्शन में भारी लग सकता है।",
                ]},
            ],
            "faq": [
                ("इसे अनारकली सूट क्यों कहते हैं?", "इसका नाम अनारकली पर है, जो मुग़ल दरबार के एक किस्से की किरदार है। इतिहासकार उसके असली होने पर शक करते हैं, इसलिए नाम किस्से और उस 1960 की फ़िल्म पर टिका है जिसने ये स्टाइल मशहूर किया।"),
                ("अनारकली और सीधे कुर्ता सेट में क्या फ़र्क़ है?", "अनारकली चोली पर फ़िट रहती है और कमर या उसके ज़रा नीचे से फैलती है, जबकि सीधा कुर्ता कंधे से सीधी लाइन में गिरता है। अनारकली के साथ आम तौर पर चूड़ीदार या स्लिम बॉटम पहना जाता है।"),
                ("सारा दिन पहनने के लिए कौन सी लंबाई आसान है?", "मध्यम घेर वाली पिंडली या मिडी लंबाई की अनारकली फ़र्श तक वाली से चलने-बैठने में आसान रहती है। फ़र्श तक की औपचारिक शाम के लिए ठीक है, जब ज़्यादा घूमना न हो।"),
            ],
        },
    },
    {
        "slug": "winter-static-cling-clothes-fix",
        "date": "2026-12-30", "cat": "kurti", "photo": "u-knit-sweater",
        "photo_note": "illustrative",
        "links": [("Cotton thermal inner for women", "महिलाओं का सूती थर्मल इनर", "cotton thermal inner for women"),
                  ("Cotton kurtis for women", "महिलाओं की सूती कुर्ती", "cotton kurti for women"),
                  ("Cotton dupattas", "सूती दुपट्टे", "cotton dupatta for women")],
        "related": ["thermals-under-kurti-suit-saree", "wash-store-woollens-at-home", "fabric-guide-cotton-rayon-georgette", "winter-night-suit-fabric-guide", "woollen-kurti-buying-guide"],
        "en": {
            "title": "Why your kurti and saree stick to you in winter, and how to stop static cling",
            "label": "Style notes",
            "desc": "Georgette and polyester clinging, crackling or sticking in winter? Why static cling happens in dry air and simple washing, drying and styling fixes that work at home.",
            "card": "Simple fixes for clothes that cling and crackle in dry winter air.",
            "intro": [
                "Many people notice in winter that a georgette saree or a polyester kurti sticks to the legs, rides up or crackles when taken off. This is static cling, and it is common in cold, dry weather.",
                "We read three laundry guides: Whirlpool, Snuggle and Mental Floss. Two of them come from appliance or fabric-softener brands, so we keep to the advice they share and skip product claims.",
            ],
            "sections": [
                {"h": "Why it happens", "paras": [
                    "All three guides say static is more common in dry air, and cold air is dry air. Whirlpool and Snuggle add that synthetic fabrics such as polyester and nylon are more prone to it than natural fibres, and that fabrics rubbing against each other, for example in a dryer, builds up charge. Whirlpool also says drying clothes too long makes it worse.",
                ]},
                {"h": "At the washing stage", "bullets": [
                    "Wash synthetic clothes separately from cotton and other natural fibres, as both Whirlpool and Snuggle suggest.",
                    "A fabric softener in the wash helps, according to all three guides. Add it in the final rinse as the bottle directs.",
                    "Do not overload the machine, as Whirlpool advises. Whirlpool also warns against putting vinegar in the washing machine, because it can damage parts.",
                ]},
                {"h": "At the drying stage", "bullets": [
                    "Line-dry when you can. Whirlpool and Snuggle both say air-drying avoids the friction of a tumble dryer, and most homes dry clothes on a line anyway.",
                    "If you use a dryer, take clothes out while still slightly damp. Both guides say over-drying increases static.",
                    "Shake the clothes out and hang or fold them promptly instead of leaving them in a heap.",
                ]},
                {"h": "While you are wearing it", "bullets": [
                    "Lightly mist the garment with water from a spray bottle, which Whirlpool, Mental Floss and Snuggle all mention. Do this on a plain washable fabric and test a hidden spot first.",
                    "Whirlpool suggests running a metal hanger over the clothes to discharge static while you are wearing them.",
                    "Choose natural fibres next to the skin. Both Whirlpool and Snuggle name cotton, wool and silk as less prone. A cotton inner under a georgette kurti or saree stops the synthetic cloth from rubbing directly on your legs or skin.",
                    "Raise humidity in the room. Whirlpool and Snuggle suggest a humidifier or houseplants, as dry air drives static.",
                ]},
                {"h": "What this means when you buy", "bullets": [
                    "Read the fabric line in the description. For daily winter wear, cotton or cotton blend is less likely to cling than pure polyester.",
                    "If you love a georgette or crepe saree, plan a cotton petticoat or inner and a cotton blouse lining so the fabric does not stick to your legs.",
                    "Wash new synthetic clothes separately before wearing, and avoid strong detergent or hot water that can leave fabric rough.",
                    "Pair synthetic dupattas with a cotton or wool top layer if the dupatta keeps clinging to your sweater. Our thermals and fabric guides cover layers in more detail.",
                ]},
            ],
            "faq": [
                ("Why does my saree stick to me only in winter?", "Winter air is dry, and dry air lets static charge build up. Synthetic fabrics like georgette, polyester and nylon are more prone to it than cotton, so they cling more in the cold."),
                ("Does fabric softener really help with static?", "All three guides we read say it does. Use it in the final rinse as the label says. Whirlpool advises against putting vinegar in the washing machine, because it can harm the machine parts."),
                ("Can I fix static quickly when I am already dressed?", "Lightly mist the clothes with water, or run a metal hanger over them as Whirlpool suggests. For the longer term, wear a cotton layer under synthetic clothes and keep the room less dry."),
            ],
        },
        "hi": {
            "title": "सर्दी में कुर्ती और साड़ी बदन से क्यों चिपकती है और स्टैटिक कैसे रोकें",
            "label": "स्टाइल नोट्स",
            "desc": "सर्दी में जॉर्जेट और पॉलिएस्टर चिपकते या चटचट करते हैं? सूखी हवा में स्टैटिक क्लिंग क्यों होता है और धोने, सुखाने और पहनने के आसान घरेलू उपाय।",
            "card": "सर्दी की सूखी हवा में चिपकते और चटकते कपड़ों के आसान उपाय।",
            "intro": [
                "सर्दियों में कई बार जॉर्जेट की साड़ी या पॉलिएस्टर की कुर्ती पैरों से चिपकती है, ऊपर चढ़ जाती है, या उतारते समय चटचट करती है। इसे स्टैटिक क्लिंग कहते हैं और ठंडे, सूखे मौसम में ये आम बात है।",
                "हमने तीन लॉन्ड्री गाइड पढ़ीं: Whirlpool, Snuggle और Mental Floss। इनमें दो एक अप्लायंस और एक फ़ैब्रिक सॉफ़्टनर ब्रांड की हैं, इसलिए हम वही सलाह लिख रहे हैं जो इनमें साझा है और किसी प्रोडक्ट के दावे छोड़ दिए हैं।",
            ],
            "sections": [
                {"h": "ऐसा क्यों होता है", "paras": [
                    "तीनों गाइड कहती हैं कि सूखी हवा में स्टैटिक ज़्यादा होता है, और ठंडी हवा सूखी होती है। Whirlpool और Snuggle जोड़ती हैं कि पॉलिएस्टर और नायलॉन जैसे सिंथेटिक कपड़े प्राकृतिक रेशों से ज़्यादा इसकी चपेट में आते हैं, और कपड़ों के आपस में रगड़ खाने से, जैसे ड्रायर में, चार्ज जमा होता है। Whirlpool ये भी कहती है कि कपड़े ज़रूरत से ज़्यादा सुखाने पर हालत और बिगड़ती है।",
                ]},
                {"h": "धोते समय", "bullets": [
                    "सिंथेटिक कपड़ों को सूती और दूसरे प्राकृतिक रेशों से अलग धोएँ, जैसा Whirlpool और Snuggle दोनों सुझाती हैं।",
                    "तीनों गाइड के अनुसार वॉश में फ़ैब्रिक सॉफ़्टनर मदद करता है। इसे बोतल पर लिखे तरीक़े से आख़िरी रिंस में डालें।",
                    "मशीन में ज़्यादा कपड़े न भरें, जैसा Whirlpool कहती है। Whirlpool मशीन में सिरका डालने से भी मना करती है, क्योंकि इससे पुर्ज़ों को नुक़सान हो सकता है।",
                ]},
                {"h": "सुखाते समय", "bullets": [
                    "हो सके तो रस्सी पर सुखाएँ। Whirlpool और Snuggle दोनों कहती हैं कि हवा में सुखाने से ड्रायर की रगड़ से बचा जाता है, और ज़्यादातर घरों में वैसे भी कपड़े रस्सी पर ही सूखते हैं।",
                    "ड्रायर इस्तेमाल करें तो कपड़े हल्के गीले रहते ही निकाल लें। दोनों गाइड कहती हैं कि ज़्यादा सुखाने से स्टैटिक बढ़ता है।",
                    "कपड़ों को झाड़कर तुरंत हैंगर पर टाँगें या तह करें, ढेर में न छोड़ें।",
                ]},
                {"h": "पहनते समय", "bullets": [
                    "कपड़े पर स्प्रे बोतल से पानी की हल्की फुहार मारें, जिसका ज़िक्र Whirlpool, Mental Floss और Snuggle तीनों करती हैं। ये सादे धोने लायक कपड़े पर करें और पहले किसी छिपी जगह पर जाँच लें।",
                    "Whirlpool पहने हुए कपड़ों पर धातु का हैंगर फेरने की सलाह देती है ताकि स्टैटिक निकल जाए।",
                    "त्वचा के पास प्राकृतिक रेशे रखें। Whirlpool और Snuggle दोनों सूती, ऊनी और रेशमी कपड़ों को कम प्रभावित बताती हैं। जॉर्जेट कुर्ती या साड़ी के नीचे सूती इनर सिंथेटिक कपड़े को सीधे पैरों या त्वचा पर रगड़ने से रोकता है।",
                    "कमरे में नमी बढ़ाएँ। Whirlpool और Snuggle ह्यूमिडिफ़ायर या घर के पौधे सुझाती हैं, क्योंकि सूखी हवा स्टैटिक की वजह है।",
                ]},
                {"h": "खरीदते समय इसका मतलब", "bullets": [
                    "डिस्क्रिप्शन में कपड़े की लाइन पढ़ें। रोज़ की सर्दी के पहनावे के लिए सूती या सूती मिक्स शुद्ध पॉलिएस्टर से कम चिपकता है।",
                    "जॉर्जेट या क्रेप साड़ी पसंद हो तो सूती पेटीकोट या इनर और सूती ब्लाउज़ अस्तर का इंतज़ाम रखें ताकि कपड़ा पैरों से न चिपके।",
                    "नए सिंथेटिक कपड़े पहनने से पहले अलग से धोएँ, और तेज़ डिटर्जेंट या गर्म पानी से बचें जो कपड़े को खुरदरा कर सकते हैं।",
                    "दुपट्टा बार-बार स्वेटर से चिपके तो सिंथेटिक दुपट्टे के साथ ऊपर सूती या ऊनी लेयर रखें। लेयर के बारे में हमारी थर्मल और फ़ैब्रिक गाइड में और जानकारी है।",
                ]},
            ],
            "faq": [
                ("मेरी साड़ी सिर्फ़ सर्दी में ही क्यों चिपकती है?", "सर्दी की हवा सूखी होती है और सूखी हवा में स्टैटिक चार्ज आसानी से जमा होता है। जॉर्जेट, पॉलिएस्टर और नायलॉन जैसे सिंथेटिक कपड़े सूती से ज़्यादा इसकी चपेट में आते हैं, इसलिए ठंड में ज़्यादा चिपकते हैं।"),
                ("क्या फ़ैब्रिक सॉफ़्टनर सच में स्टैटिक में मदद करता है?", "हमारी पढ़ी तीनों गाइड यही कहती हैं। इसे लेबल के हिसाब से आख़िरी रिंस में डालें। Whirlpool मशीन में सिरका डालने से मना करती है क्योंकि इससे मशीन के पुर्ज़ों को नुक़सान हो सकता है।"),
                ("कपड़े पहन लेने के बाद जल्दी से स्टैटिक कैसे हटाएँ?", "कपड़ों पर हल्की पानी की फुहार मारें, या Whirlpool के सुझाव के अनुसार उन पर धातु का हैंगर फेरें। लंबे समय के लिए सिंथेटिक कपड़ों के नीचे सूती लेयर पहनें और कमरे को कम सूखा रखें।"),
            ],
        },
    },
    {'slug': 'kanjivaram-silk-saree-history-ancient-to-modern',
     'date': '2026-12-31',
     'cat': 'saree',
     'photo': 'u-paithani-saree',
     'photo_note': 'illustrative',
     'links': [('Kanjivaram style silk sarees', 'कांजीवरम स्टाइल सिल्क साड़ी', 'kanjivaram silk saree for women'),
               ('Silk saree blouses', 'सिल्क साड़ी के ब्लाउज़', 'silk saree blouse readymade'),
               ('Saree storage covers', 'साड़ी स्टोरेज कवर', 'saree storage cover bags')],
     'related': ['saree-history-ancient-to-modern', 'banarasi-brocade-history-ancient-to-modern', 'warm-saree-winter-wedding', 'saree-blouse-choli-history'],
     'en': {'title': 'History of the Kanjivaram (Kanchipuram) silk saree: temple town to wedding trousseau',
            'label': 'Fashion history',
            'desc': "Where the Kanjivaram saree comes from: Kanchipuram's weavers, temple-inspired borders, how body and border are joined, the 2005-06 GI recognition, and how to buy one.",
            'card': 'Kanjivaram history plainly told, with tips on spotting the real thing and storing a silk saree.',
            'intro': ['The Kanjivaram, or Kanchipuram, saree is the heavy silk saree many South Indian families keep for weddings. Its early history is told in different ways, so we write only what our '
                      'sources agree on and flag where they differ.',
                      'We read four pages: a Wikipedia entry, a heritage feature on Live History India (2017), a Vikaspedia handloom page and the Kancheepuram district website. Treat the old dates as '
                      'broad pointers, not exact facts.'],
            'sections': [{'h': 'Where it comes from',
                          'paras': ['Kanchipuram is a temple town in Tamil Nadu. The Live History India feature notes a legend that the weavers descend from Sage Markanda, the weaver of the gods, and '
                                    'then says the historical record tells a different story. We treat the legend as a legend.',
                                    'On history, the feature says Kanchipuram was a Pallava capital from the 6th century CE, credits the Chola dynasty with patronage of the silk industry, and says it is '
                                    "believed that Raja Raja Chola I (985 to 1014 CE) invited weavers from Saurashtra. It places the big growth in Krishnadevaraya's reign (1509 to 1529 CE), with Devanga "
                                    'and Saligar weavers moving south from Andhra Pradesh. Vikaspedia only says the saree has been woven for over 400 years, and the district website says only that it '
                                    'goes back centuries and was once woven in temples. So the exact start is not settled.']},
                         {'h': 'How it is made',
                          'paras': ['All four sources say Kanjivaram uses pure mulberry silk with zari. The district website and the feature say the silk comes from Karnataka and the gold zari from '
                                    'Surat, not from Kanchipuram itself. Wikipedia and the district site say three shuttles are used.',
                                    'The body and the border (and the pallu, called the mundhi) are woven separately and then joined. Our sources use different words, with some saying interlocked and '
                                    'others stitched, but they agree the join is strong: even if the saree tears, the border will not detach. A zigzag line often marks the join between the body and the '
                                    'mundhi.']},
                         {'h': 'Temple motifs and designs',
                          'paras': ['Wikipedia says temple borders, checks, stripes and buttas (small floral motifs) are traditional designs, inspired by images and scriptures in South Indian temples '
                                    'and by leaves, birds and animals. Vikaspedia and the district website name rudraksham (rudraksha beads), gopuram (temple tower), mayilkan (peacock eye) and kuyilkan '
                                    "(nightingale's eye), and say early designs were simple gold lines or dots.",
                                    'The mundhi can carry larger pictures. Wikipedia says it may show paintings by Raja Ravi Varma or scenes from the Mahabharata and Ramayana.']},
                         {'h': 'GI recognition and fakes',
                          'paras': ['The Tamil Nadu government applied for Geographical Indication status in 2005, and the sources say it has been officially recognised since 2005-06. Vikaspedia says a '
                                    'saree sold as Kanchipuram should meet set standards for weight and zari and be made in the region. It also warns that many machine-made copies dominate markets.',
                                    'The district website lists practices that hurt the name, such as silk-cotton bodies, polyester borders and less gold and silver in the zari. It also says a zari '
                                    'testing unit was set up. None of our sources gives a numeric test a shopper can do at home.']},
                         {'h': 'What this means when you buy and style it',
                          'bullets': ['Ask for details: A genuine Kanjivaram listing should say pure silk, zari type and where it was woven. If a listing says none of this, treat it as a '
                                      'Kanjivaram-style saree and set your expectations accordingly.',
                                      'Check the join: On a handloom piece the body-to-pallu join is strong and visible as a zigzag line. Look at close-up photos of it.',
                                      'Weight and feel: It is a heavy saree by design. If you will be on your feet all day, plan a good pleat tuck and a comfortable blouse. Our all-day saree comfort '
                                      'guide helps.',
                                      'Style it simply: The border and pallu do the talking, so keep jewellery to one statement piece and a plain or matching blouse. See the blouse fit guide before you '
                                      'order one.',
                                      'Store it well (general advice, not from our sources): Keep it folded in a soft cotton cloth, not plastic, and refold along different lines every few months so the '
                                      'zari does not crack at the creases. Dry-clean it rather than washing at home.']}],
            'faq': [('Is Kanjivaram the same as Kanchipuram silk?',
                     'Yes. Kanjivaram, Kanjeevaram and Kanchipuram all refer to the silk saree woven in and around Kanchipuram in Tamil Nadu. Spellings vary, and the products sold as Kanjivaram-style '
                     'may not be made there.'),
                    ('Why is the border woven separately from the body?',
                     'Our sources say the border and body are woven separately and then joined, and that the join is so strong the border will not come off even if the saree tears. This is what gives '
                     'the contrast border its sharp look.'),
                    ('How do I care for a Kanjivaram saree?',
                     'This is general advice, not from our sources: dry-clean it, keep it away from perfume and direct sun, and store it folded in a cotton cloth. Refold it every few months along new '
                     'lines.')]},
     'hi': {'title': 'कांजीवरम (कांचीपुरम) सिल्क साड़ी का इतिहास: मंदिरों के शहर से दुल्हन के जोड़े तक',
            'label': 'फ़ैशन इतिहास',
            'desc': 'कांजीवरम साड़ी कहाँ से आई: कांचीपुरम के बुनकर, मंदिरों से प्रेरित बॉर्डर, बॉडी और बॉर्डर का जोड़, 2005-06 की GI मान्यता, और सोच-समझकर कैसे खरीदें।',
            'card': 'कांजीवरम का इतिहास सरल भाषा में, असली पहचानने और सिल्क साड़ी सँभालने की टिप्स के साथ।',
            'intro': ['कांजीवरम या कांचीपुरम साड़ी वो भारी सिल्क साड़ी है जिसे दक्षिण भारत के कई परिवार शादी के लिए रखते हैं। इसके शुरुआती इतिहास को अलग-अलग तरह से बताया जाता है, इसलिए हम वही लिखते हैं '
                      'जिस पर हमारे स्रोत सहमत हैं और जहाँ फ़र्क़ है वहाँ बता देते हैं।',
                      'हमने चार पेज पढ़े: Wikipedia का एक लेख, Live History India का एक हेरिटेज फ़ीचर (2017), Vikaspedia का हैंडलूम पेज और कांचीपुरम ज़िले की वेबसाइट। पुरानी तारीख़ों को मोटा संकेत '
                      'समझें, पक्का तथ्य नहीं।'],
            'sections': [{'h': 'कहाँ से आई',
                          'paras': ['कांचीपुरम तमिलनाडु का मंदिरों वाला शहर है। Live History India का फ़ीचर एक किंवदंती बताता है कि यहाँ के बुनकर देवताओं के बुनकर ऋषि मार्कंडेय के वंशज हैं, और फिर कहता '
                                    'है कि ऐतिहासिक तथ्य कुछ और कहानी कहते हैं। हम इसे किंवदंती ही मानते हैं।',
                                    'इतिहास के बारे में फ़ीचर कहता है कि कांचीपुरम छठी सदी ईस्वी से पल्लवों की राजधानी था, सिल्क उद्योग को चोल वंश के संरक्षण का श्रेय देता है, और कहता है कि माना जाता है '
                                    'राजराज चोल प्रथम (985 से 1014 ईस्वी) ने सौराष्ट्र से बुनकरों को बुलाया था। बड़ा विकास वो कृष्णदेवराय के शासन (1509 से 1529 ईस्वी) में रखता है, जब देवांग और सालिगर '
                                    'बुनकर आंध्र प्रदेश से दक्षिण आए। Vikaspedia सिर्फ़ इतना कहता है कि साड़ी 400 साल से ज़्यादा से बुनी जा रही है, और ज़िले की वेबसाइट कहती है कि ये सदियों पुरानी है और '
                                    'कभी मंदिरों में बुनी जाती थी। यानी शुरुआत की सही तारीख़ तय नहीं है।']},
                         {'h': 'कैसे बनती है',
                          'paras': ['चारों स्रोत कहते हैं कि कांजीवरम में ज़री के साथ शुद्ध शहतूत (मलबरी) सिल्क इस्तेमाल होता है। ज़िले की वेबसाइट और फ़ीचर के अनुसार सिल्क कर्नाटक से और सोने की ज़री '
                                    'सूरत से आती है, कांचीपुरम में नहीं बनती। Wikipedia और ज़िले की वेबसाइट के अनुसार बुनाई में तीन शटल लगते हैं।',
                                    'बॉडी, बॉर्डर और पल्लू (जिसे मुंधी कहते हैं) अलग-अलग बुने जाते हैं और फिर जोड़े जाते हैं। स्रोत अलग शब्द इस्तेमाल करते हैं, कुछ इंटरलॉक्ड और कुछ सिला हुआ कहते हैं, पर '
                                    'सब मानते हैं कि जोड़ मज़बूत है: साड़ी फट भी जाए तो बॉर्डर अलग नहीं होता। बॉडी और मुंधी के जोड़ पर अक्सर एक ज़िगज़ैग रेखा दिखती है।']},
                         {'h': 'मंदिर वाले मोटिफ़ और डिज़ाइन',
                          'paras': ['Wikipedia के अनुसार मंदिर जैसे बॉर्डर, चेक, धारियाँ और बूटे पारंपरिक डिज़ाइन हैं, जो दक्षिण भारत के मंदिरों की आकृतियों और ग्रंथों, और पत्तों, पक्षियों व जानवरों से '
                                    'प्रेरित हैं। Vikaspedia और ज़िले की वेबसाइट रुद्राक्षम, गोपुरम (मंदिर का शिखर), मयिलकन (मोर की आँख) और कुयिलकन (कोयल की आँख) के नाम लेती हैं, और कहती हैं कि पुराने '
                                    'डिज़ाइन सादी सुनहरी रेखाओं या बिंदियों के थे।',
                                    'मुंधी पर बड़े चित्र भी हो सकते हैं। Wikipedia के अनुसार उस पर राजा रवि वर्मा की पेंटिंग या महाभारत और रामायण के दृश्य हो सकते हैं।']},
                         {'h': 'GI मान्यता और नक़ली माल',
                          'paras': ['तमिलनाडु सरकार ने 2005 में भौगोलिक संकेत (GI) के लिए आवेदन किया, और स्रोतों के अनुसार इसे 2005-06 से आधिकारिक मान्यता मिली हुई है। Vikaspedia कहता है कि कांचीपुरम के '
                                    'नाम से बिकने वाली साड़ी को वज़न और ज़री के तय मानकों पर खरा उतरना चाहिए और उसी इलाक़े में बनी होनी चाहिए। वो ये भी चेताता है कि बाज़ार में मशीन से बनी बहुत सी नक़लें '
                                    'छाई हैं।',
                                    'ज़िले की वेबसाइट उन तरीक़ों को गिनाती है जो नाम को नुक़सान पहुँचाते हैं, जैसे सिल्क-कॉटन की बॉडी, पॉलिएस्टर का बॉर्डर और ज़री में कम सोना-चाँदी। वो ये भी बताती है कि '
                                    'ज़री जाँचने की एक यूनिट बनाई गई। हमारे किसी स्रोत में घर पर करने लायक कोई संख्या वाली जाँच नहीं दी गई है।']},
                         {'h': 'खरीदते और पहनते समय इसका मतलब',
                          'bullets': ['डिटेल पूछें: असली कांजीवरम की लिस्टिंग में शुद्ध सिल्क, ज़री का प्रकार और कहाँ बुनी गई, ये लिखा होना चाहिए। अगर ये कुछ नहीं लिखा, तो उसे कांजीवरम-स्टाइल साड़ी '
                                      'मानें और उसी हिसाब से उम्मीद रखें।',
                                      'जोड़ देखें: हैंडलूम पीस में बॉडी और पल्लू का जोड़ मज़बूत होता है और ज़िगज़ैग रेखा के रूप में दिखता है। इसकी क्लोज़-अप फ़ोटो देखें।',
                                      'वज़न और एहसास: ये डिज़ाइन से ही भारी साड़ी है। पूरा दिन खड़े रहना हो तो प्लीट्स अच्छे से खोंसें और आरामदेह ब्लाउज़ लें। हमारी साड़ी कम्फ़र्ट गाइड काम आएगी।',
                                      'सादा स्टाइल करें: बॉर्डर और पल्लू खुद बोलते हैं, इसलिए गहनों में एक स्टेटमेंट पीस और सादा या मैचिंग ब्लाउज़ रखें। ब्लाउज़ मँगवाने से पहले हमारी ब्लाउज़ फ़िट गाइड '
                                      'देखें।',
                                      'सँभालकर रखें (आम सलाह, हमारे स्रोतों से नहीं): इसे प्लास्टिक में नहीं, मुलायम सूती कपड़े में लपेटकर रखें, और हर कुछ महीनों में अलग तहों पर दोबारा मोड़ें ताकि तह की '
                                      'जगह ज़री न टूटे। घर पर धोने की जगह ड्राई-क्लीन करवाएँ।']}],
            'faq': [('क्या कांजीवरम और कांचीपुरम सिल्क एक ही हैं?',
                     'हाँ। कांजीवरम, कांजीवरम और कांचीपुरम तीनों नाम तमिलनाडु के कांचीपुरम में बनी सिल्क साड़ी के लिए हैं। वर्तनी अलग हो सकती है, और कांजीवरम-स्टाइल कहकर बिकने वाला माल ज़रूरी नहीं कि '
                     'वहीं बना हो।'),
                    ('बॉर्डर बॉडी से अलग क्यों बुना जाता है?',
                     'हमारे स्रोत कहते हैं कि बॉर्डर और बॉडी अलग बुने जाकर जोड़े जाते हैं, और जोड़ इतना मज़बूत होता है कि साड़ी फटने पर भी बॉर्डर अलग नहीं होता। इसी से कॉन्ट्रास्ट बॉर्डर की साफ़ झलक '
                     'मिलती है।'),
                    ('कांजीवरम साड़ी की देखभाल कैसे करें?',
                     'ये आम सलाह है, हमारे स्रोतों से नहीं: इसे ड्राई-क्लीन करवाएँ, परफ़्यूम और सीधी धूप से दूर रखें, और सूती कपड़े में तह करके रखें। हर कुछ महीनों में नई तहों पर दोबारा मोड़ें।')]}},
    {'slug': 'wedding-week-outfit-checklist-saree-lehenga',
     'date': '2026-12-31',
     'cat': 'saree',
     'photo': 'u-cream-lehenga-black-blouse',
     'photo_note': 'illustrative',
     'links': [('Saree safety pins', 'साड़ी के सेफ़्टी पिन', 'saree safety pins pack'),
               ('Double sided fashion tape', 'डबल साइडेड फ़ैशन टेप', 'double sided fashion tape for clothes'),
               ('Saree shapewear and petticoats', 'साड़ी शेपवियर और पेटीकोट', 'saree shapewear petticoat for women')],
     'related': ['warm-saree-winter-wedding', 'saree-comfort-all-day-wedding', 'wedding-guest-lehenga-saree-anarkali', 'pack-outfits-wedding-trip-winter'],
     'en': {'title': 'Wedding week outfit checklist: saree or lehenga ready in 7 days',
            'label': 'Style notes',
            'desc': 'A checklist for the week before a wedding: fitting, blouse and hem checks, steaming, a dress rehearsal and a small emergency kit for your saree or lehenga.',
            'card': 'Fitting, steaming, a trial run and an emergency kit: the last 7 days before a wedding.',
            'intro': ['Winter is a busy wedding season for many families, and outfit problems usually show up on the morning of the function: a blouse that pinches, a hem that drags, a pleat that will '
                      'not stay. Most of it can be caught a week earlier.',
                      'This is a practical checklist, not a rule book. Skip what does not apply to your outfit and adjust the days to your own schedule.'],
            'sections': [{'h': 'Seven to five days before: fit and fix',
                          'bullets': ['Try everything on together: Wear the saree or lehenga with the exact blouse, petticoat or underskirt, shoes and jewellery you plan to use. Looking at them '
                                      'separately hides problems.',
                                      'Blouse check: Raise both arms, sit down and hug someone. If it cuts in or rides up, give it to the tailor now. Our blouse fit guide lists what to ask for.',
                                      'Hem check: Stand in the shoes you will wear. A lehenga or saree should clear the floor so you do not step on it. Get the hem altered with those shoes, not flats.',
                                      'Hooks, zips and drawstrings: Check that each one closes and opens easily, and sew on any loose hook before the day.']},
                         {'h': 'Four to two days before: press and rehearse',
                          'paras': ['Press or steam the outfit according to its label. Silk, zari, sequins and velvet can be damaged by a hot iron, so use low heat with a thin cloth in between, or take '
                                    'it to a professional presser. If you are unsure, do not guess.',
                                    'Do a full dress rehearsal for fifteen minutes. Walk up a few stairs, sit on a chair, and dance one song if there is a sangeet. Note anything that slips, itches or '
                                    'feels tight and fix it with a pin, tape or a tailor.']},
                         {'h': 'The emergency kit',
                          'bullets': ['Safety pins: Carry a few small and a few larger ones for the pleats and the pallu.',
                                      'Double-sided fashion tape: Useful for a slipping neckline or a gaping blouse edge. Test on a hidden spot first.',
                                      'Needle and thread: In your outfit colour and in black, plus a hook-and-eye set.',
                                      'Small extras: A lint roller, tissues, a few hair pins and a spare dupatta pin are easy to fit in a potli. Our wedding bag guide shows what fits.']},
                         {'h': 'Winter-specific checks',
                          'paras': ['Plan the warm layer before the day, not on it. A thin thermal under a saree blouse, a shawl that matches the outfit and closed shoes or socks with a jutti keep you '
                                    'comfortable at an evening function. Our guides on thermals under saree and warm sarees cover this.',
                                    'Hang the outfit in a room away from damp walls, and keep the dupatta and shawl folded separately so they do not crush the embroidery.']}],
            'faq': [('How early should I do the final fitting?',
                     'Aim for about a week before, so there is time for the tailor to fix things. A second quick check two or three days before catches small issues.'),
                    ('Can I iron a silk or embellished saree at home?',
                     'Check the care label first. If you do, use low heat with a thin cotton cloth between the iron and the fabric and never press directly on zari, sequins or beads. When unsure, ask a '
                     'professional.'),
                    ('What is the one thing people forget?', 'Trying the full outfit with the actual shoes. Hem length and balance change a lot with heel height.')]},
     'hi': {'title': 'शादी से एक हफ़्ता पहले आउटफ़िट चेकलिस्ट: साड़ी या लहंगा 7 दिन में तैयार',
            'label': 'स्टाइल नोट्स',
            'desc': 'शादी से पहले के हफ़्ते की दिन-दर-दिन चेकलिस्ट: फ़िटिंग, ब्लाउज़ और हेम की जाँच, स्टीमिंग, ड्रेस रिहर्सल और छोटी इमरजेंसी किट, ताकि साड़ी या लहंगा आरामदेह रहे।',
            'card': 'फ़िटिंग, प्रेसिंग, ट्रायल और इमरजेंसी किट: शादी से पहले के आख़िरी 7 दिन।',
            'intro': ['सर्दियों में कई परिवारों में शादियों का सीज़न चलता है, और आउटफ़िट की दिक़्क़तें अक्सर फ़ंक्शन की सुबह सामने आती हैं: ब्लाउज़ कसता है, हेम घिसटता है, प्लीट्स टिकते नहीं। ज़्यादातर '
                      'चीज़ें एक हफ़्ता पहले पकड़ी जा सकती हैं।',
                      'ये एक व्यावहारिक चेकलिस्ट है, कोई सख़्त नियम नहीं। जो आपके आउटफ़िट पर लागू न हो उसे छोड़ दें और दिन अपने शेड्यूल के हिसाब से बदल लें।'],
            'sections': [{'h': 'सात से पाँच दिन पहले: फ़िटिंग और सुधार',
                          'bullets': ['सब कुछ साथ पहनकर देखें: साड़ी या लहंगा उसी ब्लाउज़, पेटीकोट या अंडरस्कर्ट, जूते-चप्पल और गहनों के साथ पहनें जो आप असल में पहनने वाले हैं। अलग-अलग देखने से '
                                      'दिक़्क़तें छिप जाती हैं।',
                                      'ब्लाउज़ जाँचें: दोनों हाथ ऊपर उठाएँ, बैठें और किसी को गले लगाएँ। अगर कहीं चुभता है या ऊपर चढ़ता है, तो अभी दर्ज़ी को दें। दर्ज़ी से क्या कहना है, ये हमारी ब्लाउज़ '
                                      'फ़िट गाइड में है।',
                                      'हेम जाँचें: जो जूते पहनेंगे उन्हीं में खड़े होकर देखें। लहंगा या साड़ी फ़र्श से ऊपर रहनी चाहिए ताकि पैर में न फँसे। हेम उन्हीं जूतों के साथ ठीक करवाएँ, फ़्लैट्स के '
                                      'साथ नहीं।',
                                      'हुक, ज़िप और नाड़े: हर एक आसानी से बंद और खुलना चाहिए। कोई हुक ढीला हो तो दिन से पहले सिल लें।']},
                         {'h': 'चार से दो दिन पहले: प्रेस और रिहर्सल',
                          'paras': ['आउटफ़िट को उसके लेबल के हिसाब से प्रेस या स्टीम करें। सिल्क, ज़री, सीक्वेन और वेलवेट गरम प्रेस से ख़राब हो सकते हैं, इसलिए कम आँच पर बीच में पतला कपड़ा रखकर प्रेस '
                                    'करें, या किसी पेशेवर से करवाएँ। पक्का न हो तो अंदाज़ा न लगाएँ।',
                                    'पंद्रह मिनट का पूरा ड्रेस रिहर्सल करें। कुछ सीढ़ियाँ चढ़ें, कुर्सी पर बैठें, और संगीत हो तो एक गाने पर नाचकर देखें। जो फिसले, चुभे या कसे, उसे पिन, टेप या दर्ज़ी से '
                                    'ठीक करें।']},
                         {'h': 'इमरजेंसी किट',
                          'bullets': ['सेफ़्टी पिन: प्लीट्स और पल्लू के लिए कुछ छोटे और कुछ बड़े पिन साथ रखें।',
                                      'डबल साइडेड फ़ैशन टेप: खिसकती नेकलाइन या खुलते ब्लाउज़ के किनारे के लिए काम का है। पहले किसी छिपी जगह पर आज़माएँ।',
                                      'सुई-धागा: आउटफ़िट के रंग का और काला, साथ में हुक-एंड-आई सेट।',
                                      'छोटी चीज़ें: लिंट रोलर, टिश्यू, कुछ हेयर पिन और एक अतिरिक्त दुपट्टा पिन पोटली में आसानी से आ जाते हैं। क्या-क्या आता है, ये हमारी वेडिंग बैग गाइड में देखें।']},
                         {'h': 'सर्दी के हिसाब से जाँच',
                          'paras': ['गर्म परत की योजना दिन से पहले बनाएँ, उसी दिन नहीं। साड़ी के ब्लाउज़ के नीचे पतला थर्मल, आउटफ़िट से मेल खाता शॉल, और जूती के साथ बंद जूते या मोज़े शाम के फ़ंक्शन में '
                                    'आराम देते हैं। इसके लिए हमारी साड़ी के नीचे थर्मल और गर्म साड़ी वाली गाइड देखें।',
                                    'आउटफ़िट को सीलन वाली दीवार से दूर किसी कमरे में टाँगें, और दुपट्टा-शॉल को अलग तह करके रखें ताकि कढ़ाई दबे नहीं।']}],
            'faq': [('फ़ाइनल फ़िटिंग कितने दिन पहले करें?', 'लगभग एक हफ़्ता पहले, ताकि दर्ज़ी के पास सुधार का समय रहे। दो-तीन दिन पहले एक और छोटी जाँच से छोटी गड़बड़ियाँ पकड़ में आ जाती हैं।'),
                    ('क्या सिल्क या कढ़ाई वाली साड़ी घर पर प्रेस कर सकते हैं?',
                     'पहले केयर लेबल देखें। करना हो तो कम आँच पर प्रेस और कपड़े के बीच पतला सूती कपड़ा रखें, और ज़री, सीक्वेन या मोतियों पर सीधे प्रेस न करें। पक्का न हो तो किसी पेशेवर से पूछें।'),
                    ('लोग सबसे ज़्यादा क्या भूल जाते हैं?', 'असली जूतों के साथ पूरा आउटफ़िट पहनकर देखना। हील की ऊँचाई से हेम की लंबाई और संतुलन काफ़ी बदल जाता है।')]}},
    {'slug': 'chikankari-history-ancient-to-modern',
     'date': '2027-01-01',
     'cat': 'kurti',
     'photo': 'u-navy-floral-kurta',
     'photo_note': 'illustrative',
     'links': [('Chikankari kurtis', 'चिकनकारी कुर्ती', 'chikankari kurti for women'),
               ('Chikankari kurta sets', 'चिकनकारी कुर्ता सेट', 'chikankari kurta set for women'),
               ('Chikankari dupattas', 'चिकनकारी दुपट्टे', 'chikankari dupatta')],
     'related': ['kurta-kurti-history-ancient-to-modern', 'dupatta-history-ancient-to-modern', 'holi-white-outfit-guide', 'fabric-guide-cotton-rayon-georgette'],
     'en': {
         'title': 'Chikankari history: from white-on-white Lucknow muslin to today\'s kurtas',
         'label': 'Fashion history',
         'desc': 'How chikankari embroidery travelled from royal courts to everyday kurtas, what its main stitches are, and how to buy and care for it today.',
         'card': 'Where chikankari comes from, what the stitches mean, and how to buy it well.',
         'intro': ['Chikankari is one of the most loved kinds of Indian embroidery, and one of the most copied. Knowing where it comes from and how it is made makes it much easier to tell careful work from a rushed print.',
                   'Its exact beginnings are not settled. Here is what the sources we read agree on, and where they say historians differ.'],
         'sections': [
             {'h': 'Where it began: a story with several versions', 'paras': [
                 'The government handicrafts portal says chikankari\'s origins are unclear. Accounts mentioned include very early dates, Persian influence, and a legend of a traveller teaching a peasant near Lucknow. Google Arts and Culture says plainly that there is no single agreed origin, and that one theory places it in Bengal as a faster way of imitating jamdani weave, before it travelled west to Lucknow.',
                 'A popular account credits the Mughal empress Nur Jahan in Jahangir\'s time. Some writers present it as history and others as a tale, so it is safest to read it as one possible story and not a proven fact. We are leaving out early dates because the sources themselves disagree.']},
             {'h': 'Lucknow and the Nawabs of Awadh', 'paras': [
                 'What the sources do agree on is that chikankari found strong patronage at the court of the Nawabs of Awadh, and that Lucknow became its best known centre. Google Arts and Culture notes that the fish motif echoes the royal emblem of the Nawabs, a pair of fish.',
                 'Classic chikankari is white thread on fine, sheer white cotton or muslin. Today the same work is also done on other fabrics, including chiffon, georgette, organza and silk, and in many colours.']},
             {'h': 'How it is made and the stitches to know', 'bullets': [
                 'Process: the design is block printed on the cloth, then embroidered by hand, then washed to remove the printed guide lines. Women traditionally do most of the embroidery.',
                 'Bakhiya (shadow work): worked from the back of the cloth, so the design shows as a soft shadow through sheer fabric.',
                 'Tepchi: a simple running stitch, originally used to imitate jamdani weave.',
                 'Murri and phanda: tiny grain-like and pearl-like knots, often used for flower centres.',
                 'Jali: a delicate open mesh made by pulling threads apart. It is a Lucknow speciality.',
                 'The sources count the stitches differently, from about 32 to 40, so treat any single number with care.']},
             {'h': 'What this means when you buy and style it', 'bullets': [
                 'Check the back: in hand work the reverse looks tidy, with short neat threads. Loose long threads and thick glued patches suggest rushed or machine work.',
                 'Sheer fabric shows everything: wear a matching slip or inner under a white or pastel chikankari kurta.',
                 'Care: hand wash gently in cool water with mild soap, do not wring, dry in shade and press on low heat from the back.',
                 'Style: plain chikankari looks best with simple bottoms and light jewellery. Pair a white kurta with a bright dupatta, or a pastel kurta with silver jhumkas.',
                 'Remember that fabric and finish vary a lot, so read the product description and size chart for each listing.']},
         ],
         'faq': [('Is chikankari from Lucknow only?', 'Lucknow is its best known centre, and the craft is closely linked with it. You will also see chikan-style work made elsewhere, so check how the seller describes the work.'),
                 ('Can I wear chikankari in winter?', 'Yes. Choose a full sleeve kurta in a thicker cotton or silk blend and layer with a jacket or shawl. Very sheer fabrics need an inner.'),
                 ('How do I wash a chikankari kurta?', 'Hand wash in cool water with a mild detergent, avoid wringing or soaking for long, dry in shade, and press from the reverse side. Always follow the care label on your garment.')]},
     'hi': {
         'title': 'चिकनकारी का इतिहास: लखनऊ की सफ़ेद कढ़ाई से आज के कुर्तों तक',
         'label': 'फ़ैशन इतिहास',
         'desc': 'चिकनकारी कढ़ाई शाही दरबारों से रोज़ के कुर्तों तक कैसे पहुँची, इसके मुख्य टाँके कौन से हैं, और आज इसे कैसे ख़रीदें और सँभालें।',
         'card': 'चिकनकारी कहाँ से आई, टाँकों का मतलब और अच्छी चिकनकारी कैसे चुनें।',
         'intro': ['चिकनकारी भारत की सबसे पसंद की जाने वाली कढ़ाइयों में से एक है, और सबसे ज़्यादा नक़ल की जाने वाली भी। इसका इतिहास और बनाने का तरीक़ा जान लें तो असली मेहनत वाला काम और जल्दबाज़ी का प्रिंट पहचानना आसान हो जाता है।',
                   'इसकी शुरुआत को लेकर राय एक नहीं है। जो स्रोत हमने पढ़े, उनमें जिन बातों पर सहमति है वो यहाँ हैं, और जहाँ इतिहासकार अलग राय रखते हैं वो भी बताया है।'],
         'sections': [
             {'h': 'शुरुआत: कई कहानियाँ, एक राय नहीं', 'paras': [
                 'सरकारी हैंडीक्राफ़्ट्स पोर्टल कहता है कि चिकनकारी की उत्पत्ति साफ़ नहीं है। फ़ारसी असर, बहुत पुराने समय की बातें और एक राहगीर के लखनऊ के पास एक किसान को सिखाने की लोककथा का ज़िक्र मिलता है। गूगल आर्ट्स एंड कल्चर साफ़ लिखता है कि इसकी उत्पत्ति पर एक सहमति नहीं है, और एक मत के अनुसार यह बंगाल में जामदानी बुनाई की तेज़ और आसान नक़ल के रूप में शुरू हुई, फिर पश्चिम में लखनऊ पहुँची।',
                 'एक प्रचलित कहानी जहाँगीर के समय की मुग़ल बेगम नूरजहाँ को श्रेय देती है। कुछ लेखक इसे इतिहास की तरह लिखते हैं और कुछ किंवदंती की तरह, इसलिए इसे एक संभावित कहानी समझना ठीक है, पक्का तथ्य नहीं। शुरुआती तारीख़ें हमने इसीलिए नहीं लिखीं क्योंकि स्रोत आपस में अलग हैं।']},
             {'h': 'लखनऊ और अवध के नवाब', 'paras': [
                 'जिस बात पर स्रोत सहमत हैं, वो ये कि चिकनकारी को अवध के नवाबों के दरबार में अच्छा संरक्षण मिला और लखनऊ इसका सबसे जाना-माना केंद्र बना। गूगल आर्ट्स एंड कल्चर के अनुसार मछली का डिज़ाइन नवाबों के शाही निशान, मछलियों की जोड़ी, की याद दिलाता है।',
                 'पारंपरिक चिकनकारी बारीक, झीने सफ़ेद सूती कपड़े या मलमल पर सफ़ेद धागे से होती थी। आज यही काम शिफ़ॉन, जॉर्जेट, ऑर्गेंज़ा और सिल्क जैसे दूसरे कपड़ों और कई रंगों में भी मिलता है।']},
             {'h': 'कैसे बनती है और कौन से टाँके जानें', 'bullets': [
                 'प्रक्रिया: पहले कपड़े पर ब्लॉक से डिज़ाइन छापा जाता है, फिर हाथ से कढ़ाई होती है, फिर धोकर छपाई की लाइनें निकाली जाती हैं। कढ़ाई ज़्यादातर महिलाएँ करती हैं।',
                 'बखिया (शैडो वर्क): कपड़े के पीछे की तरफ़ से की जाती है, इसलिए झीने कपड़े में डिज़ाइन हल्की परछाईं जैसा दिखता है।',
                 'टेपची: साधारण रनिंग टाँका, जो शुरू में जामदानी की नक़ल के लिए इस्तेमाल होता था।',
                 'मुर्री और फंदा: चावल के दाने और छोटे मोती जैसी गाँठें, अक्सर फूलों के बीच में।',
                 'जाली: धागे खींचकर बनाई गई बारीक जालीदार बनावट, जो लखनऊ की ख़ासियत है।',
                 'स्रोत टाँकों की गिनती अलग-अलग बताते हैं, लगभग 32 से 40, इसलिए किसी एक संख्या पर भरोसा न करें।']},
             {'h': 'ख़रीदते और पहनते समय इसका क्या मतलब है', 'bullets': [
                 'पीछे की तरफ़ देखें: हाथ के काम में उल्टी तरफ़ भी सफ़ाई रहती है और धागे छोटे और साफ़ होते हैं। लंबे ढीले धागे और मोटे चिपके हुए पैच जल्दबाज़ी या मशीन के काम का इशारा हो सकते हैं।',
                 'झीना कपड़ा सब दिखाता है: सफ़ेद या पेस्टल चिकनकारी कुर्ते के नीचे मैचिंग स्लिप या इनर पहनें।',
                 'देखभाल: ठंडे पानी में हल्के साबुन से हाथ से धोएँ, निचोड़ें नहीं, छाँव में सुखाएँ और उल्टी तरफ़ से कम आँच पर प्रेस करें।',
                 'स्टाइल: सादी चिकनकारी साधारण बॉटम और हल्के गहनों के साथ सबसे अच्छी लगती है। सफ़ेद कुर्ते के साथ चटक दुपट्टा, या पेस्टल कुर्ते के साथ चाँदी जैसे झुमके आज़माएँ।',
                 'कपड़ा और फ़िनिश काफ़ी अलग होते हैं, इसलिए हर लिस्टिंग का विवरण और साइज़ चार्ट पढ़ें।']},
         ],
         'faq': [('क्या चिकनकारी सिर्फ़ लखनऊ की होती है?', 'लखनऊ इसका सबसे जाना-माना केंद्र है और यह कला उसी से जुड़ी मानी जाती है। दूसरी जगहों पर चिकन जैसी कढ़ाई भी मिलती है, इसलिए विक्रेता काम का विवरण कैसे देता है, ये देखें।'),
                 ('क्या चिकनकारी सर्दियों में पहन सकते हैं?', 'हाँ। फ़ुल स्लीव कुर्ता, मोटे सूती या सिल्क मिक्स कपड़े में चुनें और ऊपर जैकेट या शॉल लें। बहुत झीने कपड़े के नीचे इनर पहनें।'),
                 ('चिकनकारी कुर्ता कैसे धोएँ?', 'ठंडे पानी और हल्के डिटर्जेंट से हाथ से धोएँ, देर तक भिगोएँ या निचोड़ें नहीं, छाँव में सुखाएँ और उल्टी तरफ़ से प्रेस करें। अपने कपड़े का केयर लेबल ज़रूर देखें।')]}},
    {'slug': 'palazzo-pants-sharara-with-kurti-which-bottom',
     'date': '2027-01-01',
     'cat': 'kurti',
     'photo': 'u-black-pant-suit',
     'photo_note': 'illustrative',
     'links': [('Palazzo pants for women', 'महिलाओं के पलाज़ो', 'palazzo pants for women'),
               ('Straight fit pants for kurti', 'कुर्ती के लिए स्ट्रेट पैंट', 'straight pants for kurti women'),
               ('Sharara pants for women', 'महिलाओं के शरारा', 'sharara pants for women')],
     'related': ['plain-kurta-set-four-ways', 'kurti-neckline-sleeve-guide', 'winter-office-outfit-layering-women', 'winter-footwear-with-ethnic-wear'],
     'en': {
         'title': 'Palazzo, straight pants, churidar or sharara: which bottom suits your kurti?',
         'label': 'Style notes',
         'desc': 'How to match palazzo, straight pants, churidar, sharara and skirts with kurtis of different lengths, plus winter tips and buying checks.',
         'card': 'Match palazzo, pants, churidar or sharara to your kurti length and the occasion.',
         'intro': ['A good kurti can look ordinary with the wrong bottom, and a simple one can look sharp with the right one. The match depends mostly on kurti length, flare and the occasion, not on one bottom being better.',
                   'This is a quick guide you can use before you buy, or when you open your wardrobe on a busy morning.'],
         'sections': [
             {'h': 'Start with the kurti, not the bottom', 'bullets': [
                 'Short kurti (above the knee): Works with straight pants, jeans-style pants or a flared palazzo. Avoid very wide bottoms if you want to keep your shape visible.',
                 'Knee or mid-thigh length: The most flexible. Palazzo, cigarette pants and churidar all work.',
                 'Long kurti (below the knee) or a flared kurta: Choose slimmer bottoms such as churidar, leggings or straight pants, so the outfit does not look bulky.',
                 'Heavily embroidered kurta: Keep the bottom plain and in a matching or contrast solid colour.']},
             {'h': 'What each bottom does', 'bullets': [
                 'Palazzo: Loose and comfortable, good for long days and warm weather. It pairs best with a fitted or straight kurti.',
                 'Straight or cigarette pants: A clean, office friendly line. Choose a length that just touches the ankle or shoe.',
                 'Churidar: Traditional and slim. Needs a longer kurta and is comfortable only if the fit at the calf is right.',
                 'Sharara: Festive and flared, good for weddings and festivals. Balance it with a short or fitted kurti.',
                 'Skirt or flared bottom: Good for anarkali-style looks and for dancing. Check that it is not too heavy.']},
             {'h': 'Winter notes', 'paras': [
                 'In cold weather, thermals or fleece leggings can go under straight pants and churidar. Very wide palazzos can let cold air in, so a lined or thicker fabric is more comfortable. Our winter layering guide has more on layering without looking bulky.']},
             {'h': 'Before you buy: checks that save returns', 'bullets': [
                 'Read the waist and hip measurements in the size chart, not just the size letter.',
                 'Check the fabric: cotton and rayon breathe, polyester can feel warm.',
                 'Look at the length and the ankle opening, and remember you can get it altered.',
                 'Buy in solid colours first. They match more kurtis and dupattas.']},
         ],
         'faq': [('Which bottom goes with almost every kurti?', 'A plain, well fitting straight pant in a neutral colour such as black, beige or navy goes with most kurtis.'),
                 ('Can short women wear palazzo?', 'Yes. Choose a high waist, a length that reaches the shoe, and a shorter or fitted kurti so the outfit does not look heavy.'),
                 ('Can I wear sharara every day?', 'It is mainly festive wear, but a light cotton sharara with a simple kurti can work for a casual day out.')]},
     'hi': {
         'title': 'पलाज़ो, स्ट्रेट पैंट, चूड़ीदार या शरारा: आपकी कुर्ती के साथ कौन सा बॉटम जँचेगा?',
         'label': 'स्टाइल नोट्स',
         'desc': 'अलग लंबाई की कुर्तियों के साथ पलाज़ो, स्ट्रेट पैंट, चूड़ीदार, शरारा और स्कर्ट कैसे मिलाएँ, साथ में सर्दी के टिप्स और ख़रीदने से पहले की जाँच।',
         'card': 'कुर्ती की लंबाई और मौक़े के हिसाब से सही बॉटम चुनें।',
         'intro': ['गलत बॉटम के साथ अच्छी कुर्ती भी साधारण लगती है, और सही बॉटम के साथ साधारण कुर्ती भी निखर जाती है। चुनाव ज़्यादातर कुर्ती की लंबाई, घेरे और मौक़े पर टिका है, कोई एक बॉटम हमेशा बेहतर नहीं होता।',
                   'ये छोटी गाइड ख़रीदने से पहले या किसी जल्दी वाली सुबह अलमारी खोलते समय काम आएगी।'],
         'sections': [
             {'h': 'पहले कुर्ती देखें, बॉटम बाद में', 'bullets': [
                 'छोटी कुर्ती (घुटने से ऊपर): स्ट्रेट पैंट, जींस जैसी पैंट या घेरदार पलाज़ो के साथ ठीक रहती है। अगर फ़िगर दिखाना हो तो बहुत चौड़े बॉटम से बचें।',
                 'घुटने या जाँघ के बीच तक: सबसे ज़्यादा विकल्प। पलाज़ो, सिगरेट पैंट और चूड़ीदार सब चलते हैं।',
                 'लंबी कुर्ती (घुटने से नीचे) या घेरदार कुर्ता: चूड़ीदार, लेगिंग या स्ट्रेट पैंट जैसे पतले बॉटम चुनें, ताकि आउटफ़िट भारी न लगे।',
                 'भारी कढ़ाई वाला कुर्ता: बॉटम सादा रखें, मैचिंग या कंट्रास्ट एक रंग का।']},
             {'h': 'हर बॉटम क्या करता है', 'bullets': [
                 'पलाज़ो: ढीला और आरामदेह, लंबे दिन और गरम मौसम के लिए अच्छा। फ़िटेड या स्ट्रेट कुर्ती के साथ सबसे अच्छा लगता है।',
                 'स्ट्रेट या सिगरेट पैंट: साफ़ और ऑफ़िस के लिए सही लुक। लंबाई टखने या जूते को हल्के से छूती हो तो अच्छा।',
                 'चूड़ीदार: पारंपरिक और पतला। लंबी कुर्ती चाहिए और पिंडली पर फ़िट सही हो तभी आरामदेह है।',
                 'शरारा: त्योहार और शादी के लिए घेरदार लुक। छोटी या फ़िटेड कुर्ती से संतुलन बनाएँ।',
                 'स्कर्ट या घेरदार बॉटम: अनारकली जैसे लुक और डांस के लिए अच्छा। देख लें कि बहुत भारी न हो।']},
             {'h': 'सर्दी के लिए', 'paras': [
                 'ठंड में स्ट्रेट पैंट और चूड़ीदार के नीचे थर्मल या फ़्लीस लेगिंग पहन सकते हैं। बहुत चौड़े पलाज़ो में ठंडी हवा घुस सकती है, इसलिए अस्तर वाला या मोटे कपड़े का लें। बिना भारी दिखे परतें पहनने के लिए हमारी विंटर लेयरिंग गाइड देखें।']},
             {'h': 'ख़रीदने से पहले की जाँच', 'bullets': [
                 'सिर्फ़ साइज़ का अक्षर नहीं, साइज़ चार्ट में कमर और हिप की माप पढ़ें।',
                 'कपड़ा देखें: सूती और रेयॉन हवादार होते हैं, पॉलिएस्टर गरम लग सकता है।',
                 'लंबाई और पायचे की चौड़ाई देखें, और याद रखें कि दर्ज़ी से ठीक करवा सकते हैं।',
                 'पहले सादे रंग लें। वो ज़्यादा कुर्तियों और दुपट्टों के साथ मैच हो जाते हैं।']},
         ],
         'faq': [('कौन सा बॉटम लगभग हर कुर्ती के साथ चलता है?', 'काले, बेज या नेवी जैसे न्यूट्रल रंग की सादी, सही फ़िट वाली स्ट्रेट पैंट ज़्यादातर कुर्तियों के साथ चल जाती है।'),
                 ('क्या कम हाइट वाली महिलाएँ पलाज़ो पहन सकती हैं?', 'हाँ। हाई वेस्ट, जूते तक पहुँचने वाली लंबाई और छोटी या फ़िटेड कुर्ती चुनें ताकि आउटफ़िट भारी न लगे।'),
                 ('क्या शरारा रोज़ पहन सकते हैं?', 'ये मुख्य रूप से त्योहार का पहनावा है, पर हल्का सूती शरारा सादी कुर्ती के साथ आरामदेह आउटिंग के लिए चल सकता है।')]}},
    {
        "slug": "paithani-saree-history-ancient-to-modern",
        "date": "2027-01-02", "cat": "saree", "photo": "u-paithani-saree",
        "photo_note": "illustrative",
        "links": [("Paithani sarees", "पैठणी साड़ी", "paithani saree for women"),
                  ("Silk sarees for weddings", "शादी के लिए सिल्क साड़ी", "silk saree for wedding"),
                  ("Jhumkas to wear with a saree", "साड़ी के साथ झुमके", "jhumka for saree")],
        "related": ["saree-history-ancient-to-modern", "kanjivaram-silk-saree-history-ancient-to-modern", "banarasi-brocade-history-ancient-to-modern", "saree-blouse-choli-history"],
        "en": {
            "title": "Paithani saree history: from Paithan looms to today's weddings",
            "label": "Fashion history",
            "desc": "How the Paithani saree grew out of the town of Paithan in Maharashtra: peacock and lotus motifs, Peshwa patronage, Yeola, and what to check when you buy one.",
            "card": "Peacocks, lotuses and silk with zari: the story of Maharashtra's Paithani.",
            "intro": [
                "The Paithani is the saree many Maharashtrian families keep for weddings and festivals. It is named after Paithan, a town in Maharashtra, and it is woven in silk with zari (metallic thread).",
                "This is a short, plain history based on what Sahapedia, the Deccan Herald and Wikipedia agree on. Where they differ, especially on dates, we say so instead of picking one.",
            ],
            "sections": [
                {"h": "Where it began", "paras": [
                    "All the sources we read place the origin at Paithan, an old trading town in present-day Maharashtra. They link it to the Satavahana period and to trade with the Greek and Roman world, and Sahapedia cites trade records of Paithan's silk and cotton from around the 2nd century BCE. Sources differ on how exact the early dates are, so treat the very early dates as historians' estimates, not settled facts.",
                    "Wikipedia and Sahapedia also mention how closely the motifs are tied to the art of the region, with Wikipedia pointing to the nearby Ajanta caves.",
                ]},
                {"h": "Kings, Peshwas and Yeola", "paras": [
                    "The Peshwas are named as patrons of Paithani in every source we read, and Sahapedia adds that the craft also received patronage under earlier rulers. Paithani weaving today is strongly linked with Yeola in Maharashtra, although the sources tell the story of how weavers settled there differently. Sahapedia describes an older move in the 12th century, while Wikipedia describes weavers being shifted to Yeola in the 17th century under the Peshwas.",
                    "The sources agree that the craft declined at one time and was revived in later years. Paithani received a Geographical Indication (GI) tag, which Wikipedia and the Deccan Herald date to 2010.",
                ]},
                {"h": "What a Paithani looks like", "bullets": [
                    "Silk and zari: The body is silk, and the border and pallu carry zari work.",
                    "Peacock (mor): The best-known motif, often on the pallu.",
                    "Lotus (kamal), parrot (popat or maina), asavali and narali: Other classic motifs named in the sources; the parrot is usually green.",
                    "Rich colours: Deep jewel shades are common, with a contrast border.",
                    "Slow weaving: Sources say a handwoven piece can take from a few months to a year or more, depending on the design. They give different figures, so ask the seller what the time was for the piece you are looking at.",
                ]},
                {"h": "What this means when you buy or style one", "bullets": [
                    "Look at the pallu and border first. A genuine woven design looks the same, with clean edges, on both the front and the back of the motifs.",
                    "Ask whether it is handloom or powerloom, and what the GI or authenticity details are. Many sarees sold as Paithani are machine-made or Paithani-style prints, which are fine if you know what you are buying.",
                    "Keep the styling simple: a plain or contrast blouse, one pair of good jhumkas and a small bindi let the pallu do the work.",
                    "Store it folded in soft cotton or muslin, and refold it along different lines now and then so the zari does not crack along one crease.",
                    "If you want the look without the weight, a Paithani-style saree or dupatta in a lighter fabric is an easy way to try the motifs.",
                ]},
            ],
            "faq": [
                ("How old is the Paithani saree?", "Sources link it to Paithan's ancient textile trade and the Satavahana period, with some citing references from around the 2nd century BCE. The exact dates are not settled, so it is safest to say it is a very old craft."),
                ("How can I tell a handwoven Paithani from a print?", "Look at the back of the pallu and border. In a woven design the motif appears on both sides with neat thread work, while in a print the back is plain or faded. Ask the seller for handloom details."),
                ("How do I care for a Paithani?", "Dry clean it, keep it away from perfume and damp, and store it folded in soft cotton. Change the folds now and then so the zari does not break along one line."),
            ],
        },
        "hi": {
            "title": "पैठणी साड़ी का इतिहास: पैठण के करघों से आज की शादियों तक",
            "label": "फ़ैशन इतिहास",
            "desc": "महाराष्ट्र के पैठण शहर से निकली पैठणी साड़ी की कहानी: मोर और कमल के बूटे, पेशवाओं का संरक्षण, येवला, और ख़रीदते समय क्या देखें।",
            "card": "मोर, कमल और ज़री वाला रेशम: महाराष्ट्र की पैठणी की कहानी।",
            "intro": [
                "पैठणी वो साड़ी है जिसे कई मराठी परिवार शादी और त्योहार के लिए सँभालकर रखते हैं। इसका नाम महाराष्ट्र के शहर पैठण पर पड़ा है, और ये रेशम में ज़री (धातु के धागे) के साथ बुनी जाती है।",
                "ये छोटा और सीधा इतिहास उन बातों पर टिका है जिन पर सहापीडिया, डेक्कन हेराल्ड और विकिपीडिया एकमत हैं। जहाँ वे अलग कहते हैं, ख़ासकर तारीख़ों पर, वहाँ हमने साफ़ लिख दिया है।",
            ],
            "sections": [
                {"h": "शुरुआत कहाँ से हुई", "paras": [
                    "हमारे पढ़े सभी स्रोत इसकी शुरुआत पैठण में मानते हैं, जो आज के महाराष्ट्र का पुराना व्यापारिक शहर है। वे इसे सातवाहन काल और यूनानी-रोमन दुनिया के व्यापार से जोड़ते हैं, और सहापीडिया पैठण के रेशम और सूती कपड़े के व्यापार के रिकॉर्ड ईसा पूर्व दूसरी सदी के आसपास से बताता है। शुरुआती तारीख़ों पर स्रोत एकमत नहीं हैं, इसलिए बहुत पुरानी तारीख़ों को इतिहासकारों का अनुमान मानें, पक्की बात नहीं।",
                    "विकिपीडिया और सहापीडिया बूटों के क्षेत्र की कला से जुड़ाव की बात भी करते हैं, और विकिपीडिया पास की अजंता गुफाओं का ज़िक्र करता है।",
                ]},
                {"h": "राजा, पेशवा और येवला", "paras": [
                    "हमारे पढ़े हर स्रोत में पेशवाओं को पैठणी का संरक्षक बताया गया है, और सहापीडिया के अनुसार इससे पहले के शासकों से भी इस कला को संरक्षण मिला। आज पैठणी की बुनाई का गहरा रिश्ता महाराष्ट्र के येवला से है, हालाँकि बुनकर वहाँ कैसे बसे, इस पर स्रोत अलग-अलग कहानी बताते हैं। सहापीडिया 12वीं सदी की एक पुरानी बात बताता है, जबकि विकिपीडिया के अनुसार 17वीं सदी में पेशवाओं के समय कुछ बुनकर येवला भेजे गए।",
                    "स्रोत इस पर सहमत हैं कि एक दौर में ये कला कमज़ोर पड़ी और बाद के सालों में इसे फिर जगाया गया। पैठणी को भौगोलिक संकेतक (GI) का दर्जा भी मिला, जिसे विकिपीडिया और डेक्कन हेराल्ड 2010 का बताते हैं।",
                ]},
                {"h": "पैठणी कैसी दिखती है", "bullets": [
                    "रेशम और ज़री: साड़ी का बदन रेशम का होता है, और बॉर्डर व पल्लू में ज़री का काम रहता है।",
                    "मोर: सबसे मशहूर बूटा, जो अक्सर पल्लू पर दिखता है।",
                    "कमल, तोता या पोपट-मैना, असावली और नारली: स्रोतों में बताए गए दूसरे पारंपरिक बूटे; तोता आमतौर पर हरे रंग का होता है।",
                    "गहरे रंग: गहरे रत्नों जैसे रंग आम हैं, साथ में कॉन्ट्रास्ट बॉर्डर।",
                    "धीमी बुनाई: स्रोतों के अनुसार हाथ से बुनी साड़ी में डिज़ाइन के हिसाब से कुछ महीनों से लेकर साल भर या उससे ज़्यादा लग सकता है। स्रोत अलग-अलग आँकड़े देते हैं, इसलिए जो साड़ी देख रहे हैं उसके बारे में विक्रेता से पूछें।",
                ]},
                {"h": "ख़रीदते या पहनते समय इसका मतलब", "bullets": [
                    "पहले पल्लू और बॉर्डर देखें। असली बुनाई में बूटे के किनारे साफ़ होते हैं और पीछे की तरफ़ भी वही डिज़ाइन दिखता है।",
                    "पूछें कि हैंडलूम है या पावरलूम, और GI या प्रामाणिकता की क्या जानकारी है। पैठणी के नाम पर बिकने वाली कई साड़ियाँ मशीन की बनी या पैठणी-स्टाइल प्रिंट होती हैं, जो ठीक हैं बशर्ते आपको पता हो कि आप क्या ले रही हैं।",
                    "स्टाइलिंग सादी रखें: सादा या कॉन्ट्रास्ट ब्लाउज़, अच्छे झुमके की एक जोड़ी और छोटी बिंदी, ताकि पल्लू अपना काम करे।",
                    "इसे नरम सूती या मलमल में लपेटकर रखें और कभी-कभी तह बदलती रहें, ताकि ज़री एक ही सिलवट पर टूटे नहीं।",
                    "अगर बिना भारीपन के वो लुक चाहिए, तो हल्के कपड़े में पैठणी-स्टाइल साड़ी या दुपट्टा बूटों को आज़माने का आसान तरीक़ा है।",
                ]},
            ],
            "faq": [
                ("पैठणी साड़ी कितनी पुरानी है?", "स्रोत इसे पैठण के प्राचीन कपड़ा व्यापार और सातवाहन काल से जोड़ते हैं, और कुछ ईसा पूर्व दूसरी सदी के आसपास के हवाले देते हैं। सही तारीख़ें तय नहीं हैं, इसलिए इतना कहना सुरक्षित है कि ये बहुत पुरानी कला है।"),
                ("हाथ की बुनी पैठणी और प्रिंट में फ़र्क़ कैसे पहचानें?", "पल्लू और बॉर्डर का पिछला हिस्सा देखें। बुनाई में बूटा दोनों तरफ़ साफ़ धागों से दिखता है, जबकि प्रिंट में पीछे की तरफ़ सादा या फीका रहता है। विक्रेता से हैंडलूम की जानकारी माँगें।"),
                ("पैठणी की देखभाल कैसे करें?", "इसे ड्राई क्लीन करवाएँ, परफ़्यूम और सीलन से दूर रखें और नरम सूती कपड़े में तह करके रखें। कभी-कभी तह बदलें ताकि ज़री एक ही लकीर पर न टूटे।"),
            ],
        },
    },
    {
        "slug": "get-the-look-jodhaa-akbar-royal-lehenga",
        "date": "2027-01-02", "cat": "saree", "photo": "u-banarasi-lehenga-red-dupatta",
        "photo_note": "illustrative",
        "links": [("Lehengas for women", "महिलाओं के लिए लहँगा", "lehenga for women"),
                  ("Jhumkas for lehenga", "लहँगे के साथ झुमके", "jhumka for lehenga"),
                  ("Potli bags", "पोटली बैग", "potli bag for women")],
        "related": ["lehenga-history-ancient-to-modern", "wedding-guest-lehenga-saree-anarkali", "wear-heavy-earrings-comfortably", "wedding-bag-potli-clutch-sling", "how-to-style-shawl-with-suit-saree"],
        "en": {
            "title": "Get the look: a royal lehenga in the spirit of Jodhaa Akbar",
            "label": "Get the look",
            "desc": "Create a royal, historical-drama lehenga look on a budget: rich colour, embroidery, a draped dupatta, traditional jewellery and how to stay warm at winter weddings.",
            "card": "Rich colour, embroidery, a draped dupatta and classic jewellery: a royal lehenga look.",
            "intro": [
                "Jodhaa Akbar (2008) is still one of the films people name when they talk about royal Indian costume. Designer Neeta Lulla made the costumes for the whole cast and won the Best Costume Design award at the National Film Awards, and at the Producers Guild and IIFA awards too, according to the film's list of accolades on Wikipedia.",
                "In a 2008 Gulf News interview she said there was no reference material, so she looked at paintings and books to find fabrics and embroidery that looked close to that era, and she used materials such as crepes, tissues and woven fabrics with embroidery. We are not copying any costume here. This is a styling idea inspired by the general mood of a royal, historical look, for weddings and winter functions.",
            ],
            "sections": [
                {"h": "What makes the mood", "bullets": [
                    "Rich colour: Deep red, maroon, emerald, royal blue or mustard gold feel regal. Pick one main colour.",
                    "Embroidery with some weight: Look for thread, zari or sequin-style work on the blouse, hem or border rather than all-over glitter.",
                    "A structured lehenga with a fuller flare: It gives the flowing, dancing look that period drama outfits are known for.",
                    "A draped dupatta: Carry it over one shoulder or over the head for a ceremony, with a border that matches the skirt.",
                    "Traditional jewellery: Jhumkas, a maang tikka, bangles and a choker or a long necklace. Choose one or two statement pieces, not all of them.",
                ]},
                {"h": "How to build it on a budget", "bullets": [
                    "Spend on one hero piece: a lehenga or a heavy embroidered dupatta. Keep the blouse and accessories simpler.",
                    "Look at fabric as well as colour: georgette, crepe, silk blends and soft net drape well. Very stiff, shiny fabric can look costume-like and feels heavy.",
                    "Check the waist and the lining, and keep a spare inch for alterations, because a lehenga must sit well to look royal.",
                    "Pick one jewellery focus: if the earrings are big, keep the necklace simple. Read our guide on wearing heavy earrings comfortably.",
                    "Add a potli or a small clutch in the same colour family rather than a big bag.",
                ]},
                {"h": "Keeping warm at winter weddings", "paras": [
                    "A full-sleeve or three-quarter-sleeve blouse already adds warmth. Over it, a plain shawl in a deep or cream shade, or a light velvet or embroidered jacket, keeps the look royal instead of bulky. See our notes on styling a shawl for more ideas.",
                    "A thin thermal under the blouse and closed footwear make a long evening much easier, and neither shows in the photos.",
                ]},
                {"h": "A simple shopping list", "bullets": [
                    "One rich-colour lehenga with an embroidered hem or border.",
                    "A dupatta with a border that matches, or a contrast one.",
                    "Jhumkas or a maang tikka, and a few bangles.",
                    "A shawl or jacket for the cold, and a potli.",
                ]},
            ],
            "faq": [
                ("Do I need a heavy lehenga for this look?", "No. The royal feel comes from the colour, the flare and the dupatta. A medium-weight lehenga with good embroidery and simple accessories looks very good, and it is easier to carry."),
                ("Which colours work best?", "Deep reds, maroons, emerald, royal blue and mustard gold suit the mood. Pick one main colour and use a contrast only in the dupatta or the border."),
                ("Can I wear this to a daytime event?", "Yes, choose a lighter fabric and softer shade, cut back on jewellery and skip the heavy dupatta draping."),
            ],
        },
        "hi": {
            "title": "गेट द लुक: जोधा अकबर की झलक वाला शाही लहँगा",
            "label": "गेट द लुक",
            "desc": "कम बजट में शाही, ऐतिहासिक फ़िल्म जैसा लहँगा लुक बनाएँ: गहरा रंग, कढ़ाई, लहराता दुपट्टा, पारंपरिक गहने और सर्दी की शादियों के लिए गर्माहट के तरीक़े।",
            "card": "गहरा रंग, कढ़ाई, दुपट्टा और पारंपरिक गहने: शाही लहँगा लुक।",
            "intro": [
                "जोधा अकबर (2008) आज भी उन फ़िल्मों में गिनी जाती है जिनका नाम शाही भारतीय पोशाक की बात पर आता है। विकिपीडिया पर फ़िल्म के सम्मानों की सूची के अनुसार, डिज़ाइनर नीता लुल्ला ने पूरी कास्ट के कॉस्ट्यूम बनाए और राष्ट्रीय फ़िल्म पुरस्कार के साथ-साथ प्रोड्यूसर्स गिल्ड और IIFA में भी सर्वश्रेष्ठ कॉस्ट्यूम डिज़ाइन का पुरस्कार जीता।",
                "2008 के गल्फ़ न्यूज़ के एक इंटरव्यू में उन्होंने कहा कि कोई संदर्भ सामग्री नहीं थी, इसलिए उन्होंने पेंटिंग और किताबें देखकर उस दौर के क़रीब लगने वाले कपड़े और कढ़ाई चुनी, और क्रेप, टिशू और कढ़ाई वाले बुने हुए कपड़ों जैसी सामग्री इस्तेमाल की। यहाँ हम किसी कॉस्ट्यूम की नक़ल नहीं कर रहे। ये शादियों और सर्दी के समारोहों के लिए शाही, ऐतिहासिक मिज़ाज से प्रेरित एक स्टाइलिंग आइडिया है।",
            ],
            "sections": [
                {"h": "मिज़ाज किससे बनता है", "bullets": [
                    "गहरा रंग: गहरा लाल, मैरून, पन्ना हरा, रॉयल ब्लू या सुनहरा सरसों शाही लगते हैं। एक मुख्य रंग चुनें।",
                    "कुछ वज़न वाली कढ़ाई: पूरे कपड़े पर चमक की जगह ब्लाउज़, घेर या बॉर्डर पर धागे, ज़री या सीक्वेन वाला काम देखें।",
                    "ज़्यादा घेर वाला स्ट्रक्चर्ड लहँगा: इससे वो लहराता, नाचता हुआ रूप मिलता है जिसके लिए पीरियड ड्रामा की पोशाकें जानी जाती हैं।",
                    "सलीक़े से ओढ़ा दुपट्टा: एक कंधे पर या रस्म में सिर पर लें, बॉर्डर स्कर्ट से मेल खाता हुआ।",
                    "पारंपरिक गहने: झुमके, माँग टीका, चूड़ियाँ और चोकर या लंबा हार। एक-दो स्टेटमेंट पीस चुनें, सब एक साथ नहीं।",
                ]},
                {"h": "कम बजट में कैसे बनाएँ", "bullets": [
                    "एक हीरो पीस पर पैसा लगाएँ: लहँगा या भारी कढ़ाई वाला दुपट्टा। ब्लाउज़ और एक्सेसरीज़ सादी रखें।",
                    "रंग के साथ कपड़ा भी देखें: जॉर्जेट, क्रेप, सिल्क ब्लेंड और नरम नेट अच्छे गिरते हैं। बहुत कड़क, चमकीला कपड़ा कॉस्ट्यूम जैसा लगता है और भारी भी होता है।",
                    "कमर और अस्तर जाँचें और अल्टरेशन के लिए एक इंच ज़्यादा रखें, क्योंकि लहँगा ठीक बैठे तभी शाही लगता है।",
                    "गहनों में एक ही फ़ोकस रखें: झुमके बड़े हों तो हार सादा रखें। भारी झुमके आराम से पहनने की हमारी गाइड पढ़ें।",
                    "बड़े बैग की जगह उसी रंग-परिवार की पोटली या छोटा क्लच लें।",
                ]},
                {"h": "सर्दी की शादियों में गर्म कैसे रहें", "paras": [
                    "पूरी या थ्री-फ़ोर्थ बाँह का ब्लाउज़ पहले से गर्माहट देता है। उसके ऊपर गहरे या क्रीम रंग की सादी शॉल, या हल्की वेलवेट या कढ़ाई वाली जैकेट लुक को भारी किए बिना शाही बनाए रखती है। ज़्यादा आइडिया के लिए हमारी शॉल स्टाइलिंग वाली गाइड देखें।",
                    "ब्लाउज़ के नीचे पतला थर्मल और बंद फ़ुटवियर लंबी शाम को आसान बना देते हैं, और फ़ोटो में कुछ नहीं दिखता।",
                ]},
                {"h": "खरीदारी की सरल सूची", "bullets": [
                    "कढ़ाई वाले घेर या बॉर्डर के साथ गहरे रंग का एक लहँगा।",
                    "मेल खाते बॉर्डर वाला या कॉन्ट्रास्ट दुपट्टा।",
                    "झुमके या माँग टीका, और कुछ चूड़ियाँ।",
                    "ठंड के लिए शॉल या जैकेट, और एक पोटली।",
                ]},
            ],
            "faq": [
                ("क्या इस लुक के लिए भारी लहँगा ज़रूरी है?", "नहीं। शाही एहसास रंग, घेर और दुपट्टे से आता है। अच्छी कढ़ाई वाला मध्यम वज़न का लहँगा और सादी एक्सेसरीज़ बहुत अच्छे लगते हैं, और उन्हें सँभालना भी आसान है।"),
                ("कौन से रंग सबसे अच्छे रहते हैं?", "गहरा लाल, मैरून, पन्ना हरा, रॉयल ब्लू और सुनहरा सरसों इस मिज़ाज पर फबते हैं। एक मुख्य रंग लें और कॉन्ट्रास्ट सिर्फ़ दुपट्टे या बॉर्डर में रखें।"),
                ("क्या दिन के कार्यक्रम में पहन सकते हैं?", "हाँ, हल्का कपड़ा और नरम शेड चुनें, गहने कम रखें और भारी दुपट्टा ओढ़ने से बचें।"),
            ],
        },
    },
    {
        "slug": "how-to-drape-shawl-with-jeans-kurti-top",
        "date": "2027-01-02", "cat": "jacket", "photo": "u-rust-scarf",
        "photo_note": "illustrative",
        "links": [("Woollen shawls", "ऊनी शॉल", "woollen shawl for women"),
                  ("Stoles and scarves for winter", "सर्दियों के स्टोल और स्कार्फ़", "winter stole scarf for women"),
                  ("Jeans for women", "महिलाओं की जींस", "jeans for women")],
        "related": ["how-to-style-shawl-with-suit-saree", "winter-office-outfit-layering-women", "winter-footwear-with-ethnic-wear", "thermals-under-kurti-suit-saree"],
        "en": {
            "title": "How to drape a shawl with jeans: 5 easy ways for kurti, top or sweater",
            "label": "Style notes",
            "desc": "Five simple ways to wear a shawl with jeans and a kurti, top or sweater: the classic wrap, one-shoulder drape, belted shawl, scarf fold and a cape style.",
            "card": "Wrap, one-shoulder, belted, scarf fold: easy shawl styles to wear with jeans.",
            "intro": [
                "A shawl is the easiest winter layer to add to jeans, and it turns a plain kurti or top into a finished outfit. The trick is choosing a drape that stays in place while you walk, sit and carry a bag.",
                "These five ways use one regular shawl or stole, with no pins or special skills needed.",
            ],
            "sections": [
                {"h": "Five ways to drape it", "bullets": [
                    "Classic wrap: Fold the shawl in half lengthwise, put it around your back and let both ends fall in front. Good for offices and college.",
                    "One-shoulder drape: Place it over one shoulder and let the front end hang loose, or tuck it lightly in the waistband. Looks neat with a short kurti.",
                    "Belted shawl: Wrap it around your shoulders like a cape and put a thin belt over it at the waist. This keeps a large shawl from slipping.",
                    "Scarf fold: Fold it into a long strip, loop it once around your neck and leave both ends hanging. Best with a sweater or a plain top.",
                    "Cape style: Keep it open over both shoulders with a small knot or pin in front. Warm for outings, but keep your bag strap under it.",
                ]},
                {"h": "Match the shawl to the outfit", "bullets": [
                    "Plain kurti or top: A printed, checked or embroidered shawl gives the outfit interest.",
                    "Printed or embroidered kurti: Choose a solid shawl in one colour from the print, so the two do not compete.",
                    "Sweater or hoodie: A light scarf fold works better than a big shawl, which can look bulky.",
                    "Denim colour: Rust, mustard, maroon, grey and cream sit well with blue jeans, and with black jeans too.",
                ]},
                {"h": "Keep it comfortable", "paras": [
                    "Soft wool blends and acrylic shawls stay warm without the weight of a heavy woollen one. If you get itchy with wool, wear a thin cotton layer underneath.",
                    "Use a thin belt or a small brooch if the shawl keeps slipping, and avoid very long fringes if you travel by bike or public transport.",
                ]},
                {"h": "Before you buy", "bullets": [
                    "Check the size in the listing: around 2 metres long is easier to drape than a very short stole.",
                    "Check the fabric details and whether it is a wool blend, acrylic or pashmina-style, since the feel and warmth differ.",
                    "Look at customer photos to see the real colour in daylight.",
                ]},
            ],
            "faq": [
                ("Can I wear a shawl over a kurti with jeans?", "Yes. It is a common winter combination. Choose a short or mid-length kurti and a shawl in a colour that matches one shade of the kurti."),
                ("How do I stop a shawl from slipping?", "Wear it belted, or put a small pin or brooch on one shoulder. A stole that is not too smooth helps too."),
                ("Which shawl is best for office wear?", "A solid or lightly checked shawl in a neutral colour, draped in the classic wrap or one-shoulder style."),
            ],
        },
        "hi": {
            "title": "जींस के साथ शॉल कैसे ओढ़ें: कुर्ती, टॉप या स्वेटर के साथ 5 आसान तरीके",
            "label": "स्टाइल नोट्स",
            "desc": "जींस और कुर्ती, टॉप या स्वेटर के साथ शॉल ओढ़ने के 5 आसान तरीके: क्लासिक रैप, एक कंधे पर ड्रेप, बेल्ट वाली शॉल, स्कार्फ़ फ़ोल्ड और केप स्टाइल।",
            "card": "रैप, एक कंधा, बेल्ट, स्कार्फ़ फ़ोल्ड: जींस के साथ आसान शॉल स्टाइल।",
            "intro": [
                "जींस के साथ शॉल सबसे आसान विंटर लेयर है, और ये सादी कुर्ती या टॉप को पूरा आउटफ़िट बना देती है। असली बात ऐसा ड्रेप चुनना है जो चलते, बैठते और बैग टाँगते वक़्त अपनी जगह पर रहे।",
                "ये पाँच तरीक़े एक आम शॉल या स्टोल से बनते हैं, न पिन चाहिए न कोई ख़ास हुनर।",
            ],
            "sections": [
                {"h": "ओढ़ने के पाँच तरीक़े", "bullets": [
                    "क्लासिक रैप: शॉल को लंबाई में आधा मोड़ें, पीठ के पीछे से लेकर आएँ और दोनों सिरे आगे गिरने दें। ऑफ़िस और कॉलेज के लिए अच्छा।",
                    "एक कंधे पर ड्रेप: इसे एक कंधे पर रखें और आगे का सिरा खुला छोड़ें या हल्का सा कमर में दबा दें। छोटी कुर्ती के साथ साफ़-सुथरा लगता है।",
                    "बेल्ट वाली शॉल: शॉल को केप की तरह कंधों पर लपेटें और कमर पर पतली बेल्ट लगाएँ। इससे बड़ी शॉल फिसलती नहीं।",
                    "स्कार्फ़ फ़ोल्ड: इसे लंबी पट्टी में मोड़ें, गले में एक बार लपेटें और दोनों सिरे लटकने दें। स्वेटर या सादे टॉप के साथ सबसे अच्छा।",
                    "केप स्टाइल: दोनों कंधों पर खुली रखें, आगे छोटी गाँठ या पिन लगाएँ। घूमने के लिए गर्म, पर बैग का स्ट्रैप शॉल के नीचे रखें।",
                ]},
                {"h": "शॉल को आउटफ़िट से मिलाएँ", "bullets": [
                    "सादी कुर्ती या टॉप: प्रिंटेड, चेक वाली या कढ़ाई वाली शॉल आउटफ़िट में जान डाल देती है।",
                    "प्रिंटेड या कढ़ाई वाली कुर्ती: प्रिंट के एक रंग की सादी शॉल चुनें, ताकि दोनों आपस में टकराएँ नहीं।",
                    "स्वेटर या हुडी: बड़ी शॉल भारी लग सकती है, इसलिए हल्का स्कार्फ़ फ़ोल्ड बेहतर रहता है।",
                    "रंग: नीली जींस के साथ रस्ट, सरसों, मैरून, ग्रे और क्रीम अच्छे लगते हैं, और काली जींस के साथ भी।",
                ]},
                {"h": "आराम का ध्यान रखें", "paras": [
                    "नरम ऊनी मिक्स और एक्रिलिक शॉल भारी ऊनी शॉल के वज़न के बिना गर्म रखती हैं। ऊन से खुजली होती हो तो नीचे पतली सूती लेयर पहन लें।",
                    "शॉल बार-बार फिसले तो पतली बेल्ट या छोटा ब्रोच इस्तेमाल करें, और अगर बाइक या पब्लिक ट्रांसपोर्ट से सफ़र करती हैं तो बहुत लंबी झालर से बचें।",
                ]},
                {"h": "ख़रीदने से पहले", "bullets": [
                    "लिस्टिंग में साइज़ देखें: क़रीब 2 मीटर लंबी शॉल बहुत छोटे स्टोल से ओढ़ने में आसान रहती है।",
                    "फैब्रिक की जानकारी देखें कि ऊनी मिक्स है, एक्रिलिक या पश्मीना-स्टाइल, क्योंकि एहसास और गर्माहट अलग होती है।",
                    "दिन की रोशनी में असली रंग देखने के लिए ग्राहकों की फोटो देखें।",
                ]},
            ],
            "faq": [
                ("क्या जींस के साथ कुर्ती के ऊपर शॉल ओढ़ सकते हैं?", "हाँ, ये सर्दी का आम कॉम्बिनेशन है। छोटी या मध्यम लंबाई की कुर्ती चुनें और शॉल कुर्ती के किसी एक रंग से मिलती हुई लें।"),
                ("शॉल को फिसलने से कैसे रोकें?", "इसे बेल्ट के साथ पहनें, या एक कंधे पर छोटी पिन या ब्रोच लगाएँ। बहुत चिकनी न होने वाली स्टोल भी मदद करती है।"),
                ("ऑफ़िस के लिए कौन सी शॉल सबसे अच्छी है?", "न्यूट्रल रंग की सादी या हल्के चेक वाली शॉल, क्लासिक रैप या एक कंधे वाले तरीक़े से।"),
            ],
        },
    },
]

# Family section (kids, matching outfits, gifts for him): kept in family_articles.py
from family_articles import FAMILY_ARTICLES  # noqa: E402
ARTICLES += FAMILY_ARTICLES
