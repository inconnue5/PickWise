# build.py - generates the PickWise shop from content.py and products.json.
# Run from the repo root:  python _build/build.py
import html, json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content import SITE, BASE, DATE, CATS, HOME, SHOP, INFO, CASE_STUDY

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
REL = "sponsored nofollow noopener noreferrer"
esc = html.escape
CAT = {c["key"]: c for c in CATS}
HEART_D = ("M12 21s-7.5-4.6-9.6-9.2C.9 8.4 2.7 5 6 5c2 0 3.4 1 4 2.2h4C14.6 6 16 5 18 5c3.3 0 5.1 3.4 3.6 6.8"
           "C19.5 16.4 12 21 12 21z")
HEART = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="%s"/></svg>' % HEART_D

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


def asset_ver():
    import hashlib
    h = hashlib.md5()
    for n in ("styles.css", "script.js"):
        with open(os.path.join(ROOT, n), "rb") as f:
            h.update(f.read())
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
def small_img(u):
    """AliExpress CDN serves a 480px WebP/AVIF copy when the size suffix is added (about 13KB instead of 275KB)."""
    if "aliexpress-media.com" in u or "alicdn.com" in u:
        for ext in (".jpg", ".png", ".jpeg"):
            if u.lower().endswith(ext):
                return u + "_480x480" + ext + "_.webp"
    return u


def card(p):
    c = CAT[p["category"]]
    price = float(p["price"])
    old = float(p["old_price"]) if p.get("old_price") else 0
    badge = ""
    if old > price:
        badge = '<span class="badge">-%d%%</span>' % round((old - price) / old * 100)
    if p.get("image"):
        img = ('<img src="%s" alt="%s" width="480" height="480" loading="lazy" referrerpolicy="no-referrer">'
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
        'data-rating="%s" data-added="%s">'
        '<div class="media"><a %s aria-label="%s on AliExpress">%s</a>%s'
        '<button class="heart" type="button" aria-pressed="false" aria-label="Save %s" data-save="%s">%s</button>'
        '<button class="qv" type="button" data-qv aria-label="Quick view: %s">Quick view</button></div>'
        '<div class="body"><h3><a %s>%s</a></h3>%s<p class="price">%s</p>%s</div></article>'
    ) % (c["cls"], esc(str(p["id"]), True), p["category"], p["sub"], esc(p["name"].lower(), True), price,
         p.get("rating", 0), p.get("added", ""), link, n, img, badge,
         n, esc(str(p["id"]), True), HEART, n, link, esc(p["name"]), rate, price_html, tip)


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


def h2cards(grid):
    return grid.replace("<h3>", "<h2>").replace("</h3>", "</h2>")


def eager(grid):
    """First two product images load right away (helps the largest paint); the rest stay lazy."""
    return grid.replace(' loading="lazy"', ' fetchpriority="high"', 1).replace(' loading="lazy"', ' fetchpriority="high"', 1) \
        if grid.count(' loading="lazy"') > 2 else grid


def page_sub(cat, sub_key, label):
    items = sub_items(cat["key"], sub_key)
    noun = ("women's " + label.lower())
    title = "Women's %s: %d Pick%s | PickWise" % (label, len(items), "" if len(items) == 1 else "s")
    desc = facts(items, noun)[:158]
    if len(facts(items, noun)) > 158:
        desc = facts(items, noun)[:155].rsplit(" ", 1)[0] + "..."
    robots = None if len(items) >= 2 else "noindex,follow"
    trail = [("Home", BASE), (cat["name"], url(cat["slug"])), (label, BASE + sub_key + ".html")]
    out = head(title, desc, sub_key, [breadcrumb_ld(trail)], robots) + header(cat["slug"], "cat-%s" % cat["cls"])
    out += ('<main id="main"><div class="wrap">\n<p class="crumbs"><a href="index.html">Home</a> / '
            '<a href="%s">%s</a> / %s</p>\n' % (href(cat["slug"]), esc(cat["name"]), esc(label)))
    out += "<h1>Women's %s</h1>\n<p class=\"lead\">%s</p>\n" % (esc(label), esc(facts(items, noun)))
    out += sub_links(cat, sub_key)
    out += '<div class="grid">%s</div>\n' % h2cards(eager("".join(card(p) for p in items)))
    out += ('<p class="more"><a href="%s">Back to all %s</a></p>\n' % (href(cat["slug"]), esc(cat["name"].lower())))
    out += "</div></main>\n" + footer()
    return out


# ------------------------------------------------------------------ page parts
def head(title, desc, slug, extra_ld=(), robots=None, og="website"):
    cu = url(slug)
    r = '<meta name="robots" content="%s">\n' % robots if robots else ""
    return (
        '<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width,initial-scale=1">\n<meta name="msvalidate.01" content="B39FB86EE3E1B5398765DF6664D5F06F">\n'
        '<meta name="theme-color" content="#FFFDFB">\n'
        "<title>%s</title>\n<meta name=\"description\" content=\"%s\">\n%s"
        '<link rel="canonical" href="%s">\n'
        '<meta property="og:type" content="%s">\n<meta property="og:site_name" content="PickWise">\n'
        '<meta property="og:title" content="%s">\n<meta property="og:description" content="%s">\n'
        '<meta property="og:url" content="%s">\n<meta property="og:image" content="%s">\n<meta name="twitter:card" content="summary_large_image">\n'
        '<link rel="icon" href="favicon.svg" type="image/svg+xml">\n'
        '<link rel="stylesheet" href="styles.css?v=%s">\n%s</head>\n'
    ) % (esc(title), esc(desc, True), r, cu, og, esc(title, True), esc(desc, True), cu, BASE + "og.png", VER,
         "".join(x + "\n" for x in extra_ld))


def search_form(cls, uid, placeholder_text):
    return (
        '<form class="%s" action="shop.html" role="search" data-suggest>'
        '<label class="sr" for="q-%s">Search products</label>'
        '<input id="q-%s" name="q" type="search" placeholder="%s" autocomplete="off" role="combobox" '
        'aria-autocomplete="list" aria-expanded="false" aria-controls="sl-%s">'
        '<button type="submit">Search</button>'
        '<ul class="sugg" id="sl-%s" role="listbox" aria-label="Suggestions" hidden></ul></form>'
    ) % (cls, uid, uid, esc(placeholder_text, True), uid, uid)


def header(current, body_class):
    nav = [("shop", "All products")] + [(c["slug"], c["name"]) for c in CATS]
    links = "".join('<a href="%s"%s>%s</a>' % (href(s), ' aria-current="page"' if s == current else "", esc(n))
                    for s, n in nav)
    return (
        '<body class="%s">\n<a class="skip" href="#main">Skip to content</a>\n'
        '<header class="site-header"><div class="wrap bar">\n'
        '<a class="logo" href="index.html" aria-label="PickWise home">%s<span>PickWise</span></a>\n'
        '%s\n'
        '<a class="saved" href="shop.html?saved=1">%s<span class="sr">Saved items:</span> <span data-saved-count>0</span></a>\n'
        '<button class="menu-btn" type="button" aria-expanded="false" aria-controls="nav">Menu</button>\n'
        '<nav id="nav" class="nav" aria-label="Main">%s</nav>\n</div></header>\n'
    ) % (body_class, LOGO_SVG, search_form("hsearch", "h", "Search products"), HEART, links)


def footer():
    return (
        '<footer class="site-footer"><div class="wrap">\n'
        '<p>&copy; 2026 PickWise. Some links may earn us a commission. <a href="affiliate-disclosure.html">Affiliate disclosure</a>.</p>\n'
        '<p>PickWise is independent and not affiliated with AliExpress. Checkout, delivery and returns happen on AliExpress.</p>\n'
        '<p><a href="about.html">About</a> &middot; <a href="contact.html">Contact</a> &middot; '
        '<a href="seo-case-study.html">SEO case study</a> &middot; <a href="sitemap.xml">Sitemap</a></p>\n</div></footer>\n'
        '<dialog class="qv-dialog" id="qv" aria-labelledby="qv-title">'
        '<form method="dialog"><button class="qv-close" aria-label="Close quick view">&times;</button></form>'
        '<div class="qv-grid"><div class="qv-media" data-qv-media></div><div class="qv-body">'
        '<h2 id="qv-title" data-qv-title></h2><p class="rate" data-qv-rate></p><p class="price" data-qv-price></p>'
        '<p class="tip" data-qv-tip></p>'
        '<p><a class="btn" data-qv-link href="https://www.aliexpress.com/" target="_blank" rel="%s">View on AliExpress</a></p>'
        '<p class="hint">Opens AliExpress in a new tab. Some links may earn us a commission.</p>'
        '</div></div></dialog>\n'
        '<script type="application/json" id="suggest-data">%s</script>\n'
        '<script src="script.js?v=%s" defer></script>\n</body>\n</html>\n'
    ) % (REL, json.dumps(SUGG, ensure_ascii=False).replace("</", "<\\/"), VER)


def breadcrumb_ld(trail):
    return ld({"@context": "https://schema.org", "@type": "BreadcrumbList",
               "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": u}
                                   for i, (n, u) in enumerate(trail)]})


def toolbar(chips, key):
    chip_html = '<button type="button" class="chip" data-chip="" aria-pressed="true">All</button>' + "".join(
        '<button type="button" class="chip" data-chip="%s" aria-pressed="false">%s</button>' % (v, esc(l))
        for v, l in chips)
    return (
        '<div class="toolbar" data-key="%s">\n<div class="chips-row" role="group" aria-label="Filter">%s</div>\n'
        '<div class="tools"><label>Sort <select data-sort>'
        '<option value="new">Newest</option><option value="low">Price: low to high</option>'
        '<option value="high">Price: high to low</option><option value="rated">Top rated</option></select></label>'
        '<label>Min $ <input type="number" min="0" step="1" inputmode="decimal" data-min></label>'
        '<label>Max $ <input type="number" min="0" step="1" inputmode="decimal" data-max></label>'
        '<button type="button" class="clear" data-clear>Clear</button></div>\n'
        '<p class="count" data-count aria-live="polite"></p>\n</div>\n'
    ) % (key, chip_html)


def empty_msgs(has_products):
    msg = "No products match. Try clearing the filters." if has_products else \
        "New arrivals are on the way. Save this page and check back soon."
    return '<p class="empty" data-empty hidden>%s</p>\n' % msg


# ------------------------------------------------------------------ pages
def types_html():
    out = []
    for c in CATS:
        for v, l in c["subs"]:
            n = len(sub_items(c["key"], v))
            if n >= 2:
                out.append('<li><a href="%s.html">%s (%d)</a></li>' % (v, esc(l), n))
    return '<ul class="subnav">%s</ul>' % "".join(out)


def page_home():
    row, n = cards_for([c["key"] for c in CATS], 8)
    if n:
        row = "".join(card(p) for p in PRODUCTS[:8])
    tiles = "".join(
        '<a class="tile3d t-%s" href="%s"><span class="tile-in"><strong>%s</strong><span>%s</span>'
        '<em>Shop %s</em></span></a>' % (c["cls"], href(c["slug"]), esc(c["name"]), esc(c["blurb"]),
                                         esc(c["name"].split(" ")[0].lower()))
        for c in CATS)
    trust = "".join("<li><strong>%s</strong><span>%s</span></li>" % (esc(a), esc(b)) for a, b in HOME["trust"])
    quick = "".join('<a href="%s">%s</a>' % (href(c["slug"]), esc(c["name"])) for c in CATS)
    cube = ('<div class="cube-wrap"><div class="cube">'
            '<i class="a">Beauty</i><i class="b">Jewelry</i><i class="c">Clothing</i>'
            '<i class="d">Picked</i><i class="e"></i><i class="f"></i></div></div>')
    body = (
        '<main id="main"><div class="wrap">\n<section class="hero" data-hero>\n<div class="hero-copy">\n'
        "<h1>%s</h1>\n<p class=\"lead\">%s</p>\n%s\n<p class=\"quick\">Browse: %s</p>\n</div>\n"
        '<div class="scene" aria-hidden="true">%s</div>\n</section>\n'
        '<section aria-labelledby="cats"><h2 id="cats" class="sec">Shop by category</h2><div class="tiles">%s</div></section>\n'
        '<section aria-labelledby="types"><h2 id="types" class="sec">Shop by type</h2>%s</section>\n'
        '<section aria-labelledby="new"><h2 id="new" class="sec">New arrivals</h2><div class="row">%s</div></section>\n'
        '<ul class="trust">%s</ul>\n</div></main>\n'
    ) % (esc(HOME["h1"]), esc(HOME["lead"]), search_form("hero-search", "hero", "Search dresses, rings, makeup..."),
         quick, cube, tiles, types_html(), row, trust)
    ld_site = ld({"@context": "https://schema.org", "@type": "WebSite", "name": "PickWise", "url": BASE,
                  "inLanguage": "en", "description": HOME["desc"],
                  "potentialAction": {"@type": "SearchAction", "target": BASE + "shop.html?q={search_term_string}",
                                     "query-input": "required name=search_term_string"}})
    return head(HOME["title"], HOME["desc"], "index", [ld_site]) + header(None, "home") + body + footer()


def page_listing(slug, title, desc, h1, lead, chips, key, cat_keys, n_ph, cat=None):
    grid, n = cards_for(cat_keys, n_ph)
    robots = "noindex,follow" if (n == 0 or slug == "shop") else None
    trail = [("Home", BASE)] + ([(cat["name"], url(cat["slug"]))] if cat else [("All products", url("shop"))])
    body_class = ("cat-%s" % cat["cls"]) if cat else ""
    out = head(title, desc, slug, [breadcrumb_ld(trail)], robots) + header(slug, body_class)
    out += '<main id="main"><div class="wrap">\n<p class="crumbs"><a href="index.html">Home</a> / %s</p>\n' % esc(
        cat["name"] if cat else "All products")
    out += "<h1>%s</h1>\n<p class=\"lead\">%s</p>\n" % (esc(h1), esc(lead))
    if n and cat:
        out += '<p class="facts">%s</p>\n' % esc(facts([p for p in PRODUCTS if p["category"] in cat_keys], "finds"))
        out += sub_links(cat)
    out += '<div data-shop data-real="%d">\n' % n + toolbar(chips, key)
    out += '<div class="grid" data-grid>%s</div>\n' % (h2cards(eager(grid)) if n else grid) + empty_msgs(n > 0) + "</div>\n"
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
                         "author": {"@type": "Person", "name": "Amine Boubker"},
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
</ul>
</div></main>
</body>
</html>
""".replace("@@LOGO@@", LOGO_SVG)


def sitemap():
    subs = [v for c in CATS for v, _l in c["subs"] if len(sub_items(c["key"], v)) >= 2]
    slugs = ["index"] + [c["slug"] for c in CATS if any(p["category"] == c["key"] for p in PRODUCTS)] + subs + \
            [d["slug"] for d in INFO]
    body = "".join("<url><loc>%s</loc><lastmod>%s</lastmod></url>\n" % (url(s), DATE) for s in slugs)
    return ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
            + body + "</urlset>\n")


def write(name, text):
    with open(os.path.join(ROOT, name), "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    write("index.html", page_home())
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
    write("seo-case-study.html", page_info(CASE_STUDY, True))
    write("404.html", page_404())
    write("favicon.svg", '<?xml version="1.0" encoding="UTF-8"?>\n' + FAVICON + "\n")
    write("sitemap.xml", sitemap())
    write("robots.txt", "User-agent: *\nAllow: /\n\nSitemap: %ssitemap.xml\n" % BASE)
    print("built shop: %d products" % len(PRODUCTS))
