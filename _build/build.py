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
HEART = ('<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 21s-7.5-4.6-9.6-9.2C.9 8.4 2.7 5 6 5c2 0 3.4 1 '
         '4 2.2h4C14.600 6 16 5 18 5c3.300 0 5.100 3.400 3.600 6.800C19.500 16.400 12 21 12 21z"/></svg>')


def load_products():
    path = os.path.join(HERE, "products.json")
    with open(path, encoding="utf-8") as f:
        items = json.load(f)
    items.sort(key=lambda p: p.get("added", ""), reverse=True)
    return items


PRODUCTS = load_products()


def url(slug):
    return BASE if slug == "index" else BASE + slug + ".html"


def href(slug):
    return "index.html" if slug == "index" else slug + ".html"


def ld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False) + "</script>"


def orders_txt(n):
    return ("%.1fk" % (n / 1000)).replace(".0k", "k") if n >= 1000 else str(n)


# ------------------------------------------------------------------ cards
def card(p):
    c = CAT[p["category"]]
    price = float(p["price"])
    old = float(p["old_price"]) if p.get("old_price") else 0
    badge = ""
    if old > price:
        badge = '<span class="badge">-%d%%</span>' % round((old - price) / old * 100)
    if p.get("image"):
        img = ('<img src="%s" alt="%s" width="600" height="600" loading="lazy" referrerpolicy="no-referrer">'
               % (esc(p["image"], True), esc(p["name"], True)))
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
    return (
        '<article class="card cat-%s" data-id="%s" data-cat="%s" data-sub="%s" data-name="%s" data-price="%.2f" '
        'data-rating="%s" data-added="%s">'
        '<div class="media"><a %s aria-label="%s on AliExpress">%s</a>%s'
        '<button class="heart" type="button" aria-pressed="false" aria-label="Save %s" data-save="%s">%s</button></div>'
        '<div class="body"><h3><a %s>%s</a></h3>%s<p class="price">%s</p>%s</div></article>'
    ) % (c["cls"], esc(str(p["id"]), True), p["category"], p["sub"], esc(p["name"].lower(), True), price,
         p.get("rating", 0), p.get("added", ""), link, esc(p["name"], True), img, badge,
         esc(p["name"], True), esc(str(p["id"]), True), HEART, link, esc(p["name"]), rate, price_html, tip)


def placeholder(cat_key, sub_label):
    c = CAT[cat_key]
    return ('<article class="card ph cat-%s" aria-hidden="true" data-ph data-cat="%s" data-sub="">'
            '<div class="media"><span class="noimg">&#9825;</span></div>'
            '<div class="body"><h3>%s</h3><p class="tip">Coming soon</p></div></article>'
            % (c["cls"], cat_key, esc(sub_label)))


def placeholders(cat_keys, n):
    out = []
    i = 0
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


# ------------------------------------------------------------------ page parts
def head(title, desc, slug, extra_ld=(), robots=None, og="website"):
    cu = url(slug)
    r = '<meta name="robots" content="%s">\n' % robots if robots else ""
    return (
        '<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width,initial-scale=1">\n'
        "<title>%s</title>\n<meta name=\"description\" content=\"%s\">\n%s"
        '<link rel="canonical" href="%s">\n'
        '<meta property="og:type" content="%s">\n<meta property="og:site_name" content="PickWise">\n'
        '<meta property="og:title" content="%s">\n<meta property="og:description" content="%s">\n'
        '<meta property="og:url" content="%s">\n<meta name="twitter:card" content="summary">\n'
        '<link rel="stylesheet" href="styles.css">\n%s</head>\n'
    ) % (esc(title), esc(desc, True), r, cu, og, esc(title, True), esc(desc, True), cu,
         "".join(x + "\n" for x in extra_ld))


def header(current, body_class):
    nav = [("shop", "All products")] + [(c["slug"], c["name"]) for c in CATS]
    links = "".join('<a href="%s"%s>%s</a>' % (href(s), ' aria-current="page"' if s == current else "", esc(n))
                    for s, n in nav)
    return (
        '<body class="%s">\n<a class="skip" href="#main">Skip to content</a>\n'
        '<header class="site-header"><div class="wrap bar">\n'
        '<a class="logo" href="index.html"><span class="chips" aria-hidden="true"><i></i><i></i><i></i></span>PickWise</a>\n'
        '<form class="hsearch" action="shop.html" role="search"><label class="sr" for="q-h">Search products</label>'
        '<input id="q-h" name="q" type="search" placeholder="Search products" autocomplete="off">'
        '<button type="submit">Search</button></form>\n'
        '<a class="saved" href="shop.html?saved=1" aria-label="Saved items">%s<span data-saved-count>0</span></a>\n'
        '<button class="menu-btn" type="button" aria-expanded="false" aria-controls="nav">Menu</button>\n'
        '<nav id="nav" class="nav" aria-label="Main">%s</nav>\n</div></header>\n'
    ) % (body_class, HEART, links)


FOOTER = """<footer class="site-footer"><div class="wrap">
<p>&copy; 2026 PickWise. Some links may earn us a commission. <a href="affiliate-disclosure.html">Affiliate disclosure</a>.</p>
<p>PickWise is independent and not affiliated with AliExpress. Checkout, delivery and returns happen on AliExpress.</p>
<p><a href="about.html">About</a> &middot; <a href="contact.html">Contact</a> &middot; <a href="seo-case-study.html">SEO case study</a> &middot; <a href="sitemap.xml">Sitemap</a></p>
</div></footer>
<script src="script.js" defer></script>
</body>
</html>
"""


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
    msg = "No products match. Try clearing the filters." if has_products else "New arrivals are on the way."
    return '<p class="empty" data-empty hidden>%s</p>\n' % msg


# ------------------------------------------------------------------ pages
def page_home():
    row, n = cards_for([c["key"] for c in CATS], 8)
    if n:
        row = "".join(card(p) for p in PRODUCTS[:8])
    tiles = "".join(
        '<a class="tile3d t-%s" href="%s"><span class="tile-in"><strong>%s</strong><span>%s</span>'
        '<em>Shop %s</em></span></a>' % (c["cls"], href(c["slug"]), esc(c["name"]), esc(c["blurb"]), esc(c["name"].split(" ")[0].lower()))
        for c in CATS)
    trust = "".join("<li><strong>%s</strong><span>%s</span></li>" % (esc(a), esc(b)) for a, b in HOME["trust"])
    quick = "".join('<a href="%s">%s</a>' % (href(c["slug"]), esc(c["name"])) for c in CATS)
    body = (
        '<main id="main"><div class="wrap">\n<section class="hero" data-hero>\n<div class="hero-copy">\n'
        "<h1>%s</h1>\n<p class=\"lead\">%s</p>\n"
        '<form class="hero-search" action="shop.html" role="search"><label class="sr" for="q-hero">Search products</label>'
        '<input id="q-hero" name="q" type="search" placeholder="Search dresses, rings, makeup..." autocomplete="off">'
        '<button type="submit">Search</button></form>\n<p class="quick">Browse: %s</p>\n</div>\n'
        '<div class="scene" aria-hidden="true">'
        '<div class="f f1"><b></b><i></i><i></i></div><div class="f f2"><b></b><i></i><i></i></div>'
        '<div class="f f3"><b></b><i></i><i></i></div></div>\n</section>\n'
        '<section aria-labelledby="cats"><h2 id="cats" class="sec">Shop by category</h2><div class="tiles">%s</div></section>\n'
        '<section aria-labelledby="new"><h2 id="new" class="sec">New arrivals</h2><div class="row">%s</div></section>\n'
        '<ul class="trust">%s</ul>\n</div></main>\n'
    ) % (esc(HOME["h1"]), esc(HOME["lead"]), quick, tiles, row, trust)
    ld_site = ld({"@context": "https://schema.org", "@type": "WebSite", "name": "PickWise", "url": BASE,
                  "inLanguage": "en", "description": HOME["desc"],
                  "potentialAction": {"@type": "SearchAction", "target": BASE + "shop.html?q={search_term_string}",
                                     "query-input": "required name=search_term_string"}})
    return head(HOME["title"], HOME["desc"], "index", [ld_site]) + header(None, "home") + body + FOOTER


def page_listing(slug, title, desc, h1, lead, chips, key, cat_keys, n_ph, cat=None):
    grid, n = cards_for(cat_keys, n_ph)
    robots = "noindex,follow" if (n == 0 or slug == "shop") else None
    trail = [("Home", BASE)] + ([(cat["name"], url(cat["slug"]))] if cat else [("All products", url("shop"))])
    body_class = ("cat-%s" % cat["cls"]) if cat else ""
    cls = ' data-shop' if True else ""
    out = head(title, desc, slug, [breadcrumb_ld(trail)], robots) + header(slug, body_class)
    out += '<main id="main"><div class="wrap">\n<p class="crumbs"><a href="index.html">Home</a> / %s</p>\n' % esc(
        cat["name"] if cat else "All products")
    out += "<h1>%s</h1>\n<p class=\"lead\">%s</p>\n" % (esc(h1), esc(lead))
    out += '<div data-shop data-real="%d">\n' % n + toolbar(chips, key)
    out += '<div class="grid" data-grid>%s</div>\n' % grid + empty_msgs(n > 0) + "</div>\n"
    out += "</div></main>\n" + FOOTER
    return out


def page_info(d, study=False):
    trail = [("Home", BASE), (d["h1"] if len(d["h1"]) < 40 else "SEO case study", url(d["slug"]))]
    extra = [breadcrumb_ld(trail)]
    if study:
        extra.append(ld({"@context": "https://schema.org", "@type": "Article", "headline": d["h1"],
                         "description": d["desc"], "inLanguage": "en", "mainEntityOfPage": url(d["slug"]),
                         "datePublished": d["published"], "dateModified": d["updated"],
                         "author": {"@type": "Person", "name": "Amine Boubker"},
                         "publisher": {"@type": "Organization", "name": "PickWise", "url": BASE}}))
    out = head(d["title"], d["desc"], d["slug"], extra, og="article" if study else "website")
    out += header(d["slug"], "")
    out += '<main id="main"><div class="wrap prose-page">\n<p class="crumbs"><a href="index.html">Home</a> / %s</p>\n' % esc(
        trail[1][0])
    out += "<h1>%s</h1>\n<p class=\"lead\">%s</p>\n" % (esc(d["h1"]), esc(d["lead"]))
    if study:
        out += '<p class="meta">By Amine Boubker. Started December 1, 2026. Last updated December 2, 2026.</p>\n'
    out += '<div class="prose">' + d["body"] + "</div>\n</div></main>\n" + FOOTER
    return out


def page_404():
    return """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Page Not Found | PickWise</title>
<meta name="robots" content="noindex">
<link rel="stylesheet" href="/PickWise/styles.css">
</head>
<body>
<header class="site-header"><div class="wrap bar">
<a class="logo" href="/PickWise/"><span class="chips" aria-hidden="true"><i></i><i></i><i></i></span>PickWise</a>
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
"""


def sitemap():
    slugs = ["index"] + [c["slug"] for c in CATS if any(p["category"] == c["key"] for p in PRODUCTS)] + \
            [d["slug"] for d in INFO] + [CASE_STUDY["slug"]]
    body = "".join("<url><loc>%s</loc><lastmod>%s</lastmod></url>\n" % (url(s), DATE) for s in slugs)
    return ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
            + body + "</urlset>\n")


def write(name, text):
    with open(os.path.join(ROOT, name), "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    write("index.html", page_home())
    for c in CATS:
        chips = [(v, l) for v, l in c["subs"]]
        write(c["slug"] + ".html", page_listing(c["slug"], c["title"], c["desc"], c["name"], c["lead"],
                                                chips, "sub", [c["key"]], 8, c))
    write("shop.html", page_listing("shop", SHOP["title"], SHOP["desc"], SHOP["h1"], SHOP["lead"],
                                    [(c["key"], c["name"]) for c in CATS], "cat", [c["key"] for c in CATS], 12))
    for d in INFO:
        write(d["slug"] + ".html", page_info(d))
    write("seo-case-study.html", page_info(CASE_STUDY, True))
    write("404.html", page_404())
    write("sitemap.xml", sitemap())
    write("robots.txt", "User-agent: *\nAllow: /\n\nSitemap: %ssitemap.xml\n" % BASE)
    print("built shop: %d products" % len(PRODUCTS))
