# build.py - generates the PickWise shop from content.py and products.json.
# Run from the repo root:  python _build/build.py
import html, json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content import SITE, BASE, DATE, CATS, HOME, SHOP, INFO, CASE_STUDY, SEO, GUIDE, RELATED, ARTICLES, HOWTO, FAQ
import subprocess, datetime, re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
REL = "sponsored nofollow noopener noreferrer"
esc = html.escape
CAT = {c["key"]: c for c in CATS}
HEART_D = ("M12 21s-7.5-4.6-9.6-9.2C.9 8.4 2.7 5 6 5c2 0 3.4 1 4 2.2h4C14.6 6 16 5 18 5c3.3 0 5.1 3.4 3.6 6.8"
           "C19.5 16.4 12 21 12 21z")
HEART = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="%s"/></svg>' % HEART_D
EYE = ('<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M2 12s3.6-6.5 10-6.5S22 12 22 12s-3.6 6.5-10 6.5S2 12 2 12z"/>'
       '<circle cx="12" cy="12" r="3"/></svg>')
LINK_ICON = ('<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1"/>'
             '<path d="M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1"/></svg>')
PIN_ICON = ('<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 21s-6-6.6-6-11.5a6 6 0 0 1 12 0C18 14.4 12 21 12 21z"/>'
            '<circle cx="12" cy="9.5" r="2.3"/></svg>')
SORT_OPTS = [("new", "Newest first"), ("low", "Price: low to high"), ("high", "Price: high to low"),
             ("rated", "Top rated"), ("sold", "Most sold")]
PRICE_OPTS = [("", "Any price"), ("0-5", "Under $5"), ("5-10", "$5 to $10"), ("10-20", "$10 to $20"),
              ("20-", "$20 and up")]

# Logo: an isometric cube. Three faces = the three categories (rose, brass, blue); the heart is "saved".
FAVICON = (
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 40">'
    '<path fill="#B0306A" d="M20 2.5 36.5 12 20 21.5 3.5 12z"/><path fill="#7C5A00" d="M3.5 12 20 21.5V38L3.5 28.5z"/>'
    '<path fill="#1E58A8" d="M36.5 12 20 21.5V38L36.5 28.5z"/>'
    '<path fill="none" stroke="#FFFDFB" stroke-width="1.6" stroke-linejoin="round" '
    'd="M20 2.5 36.5 12v16.5L20 38 3.5 28.5V12zM3.5 12 20 21.5 36.5 12M20 21.5V38"/>'
    '<path transform="translate(15 7) scale(.42)" fill="#FFFDFB" d="%s"/></svg>' % HEART_D)
LOGO_SVG = FAVICON.replace('<svg xmlns="http://www.w3.org/2000/svg"',
                           '<svg class="mark" width="32" height="32" aria-hidden="true" focusable="false"')


def load_products():
    with open(os.path.join(HERE, "products.json"), encoding="utf-8") as f:
        items = json.load(f)
    items.sort(key=lambda p: p.get("added", ""), reverse=True)
    return items


PRODUCTS = load_products()
GUIDES = [d for d in ARTICLES if d["parent"]]
SUBLABEL = {v: l for _c in CATS for v, l in _c["subs"]}


def asset_ver():
    import hashlib
    h = hashlib.md5()
    for n in ("styles.css", "script.js"):
        with open(os.path.join(ROOT, n), "rb") as f:
            h.update(f.read().replace(b"\r\n", b"\n"))  # same hash on Windows and Linux checkouts
    return h.hexdigest()[:8]


VER = asset_ver()

# search suggestions: categories first, then subcategories
SUGG = []
for _c in CATS:
    SUGG.append({"l": _c["name"], "h": _c["slug"] + ".html", "i": "Category"})
for _c in CATS:
    for _v, _l in _c["subs"]:
        SUGG.append({"l": _l, "h": ("%s.html" % _v) if any(
            q["category"] == _c["key"] and q["sub"] == _v for q in PRODUCTS) else "%s.html?sub=%s" % (_c["slug"], _v),
            "i": "in " + _c["name"]})
SUGG.append({"l": "Saved items", "h": "shop.html?saved=1", "i": "Your wishlist"})


def url(slug):
    return BASE if slug == "index" else BASE + slug + ".html"


def href(slug):
    return "index.html" if slug == "index" else slug + ".html"


def ld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False) + "</script>"


def orders_txt(n):
    return ("%.1fk" % (n / 1000)).replace(".0k", "k") if n >= 1000 else str(n)


# ------------------------------------------------------------------ cards
def small_img(u, size=480):
    """AliExpress CDN serves a smaller WebP/AVIF copy when a size suffix is added (480px is about 13KB instead of 275KB)."""
    if "aliexpress-media.com" in u or "alicdn.com" in u:
        for ext in (".jpg", ".png", ".jpeg"):
            if u.lower().endswith(ext):
                return u + "_%dx%d%s_.webp" % (size, size, ext)
    return u


def card(p):
    c = CAT[p["category"]]
    price = float(p["price"])
    old = float(p["old_price"]) if p.get("old_price") else 0
    badge = ""
    if old > price:
        badge = '<span class="badge">-%d%%</span>' % round((old - price) / old * 100)
    if p.get("image"):
        img = ('<img src="%s" alt="%s" width="480" height="480" loading="lazy" decoding="async" referrerpolicy="no-referrer">'
               % (esc(small_img(p["image"]), True), esc(p["name"], True)))
    else:
        img = '<span class="noimg" aria-hidden="true">%s</span>' % esc(p["name"][:1].upper())
    rate = ""
    if p.get("rating"):
        rate = '<p class="rate"><span aria-hidden="true">&#9733;</span> %.1f' % float(p["rating"])
        if p.get("orders"):
            rate += " &middot; %s sold" % orders_txt(int(p["orders"]))
        rate += "</p>"
    price_html = "<strong>$%.2f</strong>" % price + (" <s>$%.2f</s>" % old if old > price else "")
    tip = '<p class="tip">%s</p>' % esc(p["tip"]) if p.get("tip") else ""
    link = 'href="%s" target="_blank" rel="%s"' % (esc(p["url"], True), REL)
    n = esc(p["name"], True)
    return (
        '<article class="card cat-%s" data-id="%s" data-cat="%s" data-sub="%s" data-name="%s" data-price="%.2f" '
        'data-rating="%s" data-orders="%d" data-added="%s" data-terms="%s" data-type="%s" data-page="%s.html" data-img="%s">'
        '<div class="media"><a %s aria-label="%s on AliExpress">%s</a>%s'
        '<button class="heart" type="button" aria-pressed="false" aria-label="Save %s" data-save="%s">%s</button>'
        '<button class="qv" type="button" data-qv aria-label="Quick view: %s">%s<span>Quick view</span></button></div>'
        '<div class="body"><h3><a %s>%s</a></h3>%s<p class="price">%s</p>%s</div></article>'
    ) % (c["cls"], esc(str(p["id"]), True), p["category"], p["sub"], esc(p["name"].lower(), True), price,
         p.get("rating", 0), int(p.get("orders") or 0), p.get("added", ""),
         esc(("%s %s %s" % (p["name"], SUBLABEL.get(p["sub"], ""), c["name"])).lower(), True),
         esc(SUBLABEL.get(p["sub"], ""), True), p["sub"], esc(p.get("image", ""), True), link, n, img, badge,
         n, esc(str(p["id"]), True), HEART, n, EYE, link, esc(p["name"]), rate, price_html, tip)


def placeholder(cat_key, sub_label):
    c = CAT[cat_key]
    return ('<article class="card ph cat-%s" aria-hidden="true" data-ph data-cat="%s" data-sub="">'
            '<div class="media"><span class="noimg">&#9825;</span></div>'
            '<div class="body"><h3>%s</h3><p class="tip">Coming soon</p></div></article>'
            % (c["cls"], cat_key, esc(sub_label)))


def placeholders(cat_keys, n):
    out, i = [], 0
    while len(out) < n:
        c = CAT[cat_keys[i % len(cat_keys)]]
        label = c["subs"][(i // len(cat_keys)) % len(c["subs"])][1]
        out.append(placeholder(c["key"], label))
        i += 1
    return "".join(out)


def cards_for(cat_keys, n_placeholders):
    items = [p for p in PRODUCTS if p["category"] in cat_keys]
    if items:
        return "".join(card(p) for p in items), len(items)
    return placeholders(cat_keys, n_placeholders), 0




# ------------------------------------------------------------------ facts + sub pages
def sub_items(cat_key, sub_key):
    return [p for p in PRODUCTS if p["category"] == cat_key and p["sub"] == sub_key]


def facts(items, noun):
    """Plain sentence built only from the product data: count, price range, rating range."""
    prices = [float(p["price"]) for p in items]
    rates = [float(p["rating"]) for p in items if p.get("rating")]
    if len(items) == 1:
        t = "1 pick in %s at $%.2f" % (noun, prices[0])
    else:
        t = "%d %s from $%.2f to $%.2f" % (len(items), noun, min(prices), max(prices))
    if rates:
        t += ", rated %.1f or higher" % min(rates) if len(items) > 1 else ", rated %.1f" % rates[0]
    return t + " on AliExpress. Prices are list prices in USD when last checked, and each item has a short tip."


def sub_links(cat, current=None):
    out = []
    for v, l in cat["subs"]:
        n = len(sub_items(cat["key"], v))
        if not n:
            continue
        if v == current:
            out.append('<li><span aria-current="page">%s (%d)</span></li>' % (esc(l), n))
        else:
            out.append('<li><a href="%s.html">%s (%d)</a></li>' % (v, esc(l), n))
    return '<ul class="subnav">%s</ul>\n' % "".join(out) if out else ""


def type_row(cat, current=None):
    """One row of type links that scrolls sideways on phones. Links, so every type page stays crawlable."""
    out = ['<li><a href="%s"%s>All</a></li>' % (href(cat["slug"]), ' aria-current="page"' if current is None else "")]
    for v, l in cat["subs"]:
        n = len(sub_items(cat["key"], v))
        if n:
            out.append('<li><a href="%s.html"%s>%s <span>%d</span></a></li>'
                       % (v, ' aria-current="page"' if v == current else "", esc(l), n))
    return '<nav class="types" aria-label="%s types"><ul>%s</ul></nav>\n' % (esc(cat["name"], True), "".join(out))


def tcase(label):
    return " ".join(w[:1].upper() + w[1:] for w in label.split())


def h2cards(grid):
    return grid.replace("<h3>", "<h2>").replace("</h3>", "</h2>")


def eager(grid):
    """First two product images load right away (helps the largest paint); the rest stay lazy."""
    return grid.replace(' loading="lazy"', ' fetchpriority="high"', 1).replace(' loading="lazy"', ' fetchpriority="high"', 1) \
        if grid.count(' loading="lazy"') > 2 else grid


def guide_block(sub_key):
    """Buying notes and links to related types. Text lives in content.GUIDE / RELATED."""
    g = GUIDE.get(sub_key)
    if not g:
        return ""
    names = {v: l for c in CATS for v, l in c["subs"]}
    rel = [r for r in RELATED.get(sub_key, []) if r in names and len([p for p in PRODUCTS if p["sub"] == r]) >= 2]
    out = '<section class="guide"><h2>What to check before you buy</h2>\n<p>%s</p>\n' % esc(g)
    if rel:
        out += '<p class="related">You may also like: %s.</p>\n' % ", ".join(
            '<a href="%s.html">%s</a>' % (r, esc(names[r].lower())) for r in rel)
    return out + "</section>\n"


def faq_html(key):
    qa = FAQ.get(key)
    if not qa:
        return ""
    items = "".join("<h3>%s</h3>\n<p>%s</p>\n" % (esc(q), esc(a)) for q, a in qa)
    return '<section class="guide faq"><h2>Questions and answers</h2>\n%s</section>\n' % items


def faq_ld(key):
    qa = FAQ.get(key)
    if not qa:
        return None
    return ld({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in qa]})


def nice_date(d):
    x = datetime.date.fromisoformat(d)
    return "%s %d, %d" % (x.strftime("%B"), x.day, x.year)


def page_sub(cat, sub_key, label):
    items = sub_items(cat["key"], sub_key)
    noun = "women's " + label.lower()
    tl = tcase(label)
    f = facts(items, noun)
    if sub_key in SEO:
        title, desc = SEO[sub_key]
    else:
        title = "Women's %s: %d Pick%s | PickWise" % (tl, len(items), "" if len(items) == 1 else "s")
        desc = f if len(f) <= 158 else f[:155].rsplit(" ", 1)[0] + "..."
    robots = None if len(items) >= 2 else "noindex,follow"
    trail = [("Home", BASE), (cat["name"], url(cat["slug"])), (label, BASE + sub_key + ".html")]
    img = next((p["image"] for p in items if p.get("image")), None)
    extra = [breadcrumb_ld(trail), itemlist_ld(items, sub_key, title.split(" | ")[0])] + [x for x in [faq_ld(sub_key)] if x]
    out = head(title, desc, sub_key, extra, robots, img=img, pre=True) + \
        header(sub_key, "cat-%s" % cat["cls"], cat["key"])
    out += ('<main id="main"><div class="wrap">\n<p class="crumbs"><a href="index.html">Home</a> / '
            '<a href="%s">%s</a> / %s</p>\n' % (href(cat["slug"]), esc(cat["name"]), esc(label)))
    out += "<h1>Women's %s</h1>\n<p class=\"lead\">%s for women from AliExpress, each with a short tip.</p>\n" % (
        esc(tl), esc(label))
    out += type_row(cat, sub_key)
    out += '<div data-shop data-real="%d">\n' % len(items) + toolbar()
    out += '<div class="grid" data-grid>%s</div>\n' % h2cards(eager("".join(card(p) for p in items)))
    out += empty_msgs(True) + "</div>\n"
    out += HOWTO.get(sub_key, "")
    out += faq_html(sub_key)
    out += guide_block(sub_key)
    out += guide_links(cat["key"])
    out += '<p class="facts">%s</p>\n' % esc(f)
    out += ('<p class="more"><a href="%s">Back to all %s</a></p>\n' % (href(cat["slug"]), esc(cat["name"].lower())))
    out += "</div></main>\n" + footer()
    return out


# ------------------------------------------------------------------ page parts
def head(title, desc, slug, extra_ld=(), robots=None, og="website", img=None, pre=False):
    cu = url(slug)
    r = '<meta name="robots" content="%s">\n' % robots if robots else ""
    pc = '<link rel="preconnect" href="https://ae-pic-a1.aliexpress-media.com">\n' if pre else ""
    return (
        '<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width,initial-scale=1">\n<meta name="msvalidate.01" content="B39FB86EE3E1B5398765DF6664D5F06F">\n'
        '<meta name="theme-color" content="#FFFFFF">\n'
        "<title>%s</title>\n<meta name=\"description\" content=\"%s\">\n%s"
        '<link rel="canonical" href="%s">\n'
        '<meta property="og:type" content="%s">\n<meta property="og:site_name" content="PickWise">\n'
        '<meta property="og:title" content="%s">\n<meta property="og:description" content="%s">\n'
        '<meta property="og:url" content="%s">\n<meta property="og:image" content="%s">\n<meta name="twitter:card" content="summary_large_image">\n'
        '<link rel="icon" href="favicon.svg" type="image/svg+xml">\n%s'
        '<link rel="stylesheet" href="styles.css?v=%s">\n%s</head>\n'
    ) % (esc(title), esc(desc, True), r, cu, og, esc(title, True), esc(desc, True), cu, esc(img or BASE + "og.png", True),
         pc, VER, "".join(x + "\n" for x in extra_ld))


def search_form(cls, uid, placeholder_text):
    return (
        '<form class="%s" action="shop.html" role="search" data-suggest>'
        '<label class="sr" for="q-%s">Search products</label>'
        '<input id="q-%s" name="q" type="search" placeholder="%s" autocomplete="off" role="combobox" '
        'aria-autocomplete="list" aria-expanded="false" aria-controls="sl-%s">'
        '<button type="submit">Search</button>'
        '<ul class="sugg" id="sl-%s" role="listbox" aria-label="Suggestions" hidden></ul></form>'
    ) % (cls, uid, uid, esc(placeholder_text, True), uid, uid)


def header(current, body_class, current_cat=None):
    items = ['<li><a class="top" href="shop.html"%s>All products</a></li>'
             % (' aria-current="page"' if current == "shop" else "")]
    for c in CATS:
        dd = "".join('<li><a href="%s.html"%s>%s <span>%d</span></a></li>'
                     % (v, ' aria-current="page"' if v == current else "", esc(l), len(sub_items(c["key"], v)))
                     for v, l in c["subs"] if sub_items(c["key"], v))
        dd += '<li class="dd-all"><a href="%s">Shop all %s</a></li>' % (href(c["slug"]), esc(c["name"]))
        items.append(
            '<li class="has-dd"><a class="top%s" href="%s"%s>%s</a>'
            '<button class="dd-btn" type="button" aria-expanded="false" aria-controls="dd-%s">'
            '<span class="sr">%s types</span></button><ul class="dd" id="dd-%s">%s</ul></li>'
            % (" cur" if current_cat == c["key"] else "", href(c["slug"]),
               ' aria-current="page"' if current == c["slug"] else "", esc(c["name"]),
               c["key"], esc(c["name"]), c["key"], dd))
    dd = "".join('<li><a href="%s.html"%s>%s</a></li>' % (d["slug"], ' aria-current="page"' if d["slug"] == current else "",
                                                         esc(d["crumb"])) for d in GUIDES)
    items.append(
        '<li class="has-dd"><a class="top%s" href="guides.html"%s>Guides</a>'
        '<button class="dd-btn" type="button" aria-expanded="false" aria-controls="dd-guides"><span class="sr">Guides list</span></button>'
        '<ul class="dd dd-one" id="dd-guides">%s<li class="dd-all"><a href="guides.html">All %d guides</a></li></ul></li>'
        % (" cur" if current_cat == "guides" else "", ' aria-current="page"' if current == "guides" else "", dd, len(GUIDES)))
    return (
        '<body class="%s">\n<a class="skip" href="#main">Skip to content</a>\n'
        '<header class="site-header"><div class="wrap bar">\n'
        '<a class="logo" href="index.html" aria-label="PickWise home">%s<span>PickWise</span></a>\n'
        '%s\n'
        '<a class="saved" href="shop.html?saved=1">%s<span class="sr">Saved items:</span> <span data-saved-count>0</span></a>\n'
        '<button class="menu-btn" type="button" aria-expanded="false" aria-controls="nav">Menu</button>\n'
        '</div>\n<div class="navrow"><div class="wrap"><nav id="nav" class="nav" aria-label="Main">'
        '<ul class="menu">%s</ul></nav></div></div>\n</header>\n'
    ) % (body_class, LOGO_SVG, search_form("hsearch", "h", "Search products"), HEART, "".join(items))


def footer():
    cols = [("Shop", [("shop", "All products")] + [(c["slug"], c["name"]) for c in CATS]),
            ("Guides", [(d["slug"], d["crumb"]) for d in GUIDES]),
            ("PickWise", [("about", "About"), ("how-we-pick", "How we pick"), ("contact", "Contact"),
                          ("affiliate-disclosure", "Affiliate disclosure")])]
    foot = "".join('<nav aria-label="%s"><strong>%s</strong><ul>%s</ul></nav>' % (t, t, "".join(
        '<li><a href="%s.html">%s</a></li>' % (s, esc(l)) for s, l in ls)) for t, ls in cols)
    return (
        '<footer class="site-footer"><div class="wrap">\n<div class="foot">%s</div>\n'
        '<p>&copy; 2026 PickWise. Some links may earn us a commission. <a href="affiliate-disclosure.html">Affiliate disclosure</a>.</p>\n'
        '<p>PickWise is independent and not affiliated with AliExpress. Checkout, delivery and returns happen on AliExpress.</p>\n'
        '</div></footer>\n'
        '<dialog class="qv-dialog" id="qv" aria-labelledby="qv-title">'
        '<form method="dialog"><button class="qv-close" aria-label="Close quick view">&times;</button></form>'
        '<div class="qv-grid"><div class="qv-media" data-qv-media></div><div class="qv-body">'
        '<p class="qv-type"><a data-qv-type href="shop.html"></a></p>'
        '<h2 id="qv-title" data-qv-title></h2><p class="rate" data-qv-rate></p><p class="price" data-qv-price></p>'
        '<p class="tip" data-qv-tip></p>'
        '<p><a class="btn" data-qv-link href="https://www.aliexpress.com/" target="_blank" rel="%s">View on AliExpress</a></p>'
        '<div class="qv-actions">'
        '<button type="button" class="qv-act" data-qv-save data-save="" aria-pressed="false">%s<span>Save</span></button>'
        '<button type="button" class="qv-act" data-qv-share>%s<span>Copy link</span></button>'
        '<a class="qv-act" data-qv-pin href="https://www.pinterest.com/" target="_blank" rel="noopener">%s<span>Save to Pinterest</span></a>'
        '</div><p class="qv-status" data-qv-status aria-live="polite"></p>'
        '<p class="hint">Opens AliExpress in a new tab. Some links may earn us a commission.</p>'
        '</div></div>'
        '<div class="qv-nav"><button type="button" data-qv-prev aria-label="Previous product">&lsaquo; Previous</button>'
        '<span data-qv-pos></span><button type="button" data-qv-next aria-label="Next product">Next &rsaquo;</button></div>'
        '</dialog>\n'
        '<script src="script.js?v=%s" defer data-index="search-index.json?v=%s"></script>\n</body>\n</html>\n'
    ) % (foot, REL, HEART, LINK_ICON, PIN_ICON, VER, VER)


def breadcrumb_ld(trail):
    return ld({"@context": "https://schema.org", "@type": "BreadcrumbList",
               "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": u}
                                   for i, (n, u) in enumerate(trail)]})


def itemlist_ld(items, page_slug, name):
    if not items:
        return ""
    return ld({"@context": "https://schema.org", "@type": "ItemList", "name": name,
               "numberOfItems": len(items), "itemListOrder": "https://schema.org/ItemListUnordered",
               "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": p["name"],
                                    "url": "%s%s.html?p=%s" % (BASE, page_slug, p["id"])}
                                   for i, p in enumerate(items)]})


def toolbar(chips=None, key="cat"):
    chip_html = ""
    if chips:
        chip_html = ('<div class="chips-row" role="group" aria-label="Filter by category">'
                     '<button type="button" class="chip" data-chip="" aria-pressed="true">All</button>' + "".join(
                         '<button type="button" class="chip" data-chip="%s" aria-pressed="false">%s</button>' % (v, esc(l))
                         for v, l in chips) + '</div>\n')
    opts = lambda o: "".join('<option value="%s">%s</option>' % (v, esc(l)) for v, l in o)
    return (
        '<div class="toolbar" data-key="%s">\n%s<div class="tools">'
        '<label class="sel"><span class="sr">Sort by</span><select data-sort>%s</select></label>'
        '<label class="sel"><span class="sr">Price</span><select data-price>%s</select></label>'
        '<button type="button" class="clear" data-clear hidden>Clear</button></div>\n'
        '<p class="count" data-count aria-live="polite"></p>\n</div>\n'
    ) % (key, chip_html, opts(SORT_OPTS), opts(PRICE_OPTS))


def empty_msgs(has_products):
    msg = "No products match. Try another price or clear the filters." if has_products else \
        "New arrivals are on the way. Save this page and check back soon."
    return '<p class="empty" data-empty data-default="%s" hidden>%s</p>\n' % (esc(msg, True), esc(msg))


# ------------------------------------------------------------------ pages
def types_html():
    out = []
    for c in CATS:
        for v, l in c["subs"]:
            n = len(sub_items(c["key"], v))
            if n >= 2:
                out.append('<li><a href="%s.html">%s (%d)</a></li>' % (v, esc(l), n))
    return '<ul class="subnav">%s</ul>' % "".join(out)


def mix(items, n):
    """Newest first, taking turns between categories so one type does not fill the grid."""
    by = {}
    for p in items:
        by.setdefault(p["category"], []).append(p)
    out = []
    while len(out) < n and any(by.values()):
        for c in CATS:
            if by.get(c["key"]) and len(out) < n:
                out.append(by[c["key"]].pop(0))
    return out


def home_row(title, sid, items, more_href, more_text):
    if not items:
        return ""
    return ('<section aria-labelledby="%s"><div class="sec-head"><h2 id="%s" class="sec">%s</h2>'
            '<a class="see-all" href="%s">%s</a></div><div class="row">%s</div></section>\n'
            % (sid, sid, esc(title), esc(more_href, True), esc(more_text), "".join(card(p) for p in items)))


def best_sellers(c, n):
    """The best seller of each of the first n types that have products."""
    tops = [max(sub_items(c["key"], v), key=lambda p: int(p.get("orders") or 0), default=None) for v, _l in c["subs"]]
    return [p for p in tops if p and p.get("image")][:n]


def tile(c):
    """Category tile with three product photos, one from each of the first types that have products."""
    pics = best_sellers(c, 3)
    thumbs = "".join('<img src="%s" alt="" width="220" height="220" loading="lazy" decoding="async" referrerpolicy="no-referrer">'
                     % esc(small_img(p["image"], 220), True) for p in pics)
    return ('<a class="tile3d t-%s" href="%s"><span class="tile-pics" aria-hidden="true">%s</span>'
            '<span class="tile-in"><strong>%s</strong><span>%s</span><em>Shop %s</em></span></a>'
            % (c["cls"], href(c["slug"]), thumbs, esc(c["name"]), esc(c["blurb"]), esc(c["name"].split(" ")[0].lower())))


def mix(items, n):
    """Newest first, taking turns between categories so one type does not fill the grid."""
    by = {}
    for p in items:
        by.setdefault(p["category"], []).append(p)
    out = []
    while len(out) < n and any(by.values()):
        for c in CATS:
            if by.get(c["key"]) and len(out) < n:
                out.append(by[c["key"]].pop(0))
    return out


def flip_card(p, on):
    """A 3D card: listing photo on the front, the tip on the back. `on` starts turned to the tip."""
    i = esc(str(p["id"]), True)
    return (
        '<article class="flip cat-%s%s" data-flip><div class="flip-in"><i></i><i></i><i></i>'
        '<button class="flip-f" type="button" aria-expanded="%s" aria-controls="fl-%s"%s>'
        '<img src="%s" alt="" width="480" height="480" decoding="async" referrerpolicy="no-referrer">'
        '<span class="flip-n">%s</span><span class="flip-p">$%.2f</span><span class="flip-t">Turn over</span></button>'
        '<div class="flip-b" id="fl-%s"%s><p class="flip-h">%s</p><p>%s</p>'
        '<a href="%s.html?p=%s">See this product</a><button type="button">Turn back</button></div></div></article>'
    ) % (CAT[p["category"]]["cls"], " on first" if on else "", "true" if on else "false", i, " inert" if on else "",
         esc(small_img(p["image"]), True), esc(p["name"]), float(p["price"]), i, "" if on else " inert",
         esc(p["name"]), esc(p["tip"]), p["sub"], i)


def guide_rows(arts):
    return '<ul class="guides">%s</ul>' % "".join(
        '<li class="t-%s"><a href="%s.html"><strong>%s</strong><span>%s</span></a></li>'
        % (CAT[d["parent"]]["cls"], d["slug"], esc(d["h1"]), esc(d["lead"])) for d in arts)


def study_panel(h):
    """The 50-listing study as a picture: 50 rings, 9 filled in. Numbers come from silver-listings-2026-12-28.csv."""
    ring = '<pattern id="%s" width="30" height="30" patternUnits="userSpaceOnUse"><circle cx="15" cy="15" r="10" fill="%s" stroke="#7C5A00" stroke-width="2.5"/></pattern>'
    return (
        '<a class="study" href="aliexpress-925-silver-listings-checked.html">'
        '<svg viewBox="0 0 300 150" aria-hidden="true"><defs>%s%s</defs><path fill="url(#ro)" d="M0 0h300v150H0z"/>'
        '<path fill="url(#rf)" d="M0 0h270v30H0z"/></svg>'
        '<%s>Only 9 of 50 \u201c925 silver\u201d listings gave a certificate number</%s>'
        '<span>44 said they had a certificate. See what else we found, and what to check.</span></a>'
        % (ring % ("ro", "none"), ring % ("rf", "#7C5A00"), h, h))


def guides_home():
    by = {d["slug"]: d for d in GUIDES}
    return ('<section aria-labelledby="guides"><div class="sec-head"><h2 id="guides" class="sec">Buying guides</h2>'
            '<a class="see-all" href="guides.html">See all %d</a></div><div class="guide-home">%s%s</div></section>\n'
            % (len(GUIDES), study_panel("h3"), guide_rows([by[s] for s in HOME["guides"]])))


def page_guides():
    title, h1 = "AliExpress Buying Guides: Jewelry and Sizes | PickWise", "Buying guides"
    desc = "Plain guides to buying on AliExpress: whether the jewelry is safe, what 925 and gold plated mean, and how to read a size chart."
    items = ld({"@context": "https://schema.org", "@type": "ItemList", "name": h1, "numberOfItems": len(GUIDES),
                "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": d["h1"], "url": url(d["slug"])}
                                    for i, d in enumerate(GUIDES)]})
    out = head(title, desc, "guides", [breadcrumb_ld([("Home", BASE), (h1, url("guides"))]), items]) + header("guides", "", "guides")
    out += ('<main id="main"><div class="wrap">\n<p class="crumbs"><a href="index.html">Home</a> / Guides</p>\n<h1>%s</h1>\n'
            '<p class="lead">What listings do not tell you, in plain words. Each guide starts with the short answer.</p>\n' % h1)
    for c in CATS:
        arts = [d for d in GUIDES if d["parent"] == c["key"] and d["slug"] != "aliexpress-925-silver-listings-checked"]
        if arts:
            out += '<h2 class="sec">%s</h2>\n<div class="%s">%s%s</div>\n' % (
                esc(c["name"]), "guide-home" if c["key"] == "jewelry" else "", study_panel("h3") if c["key"] == "jewelry" else "",
                guide_rows(arts))
    return out + "</div></main>\n" + footer()


def page_home():
    picks = mix(PRODUCTS, 8)
    shown = {p["id"] for p in picks}
    cheap = sorted([p for p in PRODUCTS if float(p["price"]) < 5 and p["id"] not in shown],
                   key=lambda p: (-int(p.get("orders") or 0), float(p["price"])))[:8]
    shown |= {p["id"] for p in cheap}
    rated = sorted([p for p in PRODUCTS if float(p.get("rating") or 0) >= 4.8 and p["id"] not in shown],
                   key=lambda p: (-float(p["rating"]), -int(p.get("orders") or 0)))[:8]
    grid = "".join(card(p) for p in picks) if picks else placeholders([c["key"] for c in CATS], 8)
    trust = "".join("<li><strong>%s</strong><span>%s</span></li>" % (esc(a), esc(b)) for a, b in HOME["trust"])
    quick = " ".join('<a href="%s">%s</a>' % (href(c["slug"]), esc(c["name"])) for c in CATS)
    by = {str(p["id"]): p for p in PRODUCTS}
    flips = "".join(flip_card(by[i], n == 1) for n, i in enumerate(HOME["flip"]))
    body = (
        '<main id="main"><section class="hero" data-hero><div class="wrap">\n<div class="hero-copy">\n'
        "<h1>%s</h1>\n<p class=\"lead\">%s</p>\n%s\n<p class=\"quick\"><span>Browse:</span> %s</p>\n</div>\n"
        '<div class="flips"><div class="fan">%s</div></div>\n</div></section>\n<div class="wrap">\n%s'
        '<section aria-labelledby="new"><div class="sec-head"><h2 id="new" class="sec">New arrivals</h2>'
        '<a class="see-all" href="shop.html">See all %d</a></div><div class="grid">%s</div></section>\n'
        '<section aria-labelledby="recent" data-recent-sec hidden><div class="sec-head"><h2 id="recent" class="sec">Recently viewed</h2>'
        '<button type="button" class="see-all" data-recent-clear>Clear</button></div><div class="row" data-recent></div></section>\n'
        '<section aria-labelledby="cats"><h2 id="cats" class="sec">Shop by category</h2><div class="tiles">%s</div></section>\n'
        '%s%s'
        '<section aria-labelledby="types"><h2 id="types" class="sec">Shop by type</h2>%s</section>\n'
        '<ul class="trust">%s</ul>\n</div></main>\n'
    ) % (esc(HOME["h1"]), esc(HOME["lead"]), search_form("hero-search", "hero", "Search dresses, rings, makeup\u2026"),
         quick, flips, guides_home(), len(PRODUCTS), grid, "".join(tile(c) for c in CATS),
         home_row("Under $5", "under5", cheap, "shop.html?price=0-5&sort=sold", "See all under $5"),
         home_row("Top rated", "toprated", rated, "shop.html?sort=rated", "See all top rated"),
         types_html(), trust)
    ld_site = ld({"@context": "https://schema.org", "@type": "WebSite", "name": "PickWise", "url": BASE,
                  "inLanguage": "en", "description": HOME["desc"],
                  "potentialAction": {"@type": "SearchAction", "target": BASE + "shop.html?q={search_term_string}",
                                     "query-input": "required name=search_term_string"}})
    ld_org = ld({"@context": "https://schema.org", "@type": "Organization", "name": "PickWise", "url": BASE,
                 "logo": BASE + "og.png", "founder": {"@type": "Person", "name": "Amine Boubker"}})
    return head(HOME["title"], HOME["desc"], "index", [ld_site, ld_org], pre=True) + header(None, "home") + body + footer()


def page_listing(slug, title, desc, h1, lead, chips, key, cat_keys, n_ph, cat=None):
    grid, n = cards_for(cat_keys, n_ph)
    robots = "noindex,follow" if (n == 0 or slug == "shop") else None
    trail = [("Home", BASE)] + ([(cat["name"], url(cat["slug"]))] if cat else [("All products", url("shop"))])
    body_class = ("cat-%s" % cat["cls"]) if cat else ""
    img = next((p["image"] for p in PRODUCTS if p["category"] in cat_keys and p.get("image")), None) if cat else None
    out = head(title, desc, slug, [breadcrumb_ld(trail)], robots, img=img, pre=n > 0) + \
        header(slug, body_class, cat["key"] if cat else None)
    out += '<main id="main"><div class="wrap">\n<p class="crumbs"><a href="index.html">Home</a> / %s</p>\n' % esc(
        cat["name"] if cat else "All products")
    out += "<h1 data-h1>%s</h1>\n<p class=\"lead\" data-lead>%s</p>\n" % (esc(h1), esc(lead))
    if n and cat:
        out += type_row(cat)
    out += '<div data-shop data-real="%d">\n' % n + toolbar(None if cat else chips, key)
    out += '<div class="grid" data-grid>%s</div>\n' % (h2cards(eager(grid)) if n else grid) + empty_msgs(n > 0) + "</div>\n"
    if n and cat:
        out += '<p class="facts">%s</p>\n' % esc(facts([p for p in PRODUCTS if p["category"] in cat_keys], "finds"))
        out += guide_links(cat["key"])
    out += "</div></main>\n" + footer()
    return out


def page_info(d, study=False):
    robots = "noindex,follow" if study else None
    trail = [("Home", BASE), (d["h1"] if len(d["h1"]) < 40 else "SEO case study", url(d["slug"]))]
    extra = [breadcrumb_ld(trail)]
    if study:
        extra.append(ld({"@context": "https://schema.org", "@type": "Article", "headline": d["h1"],
                         "description": d["desc"], "inLanguage": "en", "mainEntityOfPage": url(d["slug"]),
                         "datePublished": d["published"], "dateModified": d["updated"],
                         "author": {"@type": "Person", "name": "Amine Boubker", "url": url("about")},
                         "publisher": {"@type": "Organization", "name": "PickWise", "url": BASE}}))
    out = head(d["title"], d["desc"], d["slug"], extra, robots, og="article" if study else "website")
    out += header(d["slug"], "")
    out += '<main id="main"><div class="wrap prose-page">\n<p class="crumbs"><a href="index.html">Home</a> / %s</p>\n' % esc(
        trail[1][0])
    out += "<h1>%s</h1>\n<p class=\"lead\">%s</p>\n" % (esc(d["h1"]), esc(d["lead"]))
    if study:
        out += '<p class="meta">By Amine Boubker. Started December 1, 2026. Last updated December 2, 2026.</p>\n'
    out += '<div class="prose">' + d["body"] + "</div>\n</div></main>\n" + footer()
    return out


def page_article(d):
    guide = bool(d["parent"])
    trail = [("Home", BASE)] + [("Guides", url("guides"))] * guide + [(d["crumb"], url(d["slug"]))]
    extra = [breadcrumb_ld(trail)]
    if guide:
        extra.append(ld({"@context": "https://schema.org", "@type": "Article", "headline": d["h1"],
                         "description": d["desc"], "inLanguage": "en", "mainEntityOfPage": url(d["slug"]),
                         "dateModified": d.get("updated", DATE), "author": {"@type": "Person", "name": "Amine Boubker", "url": url("about")},
                         "publisher": {"@type": "Organization", "name": "PickWise", "url": BASE}}))
    if faq_ld(d["slug"]):
        extra.append(faq_ld(d["slug"]))
    out = head(d["title"], d["desc"], d["slug"], extra, og="article") + header(d["slug"], "", "guides" if guide else None)
    out += '<main id="main"><div class="wrap prose-page">\n<p class="crumbs"><a href="index.html">Home</a> / %s%s</p>\n' % (
        '<a href="guides.html">Guides</a> / ' if guide else "", esc(d["crumb"]))
    out += "<h1>%s</h1>\n<p class=\"lead\">%s</p>\n" % (esc(d["h1"]), esc(d["lead"]))
    if d["parent"]:
        out += '<p class="meta">By <a href="about.html">Amine Boubker</a>. Updated %s. Based on listing details, not hands-on testing.</p>\n' % nice_date(d.get("updated", DATE))
        out += '<p class="note">Some links on PickWise may earn us a commission. <a href="affiliate-disclosure.html">How this works</a>.</p>\n'
    if not guide:
        return out + '<div class="prose">' + d["body"] + "</div>\n" + faq_html(d["slug"]) + "</div></main>\n" + footer()
    toc = []

    def add_id(m):
        i = re.sub(r"[^a-z0-9]+", "-", html.unescape(m.group(1)).lower()).strip("-")
        toc.append('<li><a href="#%s">%s</a></li>' % (i, m.group(1)))
        return '<h2 id="%s">%s</h2>' % (i, m.group(1))

    body = re.sub(r"<h2>(.*?)</h2>", add_id, d["body"])
    c = CAT[d["parent"]]
    picks = home_row("%s picks, each with a tip" % c["name"].split(" ")[-1 if c["key"] == "clothing" else 0], "picks",
                     best_sellers(c, 4), href(c["slug"]), "See all")
    more = [a for a in GUIDES if a["slug"] != d["slug"]]
    more.sort(key=lambda a: a["parent"] != d["parent"])
    return (out + '<div class="read"><details class="toc"><summary>On this page</summary><ul>%s</ul></details>\n'
            '<div class="prose">%s</div></div>\n' % ("".join(toc), body) + faq_html(d["slug"]) + picks +
            '<section aria-labelledby="more"><h2 id="more" class="sec">More guides</h2>%s</section>\n' % guide_rows(more) +
            "</div></main>\n" + footer())


def guide_links(cat_key):
    a = ['<a href="%s.html">%s</a>' % (d["slug"], esc(d["h1"])) for d in ARTICLES if d["parent"] == cat_key]
    return '<p class="related">Buying guide: %s</p>\n' % ", ".join(a) if a else ""


def page_404():
    return """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Page Not Found | PickWise</title>
<meta name="robots" content="noindex">
<link rel="icon" href="/PickWise/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/PickWise/styles.css">
</head>
<body>
<header class="site-header"><div class="wrap bar">
<a class="logo" href="/PickWise/" aria-label="PickWise home">@@LOGO@@<span>PickWise</span></a>
</div></header>
<main id="main"><div class="wrap prose-page">
<h1>Page not found</h1>
<p class="lead">That address does not exist on PickWise. It may have moved or been removed.</p>
<p><a class="btn" href="/PickWise/">Go to the home page</a></p>
<ul class="plain">
<li><a href="/PickWise/beauty-health.html">Beauty &amp; Health</a></li>
<li><a href="/PickWise/jewelry-accessories.html">Jewelry &amp; Accessories</a></li>
<li><a href="/PickWise/womens-clothing.html">Women's Clothing</a></li>
<li><a href="/PickWise/guides.html">Buying guides</a></li>
</ul>
</div></main>
</body>
</html>
""".replace("@@LOGO@@", LOGO_SVG)


def search_index():
    t = [{"l": c["name"], "h": href(c["slug"]), "i": "Category"} for c in CATS]
    for c in CATS:
        for v, l in c["subs"]:
            n = len(sub_items(c["key"], v))
            if n:
                t.append({"l": l, "h": v + ".html", "i": "%d in %s" % (n, c["name"])})
    t += [{"l": d["crumb"], "h": d["slug"] + ".html", "i": "Guide"} for d in GUIDES]
    t.append({"l": "Saved items", "h": "shop.html?saved=1", "i": "Your wishlist"})
    p = [{"id": str(x["id"]), "n": x["name"], "s": SUBLABEL.get(x["sub"], ""), "c": CAT[x["category"]]["name"],
          "h": "%s.html?p=%s" % (x["sub"], x["id"]), "im": x.get("image", ""), "pr": round(float(x["price"]), 2),
          "r": x.get("rating", 0), "o": int(x.get("orders") or 0)} for x in PRODUCTS]
    return json.dumps({"t": t, "p": p}, ensure_ascii=False, separators=(",", ":"))


def lastmod(slug):
    """Date the page's own content (title + <main>) last changed. Menu, footer and ?v= changes do not count."""
    f = slug + ".html"

    def core(h):
        return re.sub(r"\?v=\w+", "", "".join(re.findall(r"<title>.*?</title>|<main.*?</main>", h.replace("\r\n", "\n"), re.S)))

    def git(*a):
        return subprocess.run(["git", *a], cwd=ROOT, capture_output=True, encoding="utf-8", errors="replace").stdout

    try:
        with open(os.path.join(ROOT, f), encoding="utf-8") as fh:
            now = core(fh.read())
        day = datetime.date.today().isoformat()
        for line in git("log", "--format=%H %cs", "--", f).splitlines():
            sha, d = line.split()
            if core(git("show", "%s:%s" % (sha, f))) != now:
                break
            day = d
        return day
    except OSError:
        return DATE


def llms_txt():
    lines = ["# PickWise", "",
             "> PickWise is a small affiliate site by Amine Boubker with women's beauty, jewelry and clothing picks from AliExpress, "
             "plus plain buying guides. Prices are list prices in USD when last checked. Products are chosen from listing details, "
             "reviews and seller records, not hands-on testing. Some links are affiliate links.", "",
             "## Buying guides"]
    lines += ["- [%s](%s): %s" % (d["h1"], url(d["slug"]), d["desc"]) for d in ARTICLES if d["parent"]]
    lines += ["", "## Categories"]
    for c in CATS:
        lines.append("- [%s](%s)" % (c["name"], url(c["slug"])))
        lines += ["  - [%s](%s)" % (l, url(v)) for v, l in c["subs"] if len(sub_items(c["key"], v)) >= 2]
    lines += ["", "## About", "- [How we pick](%s)" % url("how-we-pick"), "- [About](%s)" % url("about"),
              "- [Affiliate disclosure](%s)" % url("affiliate-disclosure"), "- [Contact](%s)" % url("contact"), ""]
    return "\n".join(lines)


def sitemap():
    subs = [v for c in CATS for v, _l in c["subs"] if len(sub_items(c["key"], v)) >= 2]
    slugs = ["index", "guides"] + [c["slug"] for c in CATS if any(p["category"] == c["key"] for p in PRODUCTS)] + subs + \
            [d["slug"] for d in INFO] + [d["slug"] for d in ARTICLES]
    body = "".join("<url><loc>%s</loc><lastmod>%s</lastmod></url>\n" % (url(s), lastmod(s)) for s in slugs)
    return ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
            + body + "</urlset>\n")


def write(name, text):
    with open(os.path.join(ROOT, name), "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    write("index.html", page_home())
    write("guides.html", page_guides())
    for c in CATS:
        write(c["slug"] + ".html", page_listing(c["slug"], c["title"], c["desc"], c["name"], c["lead"],
                                                list(c["subs"]), "sub", [c["key"]], 8, c))
    for c in CATS:
        for v, l in c["subs"]:
            if sub_items(c["key"], v):
                write(v + ".html", page_sub(c, v, l))
    write("shop.html", page_listing("shop", SHOP["title"], SHOP["desc"], SHOP["h1"], SHOP["lead"],
                                    [(c["key"], c["name"]) for c in CATS], "cat", [c["key"] for c in CATS], 12))
    for d in INFO:
        write(d["slug"] + ".html", page_info(d))
    for d in ARTICLES:
        write(d["slug"] + ".html", page_article(d))
    write("404.html", page_404())
    write("favicon.svg", '<?xml version="1.0" encoding="UTF-8"?>\n' + FAVICON + "\n")
    write("llms.txt", llms_txt())
    write("sitemap.xml", sitemap())
    write("sitemap.txt", "".join(m + "\n" for m in re.findall(r"<loc>([^<]+)</loc>", sitemap())))
    write("search-index.json", search_index())
    write("robots.txt", "User-agent: *\nAllow: /\n\nSitemap: %ssitemap.xml\n" % BASE)
    print("built shop: %d products" % len(PRODUCTS))
