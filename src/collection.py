# The Vedika Edit: "Collection" page data.
# To add a product: copy one block, change url / photo / texts. Rebuild + push.
#   url   : your amzn.to short link (SiteStripe > Get Link) or a full amazon.in product link.
#           (a full amazon.in link without tag= gets tag=thevedikaedit-21 added automatically)
#   cat   : kurti | saree | coord | dress | jhumka | bag | jutti | jacket
#   photo : one of the site's own photos (cat-kurti, cat-saree, cat-dress, cat-coord, cat-jacket,
#           cat-bag, cat-jhumka, cat-jutti, g-office, g-wedding, g-winter, g-haldi, g-nightwear, ...)
#   band  : optional soft budget label: budget | mid | premium (never a number; set only if you saw the price)
#   facts : optional {"en": [...], "hi": [...]} bullet facts read from the product page (fabric, sleeve, care). Only what the page states.
#   why   : optional {"en": "...", "hi": "..."} Priyanka's own honest one-line opinion. Only real opinions, never invented.
#   Do NOT put price / rating / "best seller" here. They change and Amazon rules don't allow
#   hand-typed prices. Do NOT use Amazon product photos.
COLLECTION = [
    {
        "url": "https://www.amazon.in/dp/B0HP1P5PSB",
        "cat": "coord",   # kurti saree coord dress jhumka bag jutti jacket
        "photo": "p-pinkpaisley",
        "en": {"tag": "Co-ord set", "name": "Blue floral print kurta with white wide-leg palazzo set",
               "note": "A V-neck kurta with bell sleeves and a matching border palazzo. Light and easy to style."},
        "hi": {"tag": "को-ऑर्ड सेट", "name": "नीला फ्लोरल प्रिंट कुर्ता और सफ़ेद वाइड-लेग पलाज़ो सेट",
               "note": "बेल स्लीव्स वाला वी-नेक कुर्ता और मैचिंग बॉर्डर पलाज़ो। हल्का और आसानी से स्टाइल होने वाला।"},
    },
    {
        "url": "https://www.amazon.in/dp/B0HSNPLKCT",
        "cat": "saree",
        "photo": "p-mehndi-bride",
        "en": {"tag": "Lehenga", "name": "Green semi-stitched lehenga choli set with zari and sequin embroidery",
               "note": "A festive lehenga choli with a net dupatta and lace border, for weddings and parties. Semi-stitched, free size."},
        "hi": {"tag": "लहंगा", "name": "ज़री और सीक्वेन कढ़ाई वाला ग्रीन सेमी-स्टिच्ड लहंगा चोली सेट",
               "note": "नेट दुपट्टे और लेस बॉर्डर वाला फेस्टिव लहंगा चोली, शादी और पार्टी के लिए। सेमी-स्टिच्ड, फ्री साइज़।"},
    },
    {
        "url": "https://www.amazon.in/dp/B0D422GKNF",
        "cat": "saree",
        "photo": "p-redlehenga",
        "en": {"tag": "Lehenga", "name": "Cotton silk blend lehenga choli dupatta set with zari weave",
               "note": "A lehenga set in a pista green skirt with a contrast dupatta and zari border. Comes with an unstitched blouse piece, free size."},
        "hi": {"tag": "लहंगा", "name": "ज़री वीव वाला कॉटन सिल्क ब्लेंड लहंगा चोली दुपट्टा सेट",
               "note": "पिस्ता ग्रीन लहंगा, कंट्रास्ट दुपट्टा और ज़री बॉर्डर। अनस्टिच्ड ब्लाउज़ पीस के साथ, फ्री साइज़।"},
    },
    {
        "url": "https://www.amazon.in/dp/B01MCQLN7X",
        "cat": "jhumka",
        "photo": "g-goldjhumka",
        "en": {"tag": "Jhumka", "name": "Shining Diva pink stone and pearl jhumki, gold-tone",
               "note": "A layered jhumki with pearl detailing and a pink drop, for weddings and festive wear."},
        "hi": {"tag": "झुमका", "name": "शाइनिंग दिवा पिंक स्टोन और पर्ल झुमकी, गोल्ड-टोन",
               "note": "मोतियों के काम और गुलाबी ड्रॉप वाली लेयर्ड झुमकी, शादी और त्योहार के लिए।"},
    },
    {
        "url": "https://www.amazon.in/dp/B0HJ54CJGT",
        "cat": "kurti",
        "photo": "g-redkurti",
        "en": {"tag": "Kurti combo", "name": "Pinkmint printed cotton blend short kurtis, pack of 3",
               "note": "Round neck and three-quarter sleeves, an easy set for daily, college and office wear."},
        "hi": {"tag": "कुर्ती कॉम्बो", "name": "पिंकमिंट प्रिंटेड कॉटन ब्लेंड शॉर्ट कुर्ती, 3 का पैक",
               "note": "राउंड नेक और थ्री-फोर्थ स्लीव, रोज़, कॉलेज और ऑफिस के लिए आसान सेट।"},
    },
    {
        "url": "https://www.amazon.in/dp/B0HHFNQRYC",
        "facts": {"en": ['Winter wool blend fabric', 'Three pieces: kurta, pant and stole', 'Floral pattern, regular fit', 'Hand wash only'], "hi": ['विंटर वूल ब्लेंड कपड़ा', 'तीन पीस: कुर्ता, पैंट और स्टोल', 'फ्लोरल पैटर्न, रेगुलर फिट', 'सिर्फ़ हाथ से धोएँ']},
        "band": "mid",
        "cat": "coord",
        "photo": "p-pinksuit",
        "en": {"tag": "Co-ord set", "name": "Greenverse winter wool blend dark pink kurta, pant and stole set",
               "note": "A warm three-piece set with a printed kurta, matching pants and a stole. A cosy pick for winter weddings and casual wear."},
        "hi": {"tag": "को-ऑर्ड सेट", "name": "ग्रीनवर्स विंटर वूल ब्लेंड डार्क पिंक कुर्ता, पैंट और स्टोल सेट",
               "note": "प्रिंटेड कुर्ता, मैचिंग पैंट और स्टोल वाला गर्म तीन-पीस सेट। सर्दियों की शादी और रोज़ के लिए।"},
    },
    {
        "url": "https://www.amazon.in/dp/B0HG5HYFLZ",
        "facts": {"en": ['Viscose blend fabric', 'Bell sleeves, round neck with slit', 'Embroidered, straight fit', 'Dry clean only'], "hi": ['विस्कोस ब्लेंड कपड़ा', 'बेल स्लीव, स्लिट वाला राउंड नेक', 'एम्ब्रॉयडरी, स्ट्रेट फिट', 'सिर्फ़ ड्राई क्लीन']},
        "band": "budget",
        "cat": "kurti",
        "photo": "p-pinkkurta",
        "en": {"tag": "Salwar suit", "name": "Anni Designer sky blue embroidered kurta, farshi salwar and dupatta set",
               "note": "A viscose blend three-piece set with bell sleeves and a round neck with slit. Light embroidery that works for office, parties and weddings."},
        "hi": {"tag": "सलवार सूट", "name": "अन्नी डिज़ाइनर स्काई ब्लू एम्ब्रॉयडरी कुर्ता, फर्शी सलवार और दुपट्टा सेट",
               "note": "विस्कोस ब्लेंड का तीन-पीस सेट, बेल स्लीव और स्लिट वाला राउंड नेक। हल्की कढ़ाई, ऑफिस, पार्टी और शादी के लिए।"},
    },
    {
        "url": "https://www.amazon.in/dp/B0FJG53WD7",
        "facts": {"en": ['Cotton blend, printed', 'Knee-length kurta, V neck, three-quarter sleeves', 'Sold with palazzo; check on Amazon exactly what is included'], "hi": ['कॉटन ब्लेंड, प्रिंटेड', 'घुटनों तक का कुर्ता, वी नेक, थ्री-फोर्थ स्लीव', 'पलाज़ो के साथ; क्या-क्या शामिल है, यह अमेज़न पर देख लें']},
        "band": "budget",
        "cat": "kurti",
        "photo": "p-floralshirt",
        "en": {"tag": "Kurta set", "name": "Meera Fab green printed cotton blend straight kurta with palazzo and dupatta",
               "note": "A knee-length kurta with a V neck and three-quarter sleeves, paired with palazzo and a dupatta. Easy for daily, office and festive wear."},
        "hi": {"tag": "कुर्ता सेट", "name": "मीरा फैब ग्रीन प्रिंटेड कॉटन ब्लेंड स्ट्रेट कुर्ता, पलाज़ो और दुपट्टा",
               "note": "वी नेक और थ्री-फोर्थ स्लीव वाला घुटनों तक का कुर्ता, पलाज़ो और दुपट्टे के साथ। रोज़, ऑफिस और त्योहार के लिए।"},
    },
]
