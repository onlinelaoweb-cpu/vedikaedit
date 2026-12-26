/* Site settings. Yahan sirf 2 cheezein badalni hain (tag aur email). */
window.VE_CONFIG = {
  // Amazon Associates tracking ID (jaise "vedikaedit-21"). Approval ke baad yahan daalo.
  tag: "thevedikaedit-21",
  // Contact email (About page aur footer mein dikhega). Khali chhodo to nahi dikhega.
  email: "thevedikaedit@gmail.com",
  // Microsoft Clarity project ID (free analytics). Khali chhodo to Clarity band rahega.
  clarity: "zoi0193k1g",
  // Google Analytics 4 Measurement ID (G-XXXXXXXXXX). Khali chhodo to GA band rahega.
  ga: "G-4WRLC140NR"
};
(function () {
  var cfg = window.VE_CONFIG;
  // Cookie notice: analytics run unless the visitor chose "No thanks" (stored on this device).
  var CK = "ve_cookie_choice", choice = null;
  try { choice = localStorage.getItem(CK); } catch (e) {}
  if (choice === "no") { cfg.clarity = ""; cfg.ga = ""; }
  function cookieNotice() {
    if (choice) return;
    var hi = (document.documentElement.lang || "").indexOf("hi") === 0;
    var box = document.createElement("div");
    box.className = "ck"; box.setAttribute("role", "region"); box.setAttribute("aria-label", hi ? "कुकी सूचना" : "Cookie notice");
    box.innerHTML = hi
      ? '<p>हम यह समझने के लिए कुकीज़ और एनालिटिक्स (Google Analytics, Microsoft Clarity) इस्तेमाल करते हैं कि कौन-से पेज काम आते हैं। <a href="hi-privacy.html">प्राइवेसी पॉलिसी</a></p><button type="button" class="ok">ठीक है</button><button type="button" class="no">नहीं, धन्यवाद</button>'
      : '<p>We use cookies and analytics (Google Analytics, Microsoft Clarity) to see which pages help readers. <a href="privacy.html">Privacy policy</a></p><button type="button" class="ok">OK</button><button type="button" class="no">No thanks</button>';
    function done(v) {
      try { localStorage.setItem(CK, v); } catch (e) {}
      if (v === "no") {
        if (window.VE_GA_ID) window["ga-disable-" + window.VE_GA_ID] = true;
        if (window.clarity) window.clarity("consent", false);
      }
      box.remove();
    }
    box.querySelector(".ok").addEventListener("click", function () { done("yes"); });
    box.querySelector(".no").addEventListener("click", function () { done("no"); });
    document.body.appendChild(box);
  }
  window.VE_GA_ID = cfg.ga;

  // Microsoft Clarity analytics (loads only if an ID is set above).
  if (cfg.clarity && /^[a-z0-9]{6,12}$/.test(cfg.clarity)) {
    (function (c, l, a, r, i, t, y) {
      c[a] = c[a] || function () { (c[a].q = c[a].q || []).push(arguments); };
      t = l.createElement(r); t.async = 1; t.src = "https://www.clarity.ms/tag/" + i;
      y = l.getElementsByTagName(r)[0]; y.parentNode.insertBefore(t, y);
    })(window, document, "clarity", "script", cfg.clarity);
  }

  // Google Analytics 4 (loads only if an ID is set above).
  if (cfg.ga && /^G-[A-Z0-9]{6,12}$/.test(cfg.ga)) {
    var gs = document.createElement("script");
    gs.async = true; gs.src = "https://www.googletagmanager.com/gtag/js?id=" + encodeURIComponent(cfg.ga);
    document.head.appendChild(gs);
    window.dataLayer = window.dataLayer || [];
    window.gtag = function () { window.dataLayer.push(arguments); };
    window.gtag("js", new Date());
    window.gtag("config", cfg.ga, { anonymize_ip: true });
    // Count every outbound Amazon click: which product / which page block sent it.
    document.addEventListener("click", function (e) {
      var a = e.target.closest ? e.target.closest("a[data-pick], a[data-q], a[data-band]") : null;
      if (!a) return;
      var pick = a.getAttribute("data-pick");
      window.gtag("event", "affiliate_click", {
        item: pick || ("search: " + (a.getAttribute("data-q") || a.textContent.trim())).slice(0, 90),
        kind: pick ? "product" : "search",
        placement: a.getAttribute("data-where") || "other",
        category: a.getAttribute("data-cat") || "",
        page: location.pathname.slice(0, 80),
        transport_type: "beacon"
      });
    }, true);
  }

  // Regional languages: open the current page through Google Translate's translate.goog proxy.
  // Works only on the live public site (not on file:// or localhost).
  function translateHref(code) {
    var loc = window.location;
    if (loc.protocol !== "http:" && loc.protocol !== "https:") return null;
    var host = loc.hostname;
    if (/\.translate\.goog$/.test(host) || host === "localhost" || /^[\d.]+$/.test(host)) return null;
    var sl = (document.documentElement.lang || "en").split("-")[0];
    var proxy = host.replace(/-/g, "--").replace(/\./g, "-") + ".translate.goog";
    return "https://" + proxy + loc.pathname + "?_x_tr_sl=" + sl + "&_x_tr_tl=" + code + "&_x_tr_hl=" + code + "&_x_tr_pto=wapp";
  }

  function apply() {
    var i, links = document.querySelectorAll("a[data-q]");
    for (i = 0; i < links.length; i++) {
      var q = links[i].getAttribute("data-q");
      links[i].href = "https://www.amazon.in/s?k=" + encodeURIComponent(q) + "&tag=" + encodeURIComponent(cfg.tag);
    }
    if (cfg.email) {
      var boxes = document.querySelectorAll("[data-contact]");
      for (i = 0; i < boxes.length; i++) {
        boxes[i].textContent = (boxes[i].getAttribute("data-label") || "") + cfg.email;
        boxes[i].hidden = false;
      }
    }
    var tl = document.querySelectorAll("a[data-tl]");
    for (i = 0; i < tl.length; i++) {
      (function (a) {
        var href = translateHref(a.getAttribute("data-tl"));
        if (href) { a.href = href; a.rel = "noopener"; return; }
        a.classList.add("off");
        a.setAttribute("aria-disabled", "true");
        a.addEventListener("click", function (e) {
          e.preventDefault();
          var hint = document.querySelector(".lang-hint");
          if (hint) hint.hidden = false;
        });
      })(tl[i]);
    }
  }
  if (document.readyState === "loading") { document.addEventListener("DOMContentLoaded", apply); document.addEventListener("DOMContentLoaded", cookieNotice); }
  else { apply(); cookieNotice(); }

  // Close the language menu on outside click or Escape.
  document.addEventListener("click", function (e) {
    var open = document.querySelectorAll("details.lang[open]");
    for (var i = 0; i < open.length; i++) if (!open[i].contains(e.target)) open[i].removeAttribute("open");
  });
  document.addEventListener("keydown", function (e) {
    if (e.key !== "Escape") return;
    var open = document.querySelectorAll("details.lang[open]");
    for (var i = 0; i < open.length; i++) { open[i].removeAttribute("open"); var s = open[i].querySelector("summary"); if (s) s.focus(); }
  });
})();
