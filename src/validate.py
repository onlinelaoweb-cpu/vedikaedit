import os, re, sys, json
from html.parser import HTMLParser
OUT = "out"
VOID = {"meta","link","br","img","input","hr","path","circle","stop","source"}
class P(HTMLParser):
    def __init__(s):
        super().__init__(); s.stack=[]; s.ids=set(); s.hrefs=[]; s.errs=[]; s.lang=None
    def handle_starttag(s, t, a):
        a=dict(a)
        if t=="html": s.lang=a.get("lang")
        if "id" in a: s.ids.add(a["id"])
        if t=="a" and "href" in a: s.hrefs.append(a["href"])
        if t not in VOID: s.stack.append(t)
    def handle_startendtag(s,t,a):
        a=dict(a)
        if "id" in a: s.ids.add(a["id"])
    def handle_endtag(s,t):
        if t in VOID: return
        if not s.stack or s.stack[-1]!=t: s.errs.append(f"mismatch </{t}> stack={s.stack[-3:]}")
        else: s.stack.pop()
files = sorted(f for f in os.listdir(OUT) if f.endswith(".html"))
info = {}
bad = 0
for f in files:
    txt = open(f"{OUT}/{f}", encoding="utf-8").read()
    p = P(); p.feed(txt)
    if f != "index.fragment.html":
        assert txt.startswith("<!doctype html>"), f
        assert "charset" in txt and "viewport" in txt, f
    if p.stack or p.errs: print("TAG ERR", f, p.stack, p.errs[:3]); bad += 1
    info[f] = p
for f, p in info.items():
    for h in p.hrefs:
        if h.startswith(("http","#","mailto")): 
            if h.startswith("#") and h != "#" and h[1:] not in p.ids: print("BAD ANCHOR", f, h); bad += 1
            continue
        path, _, frag = h.partition("#")
        tgt = path or f
        if tgt == "index.html" and not os.path.exists(f"{OUT}/index.html"): tgt = "index.fragment.html"
        if not os.path.exists(f"{OUT}/{tgt}"): print("MISSING", f, h); bad += 1
        elif frag and frag not in info.get(tgt if tgt!="index.html" else "index.html", p).ids: print("BAD FRAG", f, h); bad += 1
# language integrity
hing = re.compile(r"\b(ke|ka|ki|hai|hain|aur|mein|se|ko|par|nahi|kya|kaise|chunein|dekho|dekhein)\b")
for f, p in info.items():
    txt = open(f"{OUT}/{f}", encoding="utf-8").read()
    body = re.sub(r"<script.*?</script>|<style.*?</style>|<svg.*?</svg>|<[^>]+>", " ", txt, flags=re.S)
    if p.lang == "hi":
        lat = re.findall(r"\b[A-Za-z][A-Za-z'’.-]{3,}\b", body)
        odd = sorted(set(w for w in lat if w.lower() not in {"amazon","amazon.in","vedika","edit","associate","qualifying","purchases","earn","english","hindi","nickel","sold","your","budget","style","with","blouse","piece","the","google","translate","fonts","tamil","telugu","bengali","marathi","gujarati","kannada","malayalam","punjabi","odia","assamese","urdu","associates","cookies","from","this"}))
        if odd: print("HI latin words", f, odd[:15])
    else:
        m = hing.findall(body)
        if m: print("EN hinglish?", f, set(m))
        dev = re.findall(r"[ऀ-ॿ]+", body)
        # allowed devanagari on EN pages: swatch words, hindi lang menu, hero line, art
        extra = [d for d in dev if d not in ("हिन्दी","आपका","बजट,","आपका","स्टाइल","वेदिका","बजट")]
        if extra and f!="index.html" and f!="index.fragment.html": print("EN devanagari", f, set(extra))
print("files", len(files), "problems", bad)
