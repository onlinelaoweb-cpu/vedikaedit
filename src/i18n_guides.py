# -*- coding: utf-8 -*-
# 10 guides, each in English (en) and Hindi (hi). Shared: slug, related, link queries, split amounts.
# Bullets written as "Head: text" are rendered with a bold head.

def S(h, paras=None, bullets=None):
    d = {"h": h}
    if paras:
        d["paras"] = paras
    if bullets:
        d["bullets"] = bullets
    return d


GUIDES = [
    # ---------------------------------------------------------------- 1
    {
        "slug": "wedding-kurta-set-under-2000",
        "related": ["festive-look-under-1500", "how-to-choose-jhumkas", "ethnic-wear-footwear-jutti-sandals"],
        "qs": ["kurta set for women party wear under 2000", "kurta set with dupatta for women",
               "chanderi kurta set for women", "silk blend kurta set women"],
        "amounts": [2000, 500, 700, 300], "total": 3500,
        "en": {
            "h1": "Wedding Kurta Set Under ₹2,000: How to Choose",
            "desc": "How to choose a wedding kurta set under ₹2,000: fabric, size chart, colours, what the set should include and how to split your budget.",
            "label": "Wedding guide",
            "card": "Fabric, size chart, colours and a full ₹3,500 look.",
            "intro": [
                "Going to a wedding as a guest but don't want to spend a lot on your outfit? You can get a good kurta set for ₹2,000, as long as you check a few things carefully.",
                "Below is the checklist that avoids most size and quality mistakes if you read it before ordering.",
            ],
            "sections": [
                S("Check these 5 things before you order", bullets=[
                    "Fabric: Georgette, silk blend or chanderi-look suit party wear. Cotton is fine for daytime functions. Very shiny cheap polyester feels sticky in summer.",
                    "What's in the set: Read the listing description to see whether the kurta, bottom and dupatta all come together. In many listings the dupatta is sold separately.",
                    "Size chart: Measure a kurta that fits you well (chest, waist, length) and compare it with the listing's size chart. Don't rely on S, M, L alone; sizes vary by brand.",
                    "Work (embroidery): Light embroidery or print gives better quality at ₹2,000. Heavy zari work often looks weak at this budget.",
                    "Return policy: Check the return or exchange window before ordering, so a wrong size doesn't become a problem.",
                ]),
                S("How to pick colours", paras=[
                    "Pastels (peach, mint, powder blue) look good for daytime functions. Deep colours (maroon, bottle green, royal blue) stand out more at evening or night functions.",
                    "Guests usually avoid the bride's colours, red and white. Your family may have its own tradition, so it's fine to ask once.",
                ]),
            ],
            "split": ("How to split a ₹3,500 full look", ["Kurta set", "Jhumkas", "Juttis", "Potli"]),
            "mistakes": [
                "Buying from the model's photo alone. Check the model's height and size in the listing.",
                "Not reading whether the dupatta is included.",
                "Ordering only 2-3 days before the wedding. If there's a delivery or size problem, there's no time left. Order at least a week ahead.",
            ],
            "links": ["Party wear kurta set, under ₹2,000", "Kurta set with dupatta", "Chanderi style kurta set", "Silk blend kurta set"],
            "faq": [
                ("Can you get a good kurta set for ₹2,000?", "Yes. Choose by fabric, what's included in the set and reviews (especially about fit). If reviews keep complaining about size, skip that set."),
                ("How early should I order for a wedding?", "At least a week ahead, so there's time to exchange if the size is wrong."),
                ("Do I need to buy jewellery separately?", "No. With a heavy outfit, small jhumkas are enough. With a simple outfit, bigger jewellery completes the look."),
            ],
        },
        "hi": {
            "h1": "शादी के लिए ₹2,000 के अंदर कुर्ता सेट: कैसे चुनें",
            "desc": "₹2,000 के अंदर शादी के लिए कुर्ता सेट चुनने की गाइड: फैब्रिक, साइज़ चार्ट, रंग, सेट में क्या होना चाहिए और बजट कैसे बाँटें।",
            "label": "शादी गाइड",
            "card": "फैब्रिक, साइज़ चार्ट, रंग और ₹3,500 का पूरा लुक।",
            "intro": [
                "शादी में मेहमान बनकर जाना है, पर आउटफिट पर ज़्यादा पैसा नहीं लगाना? ₹2,000 में अच्छा कुर्ता सेट मिल जाता है, बस कुछ चीज़ें ध्यान से देखनी पड़ती हैं।",
                "नीचे वही चेकलिस्ट है, जो ऑर्डर से पहले मिल जाए तो साइज़ और क्वालिटी की ज़्यादातर गलतियाँ बच जाती हैं।",
            ],
            "sections": [
                S("ऑर्डर से पहले ये 5 चीज़ें देखें", bullets=[
                    "फैब्रिक: पार्टी वियर के लिए जॉर्जेट, सिल्क-ब्लेंड या चंदेरी-लुक अच्छे लगते हैं। दिन के फंक्शन के लिए कॉटन ठीक है। बहुत चमकदार सस्ता पॉलिएस्टर गर्मी में चिपचिपा लगता है।",
                    "सेट में क्या-क्या है: लिस्टिंग के डिस्क्रिप्शन में पढ़ें कि कुर्ता, बॉटम और दुपट्टा तीनों मिलते हैं या नहीं। कई लिस्टिंग में दुपट्टा अलग होता है।",
                    "साइज़ चार्ट: अपना एक ठीक फिट होने वाला कुर्ता नापें (छाती, कमर, लंबाई) और लिस्टिंग के साइज़ चार्ट से मिलाएँ। सिर्फ़ S, M, L पर भरोसा न करें, ब्रांड के हिसाब से साइज़ बदल जाता है।",
                    "काम (एम्ब्रॉयडरी): हल्की एम्ब्रॉयडरी या प्रिंट ₹2,000 में बेहतर क्वालिटी का मिलता है। बहुत भारी ज़री का काम इस बजट में अक्सर कमज़ोर दिखता है।",
                    "रिटर्न पॉलिसी: ऑर्डर से पहले रिटर्न या एक्सचेंज की विंडो देख लें, ताकि साइज़ गलत निकले तो परेशानी न हो।",
                ]),
                S("रंग कैसे चुनें", paras=[
                    "दिन के फंक्शन के लिए पेस्टल रंग (पीच, मिंट, पाउडर ब्लू) अच्छे लगते हैं। शाम या रात के फंक्शन में गहरे रंग (मरून, बॉटल ग्रीन, रॉयल ब्लू) ज़्यादा खिलते हैं।",
                    "आम तौर पर मेहमान दुल्हन के रंग, यानी लाल और सफ़ेद, से बचते हैं। परिवार की अपनी परंपरा अलग हो सकती है, तो एक बार पूछ लेना ठीक रहता है।",
                ]),
            ],
            "split": ("₹3,500 का पूरा लुक कैसे बाँटें", ["कुर्ता सेट", "झुमके", "जूतियाँ", "पोटली"]),
            "mistakes": [
                "सिर्फ़ मॉडल की फोटो देखकर खरीदना। मॉडल की हाइट और साइज़ लिस्टिंग में देखें।",
                "दुपट्टा शामिल है या नहीं, यह न पढ़ना।",
                "शादी से सिर्फ़ 2-3 दिन पहले ऑर्डर करना। डिलीवरी या साइज़ की दिक्कत हो तो समय नहीं बचता। कम से कम एक हफ़्ते पहले मँगाएँ।",
            ],
            "links": ["पार्टी वियर कुर्ता सेट, ₹2,000 के अंदर", "दुपट्टे के साथ कुर्ता सेट", "चंदेरी स्टाइल कुर्ता सेट", "सिल्क ब्लेंड कुर्ता सेट"],
            "faq": [
                ("क्या ₹2,000 में अच्छा कुर्ता सेट मिल सकता है?", "हाँ। फैब्रिक, सेट में क्या-क्या शामिल है और रिव्यू (खासकर फिटिंग के बारे में) देखकर चुनें। रिव्यू में बार-बार साइज़ की शिकायत हो तो वह सेट छोड़ दें।"),
                ("शादी के लिए कितना पहले ऑर्डर करें?", "कम से कम एक हफ़्ता पहले, ताकि साइज़ बदलना पड़े तो समय रहे।"),
                ("क्या ज्वेलरी अलग से लेना ज़रूरी है?", "नहीं। आउटफिट भारी हो तो छोटे झुमके भी काफ़ी हैं। सिंपल आउटफिट हो तो बड़ी ज्वेलरी से लुक पूरा होता है।"),
            ],
        },
    },
    # ---------------------------------------------------------------- 2
    {
        "slug": "college-kurti-under-500",
        "related": ["co-ord-set-styling", "online-fashion-shopping-mistakes", "office-wear-under-4000"],
        "qs": ["cotton kurti for women under 500", "straight kurti for women cotton",
               "kurti for college girls", "printed kurti for women under 499"],
        "amounts": [1350, 150], "total": 1500,
        "en": {
            "h1": "Kurti Under ₹500 for College: What to Look For",
            "desc": "Kurti under ₹500 for college: tips on fabric, size, colour fading and styling, plus 3 ways to wear one kurti.",
            "label": "College guide",
            "card": "Fabric, size, colour fading and 3 looks from one kurti.",
            "intro": [
                "If you go to college every day, a kurti should be comfortable, last through washes and be cheap. You can get all three for ₹500, as long as you check the fabric and reviews properly.",
            ],
            "sections": [
                S("What you can get for ₹500", paras=[
                    "At this budget you get simple cotton or rayon printed kurtis. Don't expect heavy embroidery or zari work; it is usually weak at this price.",
                ]),
                S("4 things to check", bullets=[
                    "Fabric: Cotton is the most comfortable for daily wear. Rayon is soft but can shrink in the first wash, so read the care instructions.",
                    "Size: Cotton can shrink a little after washing. If you're between two sizes, take the bigger one.",
                    "Colour fading: Check in reviews whether the colour runs in the wash. Dark colours and large prints get this complaint more often.",
                    "Length and slit: Pick a length that's comfortable for walking, climbing stairs and sitting on a bike. A kurti that's too tight or too long is a hassle in college.",
                ]),
                S("One kurti, three looks", bullets=[
                    "With jeans: Wear a straight kurti with jeans and sneakers. Casual and comfortable.",
                    "With palazzo or leggings: A simple, clean look for class or presentations.",
                    "With a jacket or shrug: In winter, add a denim jacket or long shrug on top; the kurti stays the same.",
                ]),
            ],
            "split": ("Budget for 3 kurtis in ₹1,500", ["3 kurtis (₹450 each)", "A stole or dupatta"]),
            "mistakes": [
                "Buying from the photo alone. Look at reviews with customers' own photos.",
                "Picking a very cheap 'combo' with no track record on quality. Check the seller's rating and reviews first.",
                "Ignoring the size chart. Every brand's sizing is different.",
            ],
            "links": ["Cotton kurti, under ₹500", "Straight kurti", "Kurti for college", "Printed kurti"],
            "faq": [
                ("What is the quality of a ₹500 kurti like?", "Mostly simple cotton or rayon. You can only judge stitching and colour fastness from reviews, so do read them."),
                ("Which fabric is right for daily wear?", "Cotton, because it's breathable and easy to wash."),
                ("How big a size should I take?", "If you're between two sizes and the fabric is cotton, take the bigger size. Measuring against the size chart is the most reliable way."),
            ],
        },
        "hi": {
            "h1": "कॉलेज के लिए ₹500 के अंदर कुर्ती: क्या देखें",
            "desc": "₹500 के अंदर कॉलेज के लिए कुर्ती: फैब्रिक, साइज़, रंग निकलने और स्टाइलिंग के टिप्स, और एक कुर्ती को 3 तरह से पहनने के तरीके।",
            "label": "कॉलेज गाइड",
            "card": "फैब्रिक, साइज़, रंग निकलना और एक कुर्ती के 3 लुक।",
            "intro": [
                "रोज़ कॉलेज जाना हो तो कुर्ती आरामदायक, धोने में टिकाऊ और सस्ती होनी चाहिए। ₹500 में ये तीनों चीज़ें मिल सकती हैं, बस फैब्रिक और रिव्यू सही देखने पड़ते हैं।",
            ],
            "sections": [
                S("₹500 में क्या मिल सकता है", paras=[
                    "इस बजट में सिंपल कॉटन या रेयॉन की प्रिंटेड कुर्ती मिलती है। भारी एम्ब्रॉयडरी या ज़री के काम की उम्मीद न रखें, वह इस कीमत पर अक्सर कमज़ोर होता है।",
                ]),
                S("देखने वाली 4 चीज़ें", bullets=[
                    "फैब्रिक: रोज़ के लिए कॉटन सबसे आरामदायक है। रेयॉन नरम होता है पर पहली धुलाई में सिकुड़ सकता है, तो धोने के निर्देश पढ़ लें।",
                    "साइज़: कॉटन धोने के बाद थोड़ा सिकुड़ सकता है। दो साइज़ के बीच में हों तो बड़ा साइज़ लें।",
                    "रंग निकलना: रिव्यू में देखें कि धोने पर रंग जाता है या नहीं। गहरे रंग और बड़े प्रिंट पर यह शिकायत ज़्यादा होती है।",
                    "लंबाई और स्लिट: चलने, सीढ़ियाँ चढ़ने और बाइक पर बैठने में आराम वाली लंबाई चुनें। बहुत तंग या बहुत लंबी कुर्ती कॉलेज में दिक्कत देती है।",
                ]),
                S("एक कुर्ती, तीन लुक", bullets=[
                    "जीन्स के साथ: स्ट्रेट कुर्ती को जीन्स और स्नीकर्स के साथ पहनें। कैज़ुअल और आरामदायक।",
                    "पलाज़ो या लेगिंग्स के साथ: क्लासरूम या प्रेज़ेंटेशन के लिए सिंपल और साफ़ लुक।",
                    "जैकेट या श्रग के साथ: सर्दी में ऊपर से डेनिम जैकेट या लंबा श्रग डाल दें, कुर्ती वही रहेगी।",
                ]),
            ],
            "split": ("₹1,500 में 3 कुर्ती का बजट", ["3 कुर्तियाँ (₹450 प्रति कुर्ती)", "एक स्टोल या दुपट्टा"]),
            "mistakes": [
                "सिर्फ़ फोटो देखकर खरीदना। ग्राहकों की अपनी फोटो वाले रिव्यू देखें।",
                "बहुत सस्ता 'कॉम्बो' लेना, जिसकी क्वालिटी का कोई रिकॉर्ड नहीं। पहले सेलर की रेटिंग और रिव्यू देखें।",
                "साइज़ चार्ट को अनदेखा करना। हर ब्रांड का साइज़ अलग होता है।",
            ],
            "links": ["कॉटन कुर्ती, ₹500 के अंदर", "स्ट्रेट कुर्ती", "कॉलेज के लिए कुर्ती", "प्रिंटेड कुर्ती"],
            "faq": [
                ("₹500 में कुर्ती की क्वालिटी कैसी होती है?", "ज़्यादातर सिंपल कॉटन या रेयॉन की होती है। सिलाई और रंग टिकने का अंदाज़ा रिव्यू से ही लगता है, तो उन्हें ज़रूर पढ़ें।"),
                ("रोज़ के लिए कौन सा फैब्रिक सही है?", "कॉटन, क्योंकि यह हवादार है और धोने में आसान है।"),
                ("कुर्ती कितना बड़ा साइज़ लेनी चाहिए?", "अगर दो साइज़ के बीच में हों और फैब्रिक कॉटन हो तो बड़ा साइज़ लें। साइज़ चार्ट से नापना सबसे सही तरीका है।"),
            ],
        },
    },
    # ---------------------------------------------------------------- 3
    {
        "slug": "office-wear-under-4000",
        "related": ["college-kurti-under-500", "winter-layering-shrug-guide", "co-ord-set-styling"],
        "qs": ["formal kurti for women office", "palazzo trousers for women formal", "formal trousers for women",
               "handbag for women office", "flats for women formal"],
        "amounts": [1800, 900, 800, 500], "total": 4000,
        "en": {
            "h1": "5 Office Days, 5 Looks: In ₹4,000",
            "desc": "5 office looks for 5 days in ₹4,000: how many kurtis, bottoms, bags and flats you need, and how to mix and match them.",
            "label": "Office guide",
            "card": "3 kurtis, 2 bottoms, 1 bag: a 5-day plan.",
            "intro": [
                "Need a new outfit every day but don't have the budget for lots of clothes? A few pieces, mixed and matched, can make 5 different looks for 5 days.",
            ],
            "sections": [
                S("The colour rule", paras=[
                    "Keep neutral colours (navy, grey, white, black) as the base and take 1-2 accent colours (like mustard or maroon). That way every top goes with every bottom.",
                ]),
                S("What to buy", bullets=[
                    "3 formal kurtis (solid or light print)",
                    "2 bottoms: one palazzo and one straight trousers",
                    "1 handbag that fits a laptop or diary",
                    "1 pair of flats or comfortable sandals",
                ]),
            ],
            "mix": ("The 5-day plan", [
                ("Monday", "Kurti 1 + trousers"), ("Tuesday", "Kurti 2 + palazzo"), ("Wednesday", "Kurti 3 + trousers"),
                ("Thursday", "Kurti 1 + palazzo"), ("Friday", "Kurti 2 + trousers, with a stole or scarf for a new look")]),
            "split": ("The ₹4,000 budget", ["3 formal kurtis", "2 bottoms", "Handbag", "Flats"]),
            "mistakes": [
                "Buying without checking the office dress code.",
                "Buying 5 pieces in one colour, which cuts down your mix-and-match options.",
                "Not checking the bag size. If a laptop or diary won't fit, the bag is useless.",
            ],
            "links": ["Formal kurti", "Palazzo", "Straight trousers", "Office handbag", "Formal flats"],
            "faq": [
                ("Can I wear a kurti to the office every day?", "It depends on your office dress code. Ask HR or a senior once before you buy."),
                ("How many clothes are enough for 5 days?", "3 tops and 2 bottoms give you 5 different combinations."),
                ("What kind of bag should I buy?", "One that fits a laptop or diary, lunch and small items, and is comfortable on the shoulder."),
            ],
        },
        "hi": {
            "h1": "ऑफ़िस के 5 दिन, 5 लुक: ₹4,000 में",
            "desc": "₹4,000 में ऑफ़िस के लिए 5 दिन के 5 लुक: कितनी कुर्तियाँ, बॉटम, बैग और फ्लैट्स चाहिए, और उन्हें मिक्स-मैच कैसे करें।",
            "label": "ऑफ़िस गाइड",
            "card": "3 कुर्तियाँ, 2 बॉटम, 1 बैग: 5 दिन का प्लान।",
            "intro": [
                "रोज़ नया आउटफिट चाहिए पर बहुत सारे कपड़े खरीदने का बजट नहीं? कुछ ही चीज़ों को मिक्स-मैच करके 5 दिन के 5 अलग लुक बन सकते हैं।",
            ],
            "sections": [
                S("रंग का नियम", paras=[
                    "न्यूट्रल रंग (नेवी, ग्रे, सफ़ेद, काला) को बेस रखें और 1-2 रंग एक्सेंट के लिए लें (जैसे मस्टर्ड या मरून)। इससे हर टॉप हर बॉटम के साथ चल जाता है।",
                ]),
                S("क्या-क्या खरीदना है", bullets=[
                    "3 फ़ॉर्मल कुर्तियाँ (सॉलिड या हल्का प्रिंट)",
                    "2 बॉटम: एक पलाज़ो और एक स्ट्रेट ट्राउज़र्स",
                    "1 हैंडबैग जिसमें लैपटॉप या डायरी आ जाए",
                    "1 फ्लैट्स या आराम वाली सैंडल",
                ]),
            ],
            "mix": ("5 दिन का प्लान", [
                ("सोमवार", "कुर्ती 1 + ट्राउज़र्स"), ("मंगलवार", "कुर्ती 2 + पलाज़ो"), ("बुधवार", "कुर्ती 3 + ट्राउज़र्स"),
                ("गुरुवार", "कुर्ती 1 + पलाज़ो"), ("शुक्रवार", "कुर्ती 2 + ट्राउज़र्स, स्टोल या स्कार्फ़ से नया लुक")]),
            "split": ("₹4,000 का बजट", ["3 फ़ॉर्मल कुर्तियाँ", "2 बॉटम", "हैंडबैग", "फ्लैट्स"]),
            "mistakes": [
                "ऑफ़िस का ड्रेस कोड देखे बिना खरीदना।",
                "एक ही रंग के 5 कपड़े लेना, जिससे मिक्स-मैच के विकल्प कम हो जाते हैं।",
                "बैग का साइज़ न देखना। लैपटॉप या डायरी न आए तो बैग बेकार है।",
            ],
            "links": ["फ़ॉर्मल कुर्ती", "पलाज़ो", "स्ट्रेट ट्राउज़र्स", "ऑफ़िस हैंडबैग", "फ़ॉर्मल फ्लैट्स"],
            "faq": [
                ("क्या ऑफ़िस में रोज़ कुर्ती पहन सकते हैं?", "यह ऑफ़िस के ड्रेस कोड पर निर्भर करता है। पहले एचआर या सीनियर से एक बार पूछ लें।"),
                ("5 दिन के लिए कितने कपड़े काफ़ी हैं?", "3 टॉप और 2 बॉटम से 5 अलग कॉम्बिनेशन बन जाते हैं।"),
                ("बैग कैसा लेना चाहिए?", "ऐसा जिसमें लैपटॉप या डायरी, लंच और छोटी चीज़ें आ जाएँ, और जो कंधे पर आरामदायक हो।"),
            ],
        },
    },
    # ---------------------------------------------------------------- 4
    {
        "slug": "winter-layering-shrug-guide",
        "related": ["office-wear-under-4000", "festive-look-under-1500", "co-ord-set-styling"],
        "qs": ["long shrug for women winter", "women sweater", "woolen stole for women", "thermal wear for women"],
        "amounts": [900, 700, 400, 500], "total": 2500,
        "en": {
            "h1": "Winter Layering: Looks with a Shrug, Sweater and Stole",
            "desc": "How to wear a shrug, sweater and stole over a kurta or dress in winter: 4 easy ways, fabric notes and a ₹2,500 budget.",
            "label": "Winter guide",
            "card": "4 ways with a shrug, sweater and stole, in ₹2,500.",
            "intro": [
                "In a place like Delhi-NCR, just wearing a jacket isn't enough in winter. Layering keeps you warm and looks good too.",
            ],
            "sections": [
                S("4 ways to layer", bullets=[
                    "Long shrug: Over a kurta or dress. Works with both ethnic and western.",
                    "Sweater or sweatshirt: With palazzo or jeans for a casual look.",
                    "Stole or shawl: Over a kurta or saree; it works at functions too.",
                    "Jacket: Over a kurti or dress, for outings.",
                ]),
                S("Mind the fabric", paras=[
                    "Wool blend is warmer but costs more. Acrylic is cheap and light, but can itch or create static, so wear a soft inner underneath. Always check the fabric percentage in the listing.",
                ]),
                S("Colour", paras=[
                    "Deep colours (maroon, navy, bottle green, grey) look good in winter and show less dust. Keep a bright colour on one layer and the rest neutral.",
                ]),
            ],
            "split": ("A ₹2,500 winter budget", ["Shrug", "Sweater", "Stole", "Thermal inner"]),
            "mistakes": [
                "Wearing one thick piece instead of thin layers. Thin layers stacked on each other keep you warmer.",
                "Buying without checking the fabric details.",
                "Buying a shrug that's too small, so the kurta underneath sticks out.",
            ],
            "links": ["Long shrug", "Women's sweater", "Woolen stole", "Thermal inner"],
            "faq": [
                ("Which shrug looks good over a kurti?", "A long shrug that's slightly shorter than, or the same length as, the kurti. Contrast or matching colours both work."),
                ("What's cheap and warm?", "Wool blend is warmer; acrylic is cheaper. A thermal inner is a cheap and useful option."),
                ("Can I wear a shawl at a function?", "Yes, a good stole or shawl looks good with an ethnic outfit."),
            ],
        },
        "hi": {
            "h1": "सर्दी में लेयरिंग: श्रग, स्वेटर और स्टोल से लुक",
            "desc": "सर्दी में कुर्ते या ड्रेस के ऊपर श्रग, स्वेटर और स्टोल कैसे पहनें: 4 आसान तरीके, फैब्रिक की जानकारी और ₹2,500 का बजट।",
            "label": "सर्दी गाइड",
            "card": "श्रग, स्वेटर और स्टोल के 4 तरीके, ₹2,500 में।",
            "intro": [
                "दिल्ली-NCR जैसी जगह में सर्दी में सिर्फ़ जैकेट पहनना काफ़ी नहीं होता। लेयरिंग से आप गर्म भी रहती हैं और लुक भी अच्छा लगता है।",
            ],
            "sections": [
                S("लेयरिंग के 4 तरीके", bullets=[
                    "लंबा श्रग: कुर्ते या ड्रेस के ऊपर। एथनिक और वेस्टर्न दोनों के साथ चलता है।",
                    "स्वेटर या स्वेटशर्ट: पलाज़ो या जीन्स के साथ कैज़ुअल लुक के लिए।",
                    "स्टोल या शॉल: कुर्ते या साड़ी के ऊपर, फंक्शन में भी चल जाता है।",
                    "जैकेट: कुर्ती या ड्रेस के ऊपर, आउटिंग के लिए।",
                ]),
                S("फैब्रिक का ध्यान", paras=[
                    "वूल ब्लेंड ज़्यादा गर्म होता है पर महँगा होता है। एक्रेलिक सस्ता और हल्का होता है, पर कभी-कभी चुभता है या स्टैटिक बनाता है, तो अंदर नरम इनर पहन लें। लिस्टिंग में फैब्रिक का प्रतिशत ज़रूर देखें।",
                ]),
                S("रंग", paras=[
                    "गहरे रंग (मरून, नेवी, बॉटल ग्रीन, ग्रे) सर्दी में अच्छे लगते हैं और धूल-मिट्टी भी कम दिखाते हैं। एक ही लेयर पर ब्राइट रंग रखें, बाकी न्यूट्रल।",
                ]),
            ],
            "split": ("₹2,500 का सर्दी का बजट", ["श्रग", "स्वेटर", "स्टोल", "थर्मल इनर"]),
            "mistakes": [
                "एक मोटी चीज़ पहनने की जगह पतली लेयर न लगाना। पतली लेयर एक के ऊपर एक ज़्यादा गर्म रखती हैं।",
                "फैब्रिक की जानकारी देखे बिना खरीदना।",
                "श्रग का साइज़ बहुत छोटा लेना, जिससे अंदर का कुर्ता बाहर निकलता है।",
            ],
            "links": ["लंबा श्रग", "विमेंस स्वेटर", "वूलन स्टोल", "थर्मल इनर"],
            "faq": [
                ("कुर्ती के ऊपर कौन सा श्रग अच्छा लगता है?", "लंबा श्रग जो कुर्ती से थोड़ा छोटा या बराबर हो। रंग कॉन्ट्रास्ट या मैचिंग दोनों चलते हैं।"),
                ("सस्ता और गर्म क्या है?", "वूल ब्लेंड ज़्यादा गर्म होता है, एक्रेलिक सस्ता होता है। थर्मल इनर एक सस्ता और काम का विकल्प है।"),
                ("फंक्शन में शॉल पहन सकते हैं?", "हाँ, एक अच्छा स्टोल या शॉल एथनिक आउटफिट के साथ अच्छा लगता है।"),
            ],
        },
    },
    # ---------------------------------------------------------------- 5
    {
        "slug": "how-to-choose-jhumkas",
        "related": ["wedding-kurta-set-under-2000", "ethnic-wear-footwear-jutti-sandals", "festive-look-under-1500"],
        "qs": ["oxidised jhumka earrings for women", "gold tone jhumka earrings", "lightweight jhumka earrings",
               "stud earrings for women"],
        "amounts": [300, 400, 300], "total": 1000,
        "en": {
            "h1": "How to Choose Jhumkas: By Outfit and Face Shape",
            "desc": "How to choose jhumkas: the right size, colour and material for your outfit, face-shape tips and how to care for artificial jewellery.",
            "label": "Jewellery guide",
            "card": "By outfit and face shape, with comfort in mind.",
            "intro": [
                "A good pair of jhumkas can transform a whole outfit. But the wrong size or heavy jhumkas can make your ears hurt, so keep a few things in mind when choosing.",
            ],
            "sections": [
                S("Matching your outfit", bullets=[
                    "Heavy outfit: With zari or embroidered clothes, choose small or medium jhumkas.",
                    "Simple outfit: Big jhumkas complete a plain kurta or cotton saree.",
                    "Silver or oxidised: Look good with cotton, denim and casual kurtis.",
                    "Gold-tone: Suits silk and embroidered clothes.",
                ]),
                S("By face shape (general advice, not a firm rule)", bullets=[
                    "Round face: Long jhumkas make the face look longer.",
                    "Square face: Round or curved jhumkas soften the corners.",
                    "Long face: Small or medium jhumkas or studs look good.",
                ]),
                S("Comfort and care", bullets=[
                    "Heavy jhumkas can pull on the ear. Choose lightweight ones for long hours.",
                    "If artificial jewellery causes irritation or itching, look for 'nickel free' or 'hypoallergenic' in the listing.",
                    "Keep jewellery away from water, perfume and creams, and store it in a separate box.",
                ]),
            ],
            "split": ("3 pairs of jhumkas in ₹1,000", ["One oxidised pair", "One gold-tone pair", "One small stud pair"]),
            "mistakes": [
                "Guessing the size from the photo alone. Check length and weight in the listing.",
                "Wearing heavy jhumkas with a heavy outfit.",
                "Wearing new jhumkas to a function without trying them on first.",
            ],
            "links": ["Oxidised jhumka", "Gold tone jhumka", "Lightweight jhumkas", "Stud earrings"],
            "faq": [
                ("How big should my jhumkas be?", "It depends on the outfit. Small with a heavy outfit, bigger with a simple one."),
                ("How do I keep artificial jewellery safe for my ears?", "Look for nickel-free or hypoallergenic options, and take them off right away if you feel irritation."),
                ("How should I store jewellery?", "Dry, in a separate box, away from water and perfume."),
            ],
        },
        "hi": {
            "h1": "झुमके कैसे चुनें: आउटफिट और चेहरे के हिसाब से",
            "desc": "झुमके चुनने की गाइड: आउटफिट के साथ कौन सा साइज़, रंग और मटीरियल, चेहरे के हिसाब से सलाह और आर्टिफिशियल ज्वेलरी की देखभाल।",
            "label": "ज्वेलरी गाइड",
            "card": "आउटफिट और चेहरे के हिसाब से, आराम के साथ।",
            "intro": [
                "एक अच्छे झुमके पूरे आउटफिट को बदल देते हैं। पर गलत साइज़ या भारी झुमके कान में दर्द कर सकते हैं, इसलिए चुनते समय कुछ बातें ध्यान रखनी चाहिए।",
            ],
            "sections": [
                S("आउटफिट के साथ मैच", bullets=[
                    "भारी आउटफिट: ज़री या एम्ब्रॉयडरी वाले कपड़ों के साथ छोटे या मीडियम झुमके चुनें।",
                    "सिंपल आउटफिट: प्लेन कुर्ते या कॉटन साड़ी के साथ बड़े झुमके लुक पूरा करते हैं।",
                    "सिल्वर या ऑक्सिडाइज़्ड: कॉटन, डेनिम और कैज़ुअल कुर्ती के साथ अच्छे लगते हैं।",
                    "गोल्ड-टोन: सिल्क और एम्ब्रॉयडरी वाले कपड़ों के साथ खिलते हैं।",
                ]),
                S("चेहरे के हिसाब से (आम सलाह, कोई पक्का नियम नहीं)", bullets=[
                    "गोल चेहरा: लंबे झुमके चेहरे को लंबा दिखाते हैं।",
                    "चौकोर चेहरा: गोल या कर्व्ड झुमके कोनों को नरम दिखाते हैं।",
                    "लंबा चेहरा: छोटे या मीडियम झुमके या स्टड्स अच्छे लगते हैं।",
                ]),
                S("आराम और देखभाल", bullets=[
                    "भारी झुमके कान को खींच सकते हैं। लंबे समय के लिए हल्के झुमके चुनें।",
                    "अगर आर्टिफिशियल ज्वेलरी से कान में जलन या खुजली होती है तो लिस्टिंग में 'निकल फ्री' या 'हाइपोएलर्जेनिक' देखें।",
                    "ज्वेलरी को पानी, परफ़्यूम और क्रीम से दूर रखें, और अलग डिब्बे में रखें।",
                ]),
            ],
            "split": ("₹1,000 में 3 जोड़ी झुमके", ["एक ऑक्सिडाइज़्ड जोड़ी", "एक गोल्ड-टोन जोड़ी", "एक छोटी स्टड जोड़ी"]),
            "mistakes": [
                "सिर्फ़ फोटो देखकर साइज़ का अंदाज़ा लगाना। लिस्टिंग में लंबाई और वज़न देखें।",
                "भारी आउटफिट के साथ भारी झुमके पहन लेना।",
                "नए झुमके बिना पहनकर देखे फंक्शन के दिन पहनना।",
            ],
            "links": ["ऑक्सिडाइज़्ड झुमके", "गोल्ड टोन झुमके", "हल्के झुमके", "स्टड इयररिंग्स"],
            "faq": [
                ("कितने बड़े झुमके चुनें?", "आउटफिट के हिसाब से। भारी आउटफिट के साथ छोटे, सिंपल आउटफिट के साथ बड़े।"),
                ("आर्टिफिशियल ज्वेलरी कान में सेफ कैसे रहे?", "निकल फ्री या हाइपोएलर्जेनिक वाले विकल्प देखें, और अगर जलन हो तो तुरंत उतार दें।"),
                ("ज्वेलरी कैसे रखें?", "सूखी, अलग डिब्बे में, पानी और परफ़्यूम से दूर।"),
            ],
        },
    },
    # ---------------------------------------------------------------- 6
    {
        "slug": "saree-under-1000",
        "related": ["festive-look-under-1500", "how-to-choose-jhumkas", "wedding-kurta-set-under-2000"],
        "qs": ["cotton saree for women under 1000", "georgette saree under 1000", "ready to wear saree for women",
               "saree with blouse piece for women"],
        "amounts": [1000, 300, 200], "total": 1500,
        "en": {
            "h1": "How to Choose a Saree Under ₹1,000",
            "desc": "How to choose a saree under ₹1,000: identifying fabrics, blouse piece, ready-to-wear options and tips for first-time saree wearers.",
            "label": "Saree guide",
            "card": "Identifying fabrics, blouse piece and ready-to-wear.",
            "intro": [
                "You can find a good saree even for ₹1,000, as long as you're clear about the fabric and the blouse piece.",
            ],
            "sections": [
                S("Know your fabrics", bullets=[
                    "Cotton: For daily wear, comfortable in summer, easy to drape.",
                    "Georgette: Light and flowing, good for parties. It's slippery, so a little harder for a first time.",
                    "Chiffon: Very light and sheer; needs careful washing.",
                    "Art silk or silk blend: Shiny, for functions. Real silk isn't available at this price.",
                ]),
                S("Blouse piece", paras=[
                    "If the listing says 'with blouse piece', check whether the blouse fabric actually comes separately. Stitching the blouse costs extra, so keep a share of the budget for it.",
                ]),
                S("If you're wearing a saree for the first time", bullets=[
                    "Start with cotton or silk blend; they're easy to manage.",
                    "Ready-to-wear (pre-stitched) sarees are also available and are easy to put on.",
                    "Practise wearing it once at home first.",
                ]),
            ],
            "split": ("A saree look in ₹1,500 (estimate)", ["Saree", "Blouse stitching (estimate)", "Matching earrings"]),
            "mistakes": [
                "Not reading about the blouse piece.",
                "Buying cheap chiffon or georgette with no practice wearing sarees.",
                "Choosing colour from the photo alone. Colours can look different on screen, so check real photos in reviews.",
            ],
            "links": ["Cotton saree", "Georgette saree", "Ready to wear saree", "Saree with blouse piece"],
            "faq": [
                ("Can I get a good saree for ₹1,000?", "Yes, in cotton, georgette or art silk. Choose by fabric and reviews."),
                ("Which saree is best for a first time?", "Cotton or silk blend, or a ready-to-wear saree."),
                ("What does blouse piece mean?", "A separate piece of fabric that comes with the saree, used to stitch a blouse."),
            ],
        },
        "hi": {
            "h1": "₹1,000 के अंदर साड़ी कैसे चुनें",
            "desc": "₹1,000 के अंदर साड़ी चुनने की गाइड: फैब्रिक की पहचान, ब्लाउज़ पीस, रेडी-टू-वियर विकल्प और पहली बार साड़ी पहनने वालों के टिप्स।",
            "label": "साड़ी गाइड",
            "card": "फैब्रिक की पहचान, ब्लाउज़ पीस और रेडी-टू-वियर।",
            "intro": [
                "₹1,000 में भी अच्छी साड़ी मिल जाती है, बस फैब्रिक और ब्लाउज़ पीस के बारे में साफ़ जानकारी होनी चाहिए।",
            ],
            "sections": [
                S("फैब्रिक की पहचान", bullets=[
                    "कॉटन: रोज़ के लिए, गर्मी में आरामदायक, ड्रेप करना आसान।",
                    "जॉर्जेट: हल्का और बहता हुआ, पार्टी के लिए अच्छा। फिसलने वाला होता है, तो पहली बार के लिए थोड़ा मुश्किल।",
                    "शिफॉन: बहुत हल्का और पारदर्शी, ध्यान से धोना पड़ता है।",
                    "आर्ट सिल्क या सिल्क ब्लेंड: चमक वाली, फंक्शन के लिए। असली सिल्क इस कीमत में नहीं मिलती।",
                ]),
                S("ब्लाउज़ पीस", paras=[
                    "लिस्टिंग में 'with blouse piece' लिखा हो तो देखें कि ब्लाउज़ का कपड़ा अलग मिल रहा है या नहीं। ब्लाउज़ सिलवाने का खर्च अलग आता है, तो बजट में उसका हिस्सा रखें।",
                ]),
                S("पहली बार साड़ी पहन रही हों तो", bullets=[
                    "कॉटन या सिल्क ब्लेंड से शुरू करें, उसे सँभालना आसान है।",
                    "रेडी-टू-वियर (प्री-स्टिच्ड) साड़ी भी मिलती है, जो पहनना आसान होती है।",
                    "पहले घर पर एक बार पहनकर प्रैक्टिस कर लें।",
                ]),
            ],
            "split": ("₹1,500 में साड़ी लुक (अंदाज़ा)", ["साड़ी", "ब्लाउज़ सिलाई (अंदाज़ा)", "मैचिंग इयररिंग्स"]),
            "mistakes": [
                "ब्लाउज़ पीस के बारे में न पढ़ना।",
                "पहनने का अभ्यास न हो और सस्ता शिफॉन या जॉर्जेट ले लेना।",
                "रंग सिर्फ़ फोटो से चुनना। स्क्रीन पर रंग अलग दिख सकता है, रिव्यू में असली फोटो देखें।",
            ],
            "links": ["कॉटन साड़ी", "जॉर्जेट साड़ी", "रेडी टू वियर साड़ी", "ब्लाउज़ पीस के साथ साड़ी"],
            "faq": [
                ("₹1,000 में अच्छी साड़ी मिल सकती है?", "हाँ, कॉटन, जॉर्जेट या आर्ट सिल्क में। फैब्रिक और रिव्यू देखकर चुनें।"),
                ("पहली बार कौन सी साड़ी अच्छी रहती है?", "कॉटन या सिल्क ब्लेंड, या फिर रेडी-टू-वियर साड़ी।"),
                ("ब्लाउज़ पीस का क्या मतलब है?", "साड़ी के साथ मिलने वाला अलग कपड़ा, जिससे ब्लाउज़ सिलवाया जाता है।"),
            ],
        },
    },
    # ---------------------------------------------------------------- 7
    {
        "slug": "ethnic-wear-footwear-jutti-sandals",
        "related": ["wedding-kurta-set-under-2000", "saree-under-1000", "how-to-choose-jhumkas"],
        "qs": ["jutti for women", "kolhapuri chappal for women", "block heels for women",
               "flat sandals for women ethnic"],
        "amounts": [600, 400, 200], "total": 1200,
        "en": {
            "h1": "Footwear with Ethnic Wear: Jutti or Sandals?",
            "desc": "Which footwear to wear with kurta, saree and lehenga: jutti, kolhapuri, block heels or flats, plus size and comfort tips.",
            "label": "Footwear guide",
            "card": "What to wear with kurta, saree and lehenga.",
            "intro": [
                "The wrong footwear can spoil an ethnic look, and your feet hurt if you wear it for long. This guide keeps both comfort and style in mind.",
            ],
            "sections": [
                S("Which outfit, which footwear", bullets=[
                    "Kurta set or anarkali: Jutti or flats.",
                    "Saree: Block heels or wedges, which also help the length look right.",
                    "Lehenga or sharara: Jutti or heels. The lehenga's length hides most of the footwear.",
                    "Everyday kurti: Kolhapuri chappals or flats.",
                ]),
                S("About juttis", paras=[
                    "New juttis can feel a bit tight at first. Wear them at home for a few hours before the function so you don't get blisters.",
                ]),
                S("Size and material", bullets=[
                    "Synthetic material: It usually doesn't stretch, so get the right size straight away.",
                    "Between two sizes: Take the bigger size and add a soft insole to the pair.",
                    "Long functions: Carry an extra pair of flats.",
                ]),
            ],
            "split": ("A ₹1,200 footwear budget", ["Jutti", "Flats or kolhapuri", "Soft insole or cushion"]),
            "mistakes": [
                "Wearing new juttis straight to a function.",
                "Buying heels so high that you can't stand for long.",
                "Ignoring the outfit's colour when choosing footwear. Neutral or gold-tone goes with most outfits.",
            ],
            "links": ["Jutti", "Kolhapuri chappal", "Block heels", "Flat sandals"],
            "faq": [
                ("Which footwear goes with a lehenga?", "Jutti or heels, since the lehenga's length hides most of the footwear."),
                ("What if my jutti feel tight?", "Wear them at home for short spells over a few days to soften them, or take one size bigger."),
                ("What should I take for a long function?", "Comfortable flats or block heels, and carry an extra pair."),
            ],
        },
        "hi": {
            "h1": "एथनिक वियर के साथ फुटवियर: जूती या सैंडल?",
            "desc": "कुर्ता, साड़ी और लहंगे के साथ कौन सा फुटवियर चुनें: जूती, कोल्हापुरी, ब्लॉक हील्स या फ्लैट्स, साइज़ और आराम के टिप्स।",
            "label": "फुटवियर गाइड",
            "card": "कुर्ता, साड़ी और लहंगे के साथ क्या पहनें।",
            "intro": [
                "एथनिक आउटफिट के साथ गलत फुटवियर पूरा लुक बिगाड़ देता है, और देर तक पहनना हो तो पैर भी दर्द करते हैं। यह गाइड आराम और स्टाइल दोनों का ध्यान रखती है।",
            ],
            "sections": [
                S("कौन सा आउटफिट, कौन सा फुटवियर", bullets=[
                    "कुर्ता सेट या अनारकली: जूती या फ्लैट्स।",
                    "साड़ी: ब्लॉक हील्स या वेजेस, जिससे लंबाई भी ठीक दिखे।",
                    "लहंगा या शरारा: जूती या हील्स। लहंगे की लंबाई से फुटवियर ज़्यादा नहीं दिखता।",
                    "रोज़ की कुर्ती: कोल्हापुरी चप्पल या फ्लैट्स।",
                ]),
                S("जूती के बारे में", paras=[
                    "नई जूतियाँ शुरू में थोड़ी तंग लग सकती हैं। फंक्शन से पहले घर पर कुछ घंटे पहनकर देख लें, ताकि छाले न पड़ें।",
                ]),
                S("साइज़ और मटीरियल", bullets=[
                    "सिंथेटिक मटीरियल: यह अक्सर खिंचता नहीं है, तो साइज़ सीधे सही लें।",
                    "दो साइज़ के बीच में: बड़ा साइज़ लें और जोड़ी में सॉफ़्ट इनसोल लगा लें।",
                    "लंबे फंक्शन: एक एक्स्ट्रा फ्लैट्स की जोड़ी साथ रखें।",
                ]),
            ],
            "split": ("₹1,200 का फुटवियर बजट", ["जूती", "फ्लैट्स या कोल्हापुरी", "सॉफ़्ट इनसोल या कुशन"]),
            "mistakes": [
                "नई जूतियाँ सीधे फंक्शन में पहनना।",
                "इतनी ऊँची हील लेना जिसमें देर तक खड़े न रह सकें।",
                "फुटवियर का रंग आउटफिट से बिल्कुल न मिलाना। न्यूट्रल या गोल्ड-टोन ज़्यादातर आउटफिट के साथ चलता है।",
            ],
            "links": ["जूती", "कोल्हापुरी चप्पल", "ब्लॉक हील्स", "फ्लैट सैंडल"],
            "faq": [
                ("लहंगे के साथ कौन सा फुटवियर चलेगा?", "जूती या हील्स, क्योंकि लहंगे की लंबाई से फुटवियर ज़्यादा नहीं दिखता।"),
                ("जूती तंग हो तो क्या करें?", "घर पर कुछ दिन थोड़ी-थोड़ी देर पहनकर नरम करें, या एक साइज़ बड़ा लें।"),
                ("लंबे फंक्शन के लिए क्या लें?", "आराम वाले फ्लैट्स या ब्लॉक हील्स, और एक एक्स्ट्रा जोड़ी साथ रखें।"),
            ],
        },
    },
    # ---------------------------------------------------------------- 8
    {
        "slug": "online-fashion-shopping-mistakes",
        "related": ["college-kurti-under-500", "wedding-kurta-set-under-2000", "co-ord-set-styling"],
        "qs": ["kurta set for women", "co-ord set for women", "saree for women"],
        "amounts": None, "total": None,
        "en": {
            "h1": "7 Mistakes to Avoid When Buying Fashion Online",
            "desc": "7 mistakes people make buying clothes online: size chart, fabric, reviews, discounts, return policy and delivery, and how to avoid them.",
            "label": "Shopping guide",
            "card": "From size charts to return policies, everything.",
            "intro": [
                "Buying clothes online is easy, but a size or quality mistake can be costly. These 7 mistakes are the most common, and avoiding them isn't hard.",
            ],
            "sections": [
                S("7 common mistakes", bullets=[
                    "Not checking the size chart: Every brand's S, M, L is different. Measure a piece that fits you and compare it with the chart.",
                    "Not reading the fabric: Read the fabric name and care instructions in the listing. Rayon can shrink, and polyester feels sticky in summer.",
                    "Looking only at the photo: Look for reviews with customers' own photos. Model photos involve editing and lighting.",
                    "Going by the discount percent: The MRP can be listed very high. Compare the real price with other sellers or listings.",
                    "Skipping the return policy: Check the return or exchange window for that category.",
                    "Ignoring the seller: Check the 'Sold by' name and the seller's rating.",
                    "Ordering at the last minute: Order at least a week before the function, so there's time to exchange if the size is wrong.",
                ]),
                S("The colour trap", paras=[
                    "Colours can look a little different on screen. Check the real colour in review photos, and if the colour matters a lot (say, for a wedding), match it carefully.",
                ]),
            ],
            "links": ["See kurta sets", "See co-ord sets", "See sarees"],
            "faq": [
                ("How do I use a size chart?", "Measure a piece of clothing that fits you well (chest, waist, length) and compare it with the listing's chart."),
                ("Can I trust discounts?", "Look at the real price more than the discount percent, and compare with other sellers."),
                ("What should I check about returns?", "How many days the return window is and what conditions apply."),
            ],
        },
        "hi": {
            "h1": "ऑनलाइन फैशन खरीदते समय 7 गलतियाँ",
            "desc": "ऑनलाइन कपड़े खरीदते समय लोग ये 7 गलतियाँ करते हैं: साइज़ चार्ट, फैब्रिक, रिव्यू, डिस्काउंट, रिटर्न पॉलिसी और डिलीवरी। इनसे कैसे बचें।",
            "label": "शॉपिंग गाइड",
            "card": "साइज़ चार्ट से रिटर्न पॉलिसी तक, सब कुछ।",
            "intro": [
                "ऑनलाइन कपड़े खरीदना आसान है, पर साइज़ और क्वालिटी की गलती महँगी पड़ सकती है। ये 7 गलतियाँ सबसे आम हैं, और इनसे बचना मुश्किल नहीं।",
            ],
            "sections": [
                S("7 आम गलतियाँ", bullets=[
                    "साइज़ चार्ट न देखना: हर ब्रांड का S, M, L अलग होता है। अपना एक फिट होने वाला कपड़ा नापें और चार्ट से मिलाएँ।",
                    "फैब्रिक न पढ़ना: लिस्टिंग में फैब्रिक का नाम और धोने के निर्देश पढ़ें। रेयॉन सिकुड़ सकता है, पॉलिएस्टर गर्मी में चिपचिपा लगता है।",
                    "सिर्फ़ फोटो देखना: रिव्यू में ग्राहकों की अपनी फोटो वाले रिव्यू देखें। मॉडल की फोटो में एडिटिंग और लाइटिंग होती है।",
                    "डिस्काउंट का प्रतिशत देखना: MRP बहुत ऊँची लिखी हो सकती है। असली कीमत को दूसरे सेलर या लिस्टिंग से कंपेयर करें।",
                    "रिटर्न पॉलिसी न देखना: उस कैटेगरी में रिटर्न या एक्सचेंज की विंडो देखें।",
                    "सेलर को न देखना: 'Sold by' वाला नाम और सेलर की रेटिंग देखें।",
                    "आखिरी समय पर ऑर्डर करना: फंक्शन से कम से कम एक हफ़्ता पहले मँगाएँ, ताकि साइज़ बदलना पड़े तो समय हो।",
                ]),
                S("रंग का धोखा", paras=[
                    "स्क्रीन पर रंग थोड़ा अलग दिख सकता है। रिव्यू की फोटो में असली रंग देखें, और अगर रंग बहुत ज़रूरी है (जैसे शादी के लिए) तो ध्यान से मैच करें।",
                ]),
            ],
            "links": ["कुर्ता सेट देखें", "को-ऑर्ड सेट देखें", "साड़ी देखें"],
            "faq": [
                ("साइज़ चार्ट कैसे इस्तेमाल करें?", "अपना एक ठीक फिट होने वाला कपड़ा नापें (छाती, कमर, लंबाई) और लिस्टिंग के चार्ट से मिलाएँ।"),
                ("क्या डिस्काउंट पर भरोसा कर सकते हैं?", "डिस्काउंट के प्रतिशत से ज़्यादा असली कीमत देखें और दूसरे सेलर से कंपेयर करें।"),
                ("रिटर्न के बारे में क्या देखें?", "रिटर्न की विंडो कितने दिन की है और कौन सी शर्तें हैं।"),
            ],
        },
    },
    # ---------------------------------------------------------------- 9
    {
        "slug": "co-ord-set-styling",
        "related": ["college-kurti-under-500", "office-wear-under-4000", "online-fashion-shopping-mistakes"],
        "qs": ["co-ord set for women", "cotton co-ord set for women", "party wear co-ord set for women",
               "sling bag for women"],
        "amounts": [900, 400, 200], "total": 1500,
        "en": {
            "h1": "How to Style a Co-ord Set: 4 Easy Ways",
            "desc": "What a co-ord set is and 4 ways to wear it: the full set, as separates, with a jacket and with accessories. Size and fabric tips.",
            "label": "Styling guide",
            "card": "Full set, as separates, with a jacket, with accessories.",
            "intro": [
                "A co-ord set is a matching top and bottom pair, with the same colour, print or fabric. One set can make several looks.",
            ],
            "sections": [
                S("4 easy ways", bullets=[
                    "Full set: Wear them together. The easiest, ready-made look.",
                    "As separates: Wear the top with jeans and the bottom with a white shirt. One set makes two outfits.",
                    "A jacket or shrug on top: For winter or a more formal look.",
                    "Accessories: Sneakers and a sling bag for casual, heels and a clutch for a party.",
                ]),
                S("What to check when buying", bullets=[
                    "Size: Check the top and bottom sizes separately. In many sets the two measurements differ.",
                    "Fabric: Cotton or linen blend for summer, and slightly thicker fabric for winter.",
                    "Print: A very large print makes it hard to wear separately. A solid colour is more flexible.",
                ]),
            ],
            "split": ("A co-ord look in ₹1,500", ["Co-ord set", "Sneakers or flats", "Sling bag"]),
            "mistakes": [
                "Ordering one size even though the two pieces need different sizes.",
                "Buying a bottom that's too tight or too loose. Measure against the size chart.",
                "Buying a heavy-print set that can be worn only one way.",
            ],
            "links": ["Co-ord set", "Cotton co-ord set", "Party wear co-ord set", "Sling bag"],
            "faq": [
                ("What does co-ord set mean?", "A set of matching top and bottom in the same fabric, colour or print."),
                ("Can I wear a co-ord set as separates?", "Yes, in a solid-colour set you can wear the top and bottom with other clothes too."),
                ("Which season suits a co-ord set?", "Cotton or linen blend for summer, and thicker fabric or a jacket on top for winter."),
            ],
        },
        "hi": {
            "h1": "को-ऑर्ड सेट कैसे स्टाइल करें: 4 आसान तरीके",
            "desc": "को-ऑर्ड सेट क्या होता है और उसे 4 तरह से कैसे पहनें: पूरा सेट, अलग-अलग, जैकेट के साथ और एक्सेसरीज़ के साथ। साइज़ और फैब्रिक के टिप्स।",
            "label": "स्टाइलिंग गाइड",
            "card": "पूरा सेट, अलग-अलग, जैकेट के साथ, एक्सेसरीज़।",
            "intro": [
                "को-ऑर्ड सेट मैचिंग टॉप और बॉटम की जोड़ी होता है, जिसमें रंग, प्रिंट या फैब्रिक एक जैसा होता है। एक सेट से कई लुक बन सकते हैं।",
            ],
            "sections": [
                S("4 आसान तरीके", bullets=[
                    "पूरा सेट: एक साथ पहनें। सबसे आसान और तैयार लुक।",
                    "अलग-अलग: टॉप को जीन्स के साथ और बॉटम को सफ़ेद शर्ट के साथ पहनें। एक सेट से दो आउटफिट बन जाते हैं।",
                    "ऊपर से जैकेट या श्रग: सर्दी में या ज़्यादा फ़ॉर्मल लुक के लिए।",
                    "एक्सेसरीज़: कैज़ुअल के लिए स्नीकर्स और स्लिंग बैग, पार्टी के लिए हील्स और क्लच।",
                ]),
                S("खरीदते समय ध्यान रखें", bullets=[
                    "साइज़: टॉप और बॉटम का साइज़ अलग-अलग चेक करें। कई सेट में दोनों के नाप अलग होते हैं।",
                    "फैब्रिक: गर्मी के लिए कॉटन या लिनन ब्लेंड, और सर्दी के लिए थोड़ा मोटा फैब्रिक।",
                    "प्रिंट: बहुत बड़ा प्रिंट हो तो अलग-अलग पहनना मुश्किल होता है। सॉलिड रंग ज़्यादा फ्लेक्सिबल है।",
                ]),
            ],
            "split": ("₹1,500 में को-ऑर्ड लुक", ["को-ऑर्ड सेट", "स्नीकर्स या फ्लैट्स", "स्लिंग बैग"]),
            "mistakes": [
                "दोनों के साइज़ अलग होने के बाद भी एक ही साइज़ ऑर्डर करना।",
                "बहुत तंग या बहुत ढीला बॉटम लेना। साइज़ चार्ट से नापें।",
                "भारी प्रिंट वाला सेट लेना जो सिर्फ़ एक तरह से पहना जा सके।",
            ],
            "links": ["को-ऑर्ड सेट", "कॉटन को-ऑर्ड सेट", "पार्टी वियर को-ऑर्ड सेट", "स्लिंग बैग"],
            "faq": [
                ("को-ऑर्ड सेट का मतलब क्या है?", "मैचिंग टॉप और बॉटम का सेट, जो एक जैसे फैब्रिक, रंग या प्रिंट में होता है।"),
                ("क्या को-ऑर्ड सेट अलग-अलग पहन सकते हैं?", "हाँ, सॉलिड रंग के सेट में टॉप और बॉटम को दूसरे कपड़ों के साथ भी पहन सकते हैं।"),
                ("को-ऑर्ड सेट किस मौसम के लिए अच्छा है?", "कॉटन या लिनन ब्लेंड गर्मी के लिए, और मोटा फैब्रिक या ऊपर से जैकेट के साथ सर्दी के लिए।"),
            ],
        },
    },
    # ---------------------------------------------------------------- 10
    {
        "slug": "festive-look-under-1500",
        "related": ["wedding-kurta-set-under-2000", "saree-under-1000", "how-to-choose-jhumkas"],
        "qs": ["kurta set for women festive under 1500", "jhumka earrings for women", "dupatta for women",
               "bangles set for women"],
        "amounts": [800, 300, 250, 150], "total": 1500,
        "en": {
            "h1": "A Festive Look in ₹1,500: Diwali and Family Functions",
            "desc": "A full festive look in ₹1,500: how to choose a kurti or kurta set, jhumkas and dupatta, a colour plan and how to split the budget.",
            "label": "Festive guide",
            "card": "Kurti, jhumkas and dupatta in one palette.",
            "intro": [
                "Want to look good at the festival without putting your whole budget into the outfit? One outfit and 2 small pieces make a full festive look.",
            ],
            "sections": [
                S("The colour plan", paras=[
                    "Keep to one colour palette for the festival. For example, if the outfit is maroon, use gold and one soft colour in the dupatta or jewellery. Too many colours together feel heavy.",
                ]),
                S("The order to buy in", bullets=[
                    "Choose the outfit first: Pick everything else to match its colour.",
                    "Keep jewellery small: If the outfit has embroidery or zari, keep the jewellery light.",
                    "Take the dupatta in a contrast colour: It's the cheapest way to change the look.",
                    "Pick footwear that will work again: One you can wear with other outfits too.",
                ]),
            ],
            "split": ("A ₹1,500 festive budget", ["Kurti or kurta set", "Jhumkas", "Dupatta", "Small accessories (bindi, bangles)"]),
            "mistakes": [
                "Buying everything new. An older dupatta or jewellery can make the look too.",
                "Ordering right before the festival, when delivery can run late.",
                "Wearing too many colours at once.",
            ],
            "links": ["Festive kurta set, under ₹1,500", "Jhumkas", "Dupatta", "Bangles set"],
            "faq": [
                ("Can I put together a festive look in ₹1,500?", "Yes, a good kurti or kurta set, jhumkas and a dupatta can fit in ₹1,500."),
                ("How much jewellery should I wear?", "Small if the outfit is heavy, one statement piece if it's simple."),
                ("Which colours look good?", "Maroon, bottle green, mustard and royal blue stand out at festivals."),
            ],
        },
        "hi": {
            "h1": "त्योहार का लुक ₹1,500 में: दिवाली और फैमिली फंक्शन",
            "desc": "₹1,500 में त्योहार का पूरा लुक: कुर्ती या कुर्ता सेट, झुमके और दुपट्टा कैसे चुनें, रंग का प्लान और बजट बाँटने का तरीका।",
            "label": "त्योहार गाइड",
            "card": "कुर्ती, झुमके और दुपट्टा एक ही पैलेट में।",
            "intro": [
                "त्योहार पर अच्छा दिखना है पर पूरा बजट आउटफिट पर नहीं लगाना? एक आउटफिट और 2 छोटी चीज़ों से पूरा फेस्टिव लुक बन जाता है।",
            ],
            "sections": [
                S("रंग का प्लान", paras=[
                    "त्योहार के लिए एक ही रंग पैलेट रखें। जैसे आउटफिट मरून हो तो दुपट्टे या ज्वेलरी में गोल्ड और एक हल्का रंग। ज़्यादा रंग एक साथ भारी लगते हैं।",
                ]),
                S("खरीदने का क्रम", bullets=[
                    "पहले आउटफिट चुनें: बाकी चीज़ें उसी के रंग के हिसाब से लें।",
                    "ज्वेलरी छोटी रखें: अगर आउटफिट में एम्ब्रॉयडरी या ज़री है तो ज्वेलरी हल्की रखें।",
                    "दुपट्टा कॉन्ट्रास्ट रंग में लें: लुक बदलने का यह सबसे सस्ता तरीका है।",
                    "फुटवियर ऐसा लें जो आगे भी चले: जिसे दूसरे आउटफिट के साथ भी पहना जा सके।",
                ]),
            ],
            "split": ("₹1,500 का फेस्टिव बजट", ["कुर्ती या कुर्ता सेट", "झुमके", "दुपट्टा", "छोटी एक्सेसरीज़ (बिंदी, चूड़ियाँ)"]),
            "mistakes": [
                "सब कुछ नया खरीदना। पुराने दुपट्टे या ज्वेलरी से भी लुक बन सकता है।",
                "त्योहार के बिल्कुल पास ऑर्डर करना, जब डिलीवरी में देर हो सकती है।",
                "बहुत सारे रंग एक साथ पहनना।",
            ],
            "links": ["फेस्टिव कुर्ता सेट, ₹1,500 के अंदर", "झुमके", "दुपट्टा", "चूड़ियों का सेट"],
            "faq": [
                ("₹1,500 में फेस्टिव लुक बन सकता है?", "हाँ, एक अच्छी कुर्ती या कुर्ता सेट, झुमके और दुपट्टा ₹1,500 में आ सकते हैं।"),
                ("ज्वेलरी कितनी रखें?", "आउटफिट भारी हो तो छोटी, सिंपल हो तो एक स्टेटमेंट पीस।"),
                ("कौन से रंग अच्छे लगते हैं?", "मरून, बॉटल ग्रीन, मस्टर्ड और रॉयल ब्लू त्योहार में खिलते हैं।"),
            ],
        },
    },
]
