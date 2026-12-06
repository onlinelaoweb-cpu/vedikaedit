# ---------------------------------------------------------------- Fit Studio
from i18n_fit import FIT, GARMENT_Q, COLOUR_HEX, COLOUR_Q, SKIN_HEX, GARMENT_IDS, SHAPE_IDS  # noqa: E402

FIT_CSS = """<style>
  .fitmain { padding-block: 40px 64px; display: flex; flex-direction: column; gap: 36px; }
  .fitintro { max-width: 68ch; margin: 0; font-size: 1.08rem; }
  .fit { display: grid; gap: 28px; grid-template-columns: minmax(0, 1fr); }
  .stage { background: linear-gradient(180deg, #F8ECF3, #EAD3E2); border: 1px solid var(--line); border-top: 4px solid var(--gold); border-radius: 6px; padding: 18px 12px 8px; display: grid; justify-items: center; gap: 6px; }
  .stage svg { width: min(100%, 300px); height: auto; display: block; }
  .stage-cap { margin: 0; font-size: 0.78rem; color: #6E5B69; }
  .controls { display: flex; flex-direction: column; gap: 20px; min-width: 0; }
  .ctl { display: flex; flex-direction: column; gap: 8px; min-width: 0; }
  .ctl[hidden] { display: none; }
  .pills { display: flex; flex-wrap: wrap; gap: 8px; margin: 0; padding: 0; list-style: none; }
  .pill { all: unset; box-sizing: border-box; cursor: pointer; padding: 8px 15px; border: 1.5px solid var(--line); border-radius: 999px; font-size: 0.9rem; font-weight: 500; background: var(--surface); }
  .pill:hover { border-color: var(--accent); }
  .pill[aria-pressed="true"] { background: var(--hero-bg); border-color: var(--hero-bg); color: var(--hero-fg); }
  .pill:focus-visible, .sw:focus-visible { outline: 3px solid var(--accent); outline-offset: 2px; }
  .sw { all: unset; box-sizing: border-box; cursor: pointer; width: 34px; height: 34px; border-radius: 50%; border: 2px solid var(--surface); box-shadow: 0 0 0 1.5px var(--line); }
  .sw[aria-pressed="true"] { box-shadow: 0 0 0 3px var(--accent); }
  .sw.sm { width: 26px; height: 26px; }
  .tipbox { padding: 18px 20px; background: var(--surface); border: 1px solid var(--line); border-left: 4px solid var(--gold); border-radius: 6px; display: flex; flex-direction: column; gap: 10px; }
  .tipbox h2 { font-size: 1.2rem; }
  .tipbox p { margin: 0; color: var(--muted); }
  .tipbox .checklist { gap: 8px; }
  .fitnote { font-size: 0.82rem; color: var(--muted); margin: 0; }
  .fitsec { display: flex; flex-direction: column; gap: 14px; max-width: 760px; }
  .fitsec h3 { font-family: var(--font-display); font-size: 1.15rem; margin: 10px 0 0; }
  .fitsec p { margin: 0; }
  :root:lang(hi) .tipbox h2, :root:lang(hi) .fitsec h3 { font-weight: 400; }
  @media (min-width: 860px) { .fit { grid-template-columns: minmax(0, 0.85fr) minmax(0, 1.15fr); align-items: start; gap: 40px; } .stage { position: sticky; top: 16px; } }
</style>
"""

FIT_JS = r"""
(function () {
  var D = __DATA__;
  var SH = { slim: { sh: 44, b: 34, w: 27, h: 36 }, average: { sh: 47, b: 39, w: 32, h: 42 }, curvy: { sh: 48, b: 46, w: 33, h: 52 }, plus: { sh: 54, b: 52, w: 47, h: 56 } };
  var CX = 120;
  var st = { shape: "average", g: "kurti_aline", col: "0", len: "mid", sl: "short", skin: "1" };
  var HAS_LEN = { kurti_aline: 1, kurti_straight: 1, dress: 1 };

  function f1(n) { return Math.round(n * 10) / 10; }
  function pt(p) { return f1(p[0]) + "," + f1(p[1]); }
  function spline(pts, start) {
    var d = (start || "M") + pt(pts[0]);
    for (var i = 0; i < pts.length - 1; i++) {
      var p0 = pts[i - 1] || pts[i], p1 = pts[i], p2 = pts[i + 1], p3 = pts[i + 2] || p2;
      d += " C" + pt([p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6]) + " " + pt([p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6]) + " " + pt(p2);
    }
    return d;
  }
  function mir(pts) { return pts.map(function (p) { return [2 * CX - p[0], p[1]]; }).reverse(); }
  function mp(p) { return [2 * CX - p[0], p[1]]; }
  function closed(left) { return spline(left, "M") + " " + spline(mir(left), "L") + " Z"; }
  function shade(hex, f) {
    var n = parseInt(hex.slice(1), 16), c = [n >> 16, (n >> 8) & 255, n & 255];
    return "rgb(" + c.map(function (v) { return Math.round(f < 0 ? v * (1 + f) : v + (255 - v) * f); }).join(",") + ")";
  }
  function P(d, fill, stroke, sw, extra) {
    return '<path d="' + d + '" fill="' + fill + '"' + (stroke ? ' stroke="' + stroke + '" stroke-width="' + (sw || 1) + '" stroke-linejoin="round"' : "") + (extra || "") + "/>";
  }
  function Lx(v) { return CX - v; }
  function Rx(v) { return CX + v; }

  function svg() {
    var m = SH[st.shape], sh = m.sh, b = m.b, w = m.w, h = m.h;
    var skin = D.skins[+st.skin], col = D.colours[+st.col].hex, dark = shade(col, -0.28), line = "rgba(0,0,0,0.22)";
    var g = st.g, o = [];
    var armW = 10 + (sh - 44) * 0.6;
    var neckTop = [[CX - 13, 74], [Lx(sh * 0.8), 80], [Lx(sh * 0.98), 86]];

    o.push('<ellipse cx="120" cy="492" rx="78" ry="8" fill="rgba(60,20,50,0.12)"/>');
    // hair behind, legs, shoes
    o.push('<ellipse cx="120" cy="46" rx="21" ry="30" fill="#2A1A26"/>');
    [-1, 1].forEach(function (s) {
      var cx = CX + s * h * 0.5, hw = h * 0.5 * 0.97;
      var outer = [[cx - hw, 255], [cx - hw * 0.7, 360], [cx - hw * 0.4, 468]];
      var inner = [[cx + hw * 0.4, 468], [cx + hw * 0.7, 360], [cx + hw, 255]];
      o.push(P(spline(outer, "M") + " " + spline(inner, "L") + " Z", skin));
      o.push('<ellipse cx="' + f1(cx + s * 2) + '" cy="478" rx="' + f1(hw * 0.5 + 3) + '" ry="5" fill="#2A1A26"/>');
    });
    // arms
    [-1, 1].forEach(function (s) {
      o.push('<line x1="' + f1(CX + s * (sh - 3)) + '" y1="90" x2="' + f1(CX + s * (sh + 10)) + '" y2="215" stroke="' + skin + '" stroke-width="' + f1(armW) + '" stroke-linecap="round"/>');
    });
    // torso, neck, head
    var torso = [[CX - 9, 66], [Lx(sh * 0.72), 78], [Lx(sh), 88], [Lx(b), 128], [Lx(w), 182], [Lx(h), 236], [Lx(h * 0.96), 262]];
    o.push(P(closed(torso), skin));
    o.push('<rect x="111" y="50" width="18" height="24" rx="8" fill="' + skin + '"/>');
    o.push('<ellipse cx="120" cy="36" rx="17" ry="21" fill="' + skin + '"/>');
    o.push('<path d="M102 36 Q102 12 120 12 Q138 12 138 36 Q131 25 120 25 Q109 25 102 36 Z" fill="#2A1A26"/>');

    var e = 4 + (sh > 50 ? 2 : 0);
    var slEnd = st.sl === "short" ? 124 : st.sl === "three" ? 172 : 0;
    function sleeves() {
      if (!slEnd) return;
      [-1, 1].forEach(function (s) {
        var x2 = CX + s * (sh + 4 + (slEnd - 90) * 0.1);
        o.push('<line x1="' + f1(CX + s * (sh - 4)) + '" y1="91" x2="' + f1(x2) + '" y2="' + slEnd + '" stroke="' + col + '" stroke-width="' + f1(armW + 6) + '" stroke-linecap="butt"/>');
      });
    }
    function neckhole() { o.push('<path d="M107,77 Q120,104 133,77 Z" fill="' + skin + '"/>'); }

    if (g === "kurti_straight" || g === "kurti_aline") {
      var hemY = { short: 252, mid: 335, long: 415 }[st.len];
      var left;
      if (g === "kurti_straight") {
        left = neckTop.concat([[Lx(b + e), 128], [Lx(w + e + 2), 182], [Lx(h + e), 238], [Lx(h + e), hemY]]);
      } else {
        var fl = hemY - 238;
        left = neckTop.concat([[Lx(b + e), 128], [Lx(w + e + 3), 182], [Lx(h + e + 2 + fl * 0.04), 238], [Lx(h + e + 4 + fl * 0.11), hemY]]);
      }
      sleeves();
      o.push(P(closed(left), col, line));
      neckhole();
    } else if (g === "anarkali" || g === "dress") {
      var bod, c1, c2, hem, hy, dip;
      if (g === "anarkali") {
        bod = neckTop.concat([[Lx(b + e), 128], [Lx(w + e), 176]]);
        c1 = [Lx(w + e + 3), 240]; c2 = [Lx(70), 370]; hem = [Lx(88), 432]; hy = 432; dip = 12;
      } else {
        hy = { short: 300, mid: 345, long: 425 }[st.len];
        var hw = 60 + (hy - 300) * 0.14 + (h - 42) * 0.5;
        bod = neckTop.concat([[Lx(b + e * 0.6), 128], [Lx(w + 2), 182]]);
        c1 = [Lx(w + 4), 210]; c2 = [Lx(hw * 0.92), hy - 55]; hem = [Lx(hw), hy]; dip = 9;
      }
      var last = bod[bod.length - 1];
      var d = spline(bod, "M") + " C" + pt(c1) + " " + pt(c2) + " " + pt(hem) + " Q" + pt([CX, hy + dip]) + " " + pt(mp(hem)) + " C" + pt(mp(c2)) + " " + pt(mp(c1)) + " " + pt(mp(last)) + " " + spline(mir(bod), "L") + " Z";
      sleeves();
      o.push(P(d, col, line));
      neckhole();
    } else if (g === "saree") {
      var skirt = [[Lx(w + 3), 180], [Lx(h + 6), 240], [Lx(h * 0.85 + 5), 360], [Lx(h * 0.5 + 9), 468]];
      o.push(P(closed(skirt), col, line));
      [-14, 0, 14].forEach(function (dx) {
        o.push('<path d="M' + (CX + dx) + ',215 L' + f1(CX + dx * 0.6) + ',468" stroke="' + dark + '" stroke-opacity="0.5" stroke-width="1.4" fill="none"/>');
      });
      var blouse = neckTop.concat([[Lx(b + 2), 126], [Lx(w + 2), 166]]);
      sleeves();
      o.push(P(closed(blouse), dark, line));
      neckhole();
      var pal = [[Lx(sh) + 2, 84], [Lx(sh) + 30, 84], [Rx(b) + 8, 170], [Rx(h) + 12, 310], [Rx(h) - 16, 310], [Rx(b) - 22, 170]];
      o.push(P("M" + pal.map(pt).join(" L") + " Z", shade(col, 0.18), line));
      [0.3, 0.6].forEach(function (t) {
        var a = [pal[0][0] + (pal[1][0] - pal[0][0]) * t, 84], z = [pal[5][0] + (pal[4][0] - pal[5][0]) * t, 310];
        o.push('<path d="M' + pt(a) + " Q" + pt([Rx(b) + 4 * t, 190]) + " " + pt(z) + '" stroke="' + dark + '" stroke-opacity="0.35" stroke-width="1.2" fill="none"/>');
      });
    } else if (g === "coord") {
      var bottom = [[Lx(w + 2), 180], [Lx(h + 5), 238], [Lx(h + 24), 360], [Lx(h + 30), 470]];
      o.push(P(closed(bottom), col, line));
      o.push('<path d="M120,262 L120,470" stroke="' + dark + '" stroke-opacity="0.55" stroke-width="1.4" fill="none"/>');
      var top = neckTop.concat([[Lx(b + e), 128], [Lx(w + e + 1), 182], [Lx(h + e), 240]]);
      sleeves();
      o.push(P(closed(top), col, line));
      neckhole();
    }
    return '<svg viewBox="0 0 240 510" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="' + D.ui.stage_label + '">' + o.join("") + "</svg>";
  }

  function byId(id) { return document.getElementById(id); }
  function build(id, key, items, kind) {
    var ul = byId(id);
    items.forEach(function (it) {
      var li = document.createElement("li"), b = document.createElement("button");
      b.type = "button"; b.setAttribute("data-k", key); b.setAttribute("data-v", it.v);
      if (kind) { b.className = "sw" + (kind === "skin" ? " sm" : ""); b.style.background = it.hex; b.setAttribute("aria-label", it.label); b.title = it.label; }
      else { b.className = "pill"; b.textContent = it.label; }
      b.addEventListener("click", function () { st[key] = it.v; render(); });
      li.appendChild(b); ul.appendChild(li);
    });
  }
  function link() {
    var q = D.colours[+st.col].q + " " + D.gq[st.g];
    if (HAS_LEN[st.g] && st.len !== "mid") q = (st.len === "short" ? "short " : "long ") + q;
    if (st.shape === "plus") q += " " + D.plusq;
    var tag = (window.VE_CONFIG && window.VE_CONFIG.tag) || "YOURTAG-21";
    var a = byId("buy");
    a.setAttribute("data-q", q);
    a.href = "https://www.amazon.in/s?k=" + encodeURIComponent(q) + "&tag=" + encodeURIComponent(tag);
  }
  function render() {
    byId("stage-svg").innerHTML = svg();
    var btns = document.querySelectorAll("button[data-k]");
    for (var i = 0; i < btns.length; i++) btns[i].setAttribute("aria-pressed", String(st[btns[i].getAttribute("data-k")] === btns[i].getAttribute("data-v")));
    byId("ctl-len").hidden = !HAS_LEN[st.g];
    var adv = D.advice[st.shape];
    byId("tip-h").textContent = adv[0];
    byId("tip-g").textContent = D.gnotes[st.g];
    byId("tip-list").innerHTML = adv[1].map(function (t) { return "<li>" + t + "</li>"; }).join("");
    link();
  }
  function init() {
    build("p-shape", "shape", D.shapes);
    build("p-g", "g", D.garments);
    build("p-col", "col", D.colour_items, "col");
    build("p-len", "len", D.lens);
    build("p-sl", "sl", D.sls);
    build("p-skin", "skin", D.skin_items, "skin");
    render();
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init); else init();
})();
"""


def fit_data(lang):
    F = FIT[lang]
    return {
        "ui": {"stage_label": F["stage_label"]},
        "shapes": [{"v": i, "label": F["shapes"][k]} for k, i in enumerate(SHAPE_IDS)],
        "garments": [{"v": i, "label": F["garments"][k]} for k, i in enumerate(GARMENT_IDS)],
        "colours": [{"hex": COLOUR_HEX[k], "q": COLOUR_Q[k]} for k in range(8)],
        "colour_items": [{"v": str(k), "hex": COLOUR_HEX[k], "label": F["colours"][k]} for k in range(8)],
        "lens": [{"v": v, "label": F["lens"][k]} for k, v in enumerate(["short", "mid", "long"])],
        "sls": [{"v": v, "label": F["sls"][k]} for k, v in enumerate(["none", "short", "three"])],
        "skins": SKIN_HEX,
        "skin_items": [{"v": str(k), "hex": SKIN_HEX[k], "label": F["skins"][k]} for k in range(4)],
        "advice": {k: [F["advice"][k][0], F["advice"][k][1]] for k in SHAPE_IDS},
        "gnotes": F["gnotes"], "gq": GARMENT_Q, "plusq": F["plus_q"],
    }


def fit_page(lang):
    u, F = UI[lang], FIT[lang]
    assert len(F["shapes"]) == 4 and len(F["garments"]) == 6 and len(F["colours"]) == 8
    data = json.dumps(fit_data(lang), ensure_ascii=False).replace("</", "<\\/")
    js = FIT_JS.replace("__DATA__", data)

    def grp(cid, key, ul, hidden=False):
        return (f'<div class="ctl" id="{cid}"{" hidden" if hidden else ""}><span class="label">{esc(F["lab"][key])}</span>'
                f'<ul class="pills" id="{ul}"></ul></div>')

    all_tips = "".join(
        f"<h3>{esc(F['advice'][k][0])}</h3><ul class=\"checklist\">" + "".join(f"<li>{esc(t)}</li>" for t in F["advice"][k][1]) + "</ul>"
        for k in SHAPE_IDS)
    faq = "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in F["faq"])
    size_href = fname(lang, "guide", "how-to-measure-size-for-online-clothes")
    main = f"""<main class="inner fitmain">
  <p class="fitintro">{esc(F['intro'])}</p>
  <div class="fit">
    <div class="stage"><div id="stage-svg"></div><p class="stage-cap">{esc(F['stage_label'])}</p></div>
    <div class="controls">
      {grp('ctl-shape', 'shape', 'p-shape')}
      {grp('ctl-g', 'g', 'p-g')}
      {grp('ctl-col', 'col', 'p-col')}
      {grp('ctl-len', 'len', 'p-len')}
      {grp('ctl-sl', 'sl', 'p-sl')}
      {grp('ctl-skin', 'skin', 'p-skin')}
      <div class="tipbox" aria-live="polite">
        <span class="label">{esc(F['tips_h'])}</span>
        <h2 id="tip-h"></h2>
        <p id="tip-g"></p>
        <ul class="checklist" id="tip-list"></ul>
        <p class="fitnote">{esc(F['advice_note'])}</p>
      </div>
      <div class="amz-links"><a class="amz" id="buy" href="https://www.amazon.in/" data-q="" target="_blank" rel="noopener noreferrer sponsored nofollow">{esc(F['buy'])} &rarr;</a></div>
      <p class="fitnote">{esc(F['disclaimer'])} {esc(u['aff_note'])}</p>
    </div>
  </div>
  <section class="fitsec"><h2>{esc(F['all_h'])}</h2>{all_tips}<p class="fitnote">{esc(F['advice_note'])}</p></section>
  <section class="fitsec"><h2>{esc(F['faq_h'])}</h2><div>{faq}</div><p><a href="{size_href}">{esc(F['size_link'])} &rarr;</a></p></section>
</main>
<script>{js}</script>"""
    body = (header_band(lang, fname("en", "fit-studio"), fname("hi", "fit-studio"), F["label"], F["h1"], updated=False)
            + "\n" + main + "\n" + footer(lang))
    return document(lang, F["title"], F["desc"], body, FIT_CSS)


