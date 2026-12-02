# build.py - generates the PickWise static pages from content.py.
# Run from the repo root:  python _build/build.py
import html, json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content import PAGES, NAV

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "https://inconnue5.github.io/PickWise/"
DATE = "2026-12-02"
BY = {p["slug"]: p for p in PAGES}
REL = "sponsored nofollow noopener noreferrer"
esc = html.escape


def url(slug):
    return BASE if slug == "index" else BASE + slug + ".html"


def href(slug):
    return "index.html" if slug == "index" else slug + ".html"


def ld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False) + "</script>"


def header(p):
    cur = p["slug"]
    parent = p.get("parent")
    links = []
    for slug, label in NAV:
        c = ' aria-current="page"' if slug in (cur, parent) else ""
        links.append('<a href="%s"%s>%s</a>' % (href(slug), c, esc(label)))
    return (
        '<a class="skip" href="#main">Skip to content</a>\n'
        '<header class="site-header"><div class="wrap bar">\n'
        '<a class="logo" href="index.html"><span class="chips" aria-hidden="true"><i></i><i></i><i></i></span>PickWise</a>\n'
        '<button class="menu-btn" type="button" aria-expanded="false" aria-controls="nav">Menu</button>\n'
        '<nav id="nav" class="nav" aria-label="Main">' + "".join(links) + "</nav>\n"
        "</div></header>\n"
    )


FOOTER = """<footer class="site-footer"><div class="wrap">
<p>&copy; 2026 PickWise. Independent buying guides.</p>
<p>Some links on PickWise may be affiliate links. We may earn a commission if you buy through them, at no extra cost to you. PickWise is independent and is not affiliated with AliExpress.</p>
<p><a href="about.html">About</a> &middot; <a href="contact.html">Contact</a> &middot; <a href="how-we-pick.html">How we pick</a> &middot; <a href="affiliate-disclosure.html">Affiliate disclosure</a> &middot; <a href="guides.html">All guides</a> &middot; <a href="seo-case-study.html">SEO case study</a> &middot; <a href="sitemap.xml">Sitemap</a></p>
</div></footer>
<script src="script.js" defer></script>
</body>
</html>
"""

NOTE = ('<p class="note"><strong>Disclosure:</strong> some links on PickWise may be affiliate links. '
        'If you buy through one, we may earn a commission at no extra cost to you. '
        '<a href="affiliate-disclosure.html">How this works</a>.</p>\n')


def crumbs(p):
    if p["slug"] == "index":
        return ""
    items = [("Home", "index.html")]
    if p.get("parent"):
        items.append((BY[p["parent"]]["h1"].split(":")[0] if False else dict(NAV).get(p["parent"], BY[p["parent"]]["h1"]), href(p["parent"])))
    out = "".join('<a href="%s">%s</a> / ' % (h, esc(t)) for t, h in items)
    return '<p class="crumbs">%s%s</p>\n' % (out, esc(p["h1"] if len(p["h1"]) < 48 else p["h1"][:45].rsplit(" ", 1)[0] + "..."))


def head(p, extra_ld):
    t = p["title"]
    d = p["desc"]
    cu = url(p["slug"])
    return (
        '<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width,initial-scale=1">\n'
        "<title>%s</title>\n"
        '<meta name="description" content="%s">\n'
        '<link rel="canonical" href="%s">\n'
        '<meta property="og:type" content="%s">\n'
        '<meta property="og:site_name" content="PickWise">\n'
        '<meta property="og:title" content="%s">\n'
        '<meta property="og:description" content="%s">\n'
        '<meta property="og:url" content="%s">\n'
        '<meta name="twitter:card" content="summary">\n'
        '<meta name="twitter:title" content="%s">\n'
        '<meta name="twitter:description" content="%s">\n'
        '<link rel="stylesheet" href="styles.css">\n%s</head>\n'
    ) % (esc(t), esc(d, True), cu, "article" if p["kind"] in ("guide", "study") else "website",
         esc(t, True), esc(d, True), cu, esc(t, True), esc(d, True),
         "".join(x + "\n" for x in extra_ld))


def breadcrumb_ld(p):
    items = [("Home", BASE)]
    if p.get("parent"):
        items.append((dict(NAV).get(p["parent"], BY[p["parent"]]["h1"]), url(p["parent"])))
    items.append((p["h1"], url(p["slug"])))
    return {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": u}
                                for i, (n, u) in enumerate(items)]}


def checklist(p):
    items = "".join(
        '<li><label><input type="checkbox"><span>%s</span></label></li>' % esc(c) for c in p["checks"])
    n = len(p["checks"])
    return (
        '<section class="check" data-check aria-labelledby="chk">\n<h2 id="chk">%s</h2>\n'
        '<p class="check-count"><progress max="%d" value="0" aria-label="Checks completed"></progress>'
        '<span data-done aria-live="polite">0 of %d checked</span></p>\n<ul>%s</ul>\n'
        '<p class="check-done" hidden>All checks done. You are ready to order.</p>\n</section>\n'
    ) % (esc(p["checks_title"]), n, n, items)


def cta(p):
    if not p.get("cta"):
        return ""
    label, link = p["cta"]
    return ('<p><a class="btn" href="%s" target="_blank" rel="%s">%s</a></p>\n'
            '<p class="hint">Opens an outside store. Some links may be affiliate links.</p>\n') % (link, REL, esc(label))


def related(p):
    if not p["related"]:
        return ""
    lis = "".join('<li><a href="%s">%s</a><span>%s</span></li>' % (href(s), esc(BY[s]["h1"]), esc(BY[s]["desc"]))
                  for s in p["related"])
    return '<section class="related"><h2>Keep reading</h2><ul class="guide-list">%s</ul></section>\n' % lis


def guide_list(slugs):
    lis = "".join('<li><a href="%s">%s</a><span>%s</span></li>' % (href(s), esc(BY[s]["h1"]), esc(BY[s]["desc"]))
                  for s in slugs)
    return '<ul class="guide-list">%s</ul>\n' % lis


def render(p):
    extra = []
    k = p["kind"]
    if k == "home":
        extra.append(ld({"@context": "https://schema.org", "@type": "WebSite", "name": "PickWise",
                         "url": BASE, "description": p["desc"], "inLanguage": "en"}))
        extra.append(ld({"@context": "https://schema.org", "@type": "FAQPage",
                         "mainEntity": [{"@type": "Question", "name": q,
                                         "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in p["faq"]]}))
    else:
        extra.append(ld(breadcrumb_ld(p)))
    if k in ("guide", "study"):
        extra.append(ld({"@context": "https://schema.org", "@type": "Article", "headline": p["h1"],
                         "description": p["desc"], "inLanguage": "en", "mainEntityOfPage": url(p["slug"]),
                         "datePublished": p.get("published", DATE), "dateModified": p.get("updated", DATE),
                         "author": {"@type": "Person", "name": "Amine Boubker"},
                         "publisher": {"@type": "Organization", "name": "PickWise", "url": BASE}}))

    cat = ' class="cat-%s"' % p["cat"] if p["cat"] else ""
    pp = " prose-page" if k in ("info", "list", "study") else ""
    out = head(p, extra) + "<body%s>\n" % cat + header(p)
    out += '<main id="main"><div class="wrap%s">\n' % pp
    out += crumbs(p)
    out += "<h1>%s</h1>\n<p class=\"lead\">%s</p>\n" % (esc(p["h1"]), esc(p["lead"]))
    if k == "guide":
        out += '<p class="meta">By Amine Boubker. Updated %s. Based on listing details, not hands-on testing.</p>\n' % "December 2, 2026"
    if k == "study":
        out += '<p class="meta">By Amine Boubker. Started December 1, 2026. Last updated December 2, 2026.</p>\n'
    if p["disclose"]:
        out += NOTE
    if k == "home":
        out += '<div class="tiles">' + "".join(
            '<section class="tile %s"><h2>%s</h2><p>%s</p><a class="more" href="%s">%s</a></section>' % (
                cls, esc(t), esc(d), href(s), esc(l)) for cls, s, t, d, l in p["tiles"]) + "</div>\n"
        out += "<h2>Start with a guide</h2>\n" + guide_list(p["guides"])
        out += '<div class="prose">' + p["body"] + "</div>\n"
        out += "<h2>Questions</h2>\n" + "".join(
            "<details><summary>%s</summary><p>%s</p></details>\n" % (esc(q), esc(a)) for q, a in p["faq"])
    elif k == "list":
        out += guide_list(p["listing"])
    else:
        out += '<div class="prose">' + p["body"]
        if k == "hub":
            out += "</div>\n" + checklist(p) + '<div class="prose">' + p["body2"]
        out += "</div>\n"
        out += cta(p)
        out += related(p)
    out += "</div></main>\n" + FOOTER
    return out


def render_404():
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
<p>Or start with a guide:</p>
<ul class="guide-list">
<li><a href="/PickWise/beauty-health.html">Beauty and health buying guide</a></li>
<li><a href="/PickWise/jewelry-accessories.html">Jewelry and accessories buying guide</a></li>
<li><a href="/PickWise/womens-clothing.html">Women's clothing buying guide</a></li>
</ul>
</div></main>
</body>
</html>
"""


def sitemap():
    urls = [url(p["slug"]) for p in PAGES] + [BASE + "seo-case-study.html"]
    body = "".join("<url><loc>%s</loc><lastmod>%s</lastmod></url>\n" % (u, DATE) for u in urls)
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemap.org/schemas/sitemap/0.9">\n'.replace("sitemap.org/schemas/sitemap/0.9", "sitemaps.org/schemas/sitemap/0.9")
            + body + "</urlset>\n")


def write(name, text):
    with open(os.path.join(ROOT, name), "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    for p in PAGES:
        write(p["slug"] + ".html", render(p))
    write("404.html", render_404())
    write("sitemap.xml", sitemap())
    write("robots.txt", "User-agent: *\nAllow: /\n\nSitemap: %ssitemap.xml\n" % BASE)
    print("built %d pages + 404, sitemap, robots" % len(PAGES))
