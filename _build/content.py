# content.py - all page text for PickWise. Edit here, then run build.py.
# Rules: no claims of hands-on testing, no invented products or prices, no medical claims.

NAV = [
    ("beauty-health", "Beauty & Health"),
    ("jewelry-accessories", "Jewelry & Accessories"),
    ("womens-clothing", "Women's Clothing"),
    ("how-we-pick", "How We Pick"),
]

ALI = "https://www.aliexpress.com/wholesale?SearchText="

PAGES = []

def page(**kw):
    kw.setdefault("kind", "info")
    kw.setdefault("cat", None)
    kw.setdefault("parent", None)
    kw.setdefault("disclose", True)
    kw.setdefault("body", "")
    kw.setdefault("body2", "")
    kw.setdefault("related", [])
    PAGES.append(kw)

# ---------------------------------------------------------------- HOME
page(
    slug="index", kind="home",
    title="PickWise: Smarter Buying Guides for Online Shoppers",
    desc="Plain-English buying guides for beauty, jewelry and women's clothing. Learn what to check in a listing before you order from AliExpress and other marketplaces.",
    h1="Know what to check before you order",
    lead="Plain-English buying guides for beauty, jewelry and women's clothing on online marketplaces like AliExpress. Learn what to look for in a listing, then shop with fewer surprises.",
    tiles=[
        ("t-beauty", "beauty-health", "Beauty & Health",
         "Beauty tools, makeup and hair tools. Read ingredient lists, plug types and seller signals.",
         "Read the beauty guide"),
        ("t-jewelry", "jewelry-accessories", "Jewelry & Accessories",
         "Metals, plating, stones and sizes, explained before you pay.",
         "Read the jewelry guide"),
        ("t-clothing", "womens-clothing", "Women's Clothing",
         "Size charts, fabric and fit, so you stop ordering the wrong size.",
         "Read the clothing guide"),
    ],
    guides=["aliexpress-size-chart-guide", "gold-plated-vs-sterling-silver-jewelry", "check-beauty-product-listing"],
    body="""
<h2>How we choose what to recommend</h2>
<ul>
<li>We say what we have not tested. PickWise does not claim hands-on testing.</li>
<li>We read listings the way a careful buyer does: specifications, size charts, customer photos and delivery terms.</li>
<li>Affiliate commissions never change what we write. <a href="how-we-pick.html">See how we pick</a>.</li>
</ul>
""",
    faq=[
        ("Does PickWise sell products?",
         "No. PickWise is a guide. You buy from the marketplace or store, never from us."),
        ("Do you earn money from links?",
         "Some links may be affiliate links. If you buy through one, we may earn a commission at no extra cost to you. The affiliate disclosure page explains how this works."),
        ("Do you test the products?",
         "No. Our guides are based on listing details, published specifications and customer feedback, and we say so on the page."),
        ("Is this medical or safety advice?",
         "No. For skin or health concerns, talk to a doctor or pharmacist."),
    ],
)

# ---------------------------------------------------------------- HUBS
page(
    slug="beauty-health", kind="hub", cat="beauty",
    title="Beauty Buying Guide: What to Check Before You Order",
    desc="Checks to run before ordering beauty tools, makeup and hair tools online: ingredient lists, voltage and plugs, claims, seller signals and delivery terms.",
    h1="Beauty and health buying guide",
    lead="Beauty tools, makeup and hair tools are easy to order and easy to get wrong. Run these checks before you pay.",
    body="""
<h2>What this guide covers</h2>
<p>Makeup brushes and sponges, skincare tools, hair tools such as dryers and straighteners, and nail tools. It does not cover medicines, supplements or medical devices.</p>
""",
    checks_title="Before you order: 6 beauty checks",
    checks=[
        "The listing shows a full ingredient list as readable text, not only inside an image.",
        "Creams, serums and makeup show a brand name and batch or expiry information.",
        "Electrical items list their voltage, and the plug fits your country.",
        "No claim promises to treat or cure a medical condition. If one does, skip the item.",
        "Recent reviews include customer photos that match the listing photos.",
        "The delivery time and return window fit your plans.",
    ],
    body2="""
<h2>Common mistakes</h2>
<ul>
<li><strong>Ignoring voltage.</strong> Many countries use 220-240 V and others use 100-127 V. A plug adapter changes the shape of the plug, not the voltage.</li>
<li><strong>Trusting vague labels.</strong> Words like "natural" or "dermatologist tested" mean little without a named source.</li>
<li><strong>Buying in bulk too early.</strong> Order one skincare item first and patch test it before you buy more to save on shipping.</li>
</ul>
<p class="meta">This guide is general information, not medical advice. If a product irritates your skin, stop using it and ask a pharmacist or doctor.</p>
""",
    cta=("Search beauty tools on AliExpress", ALI + "beauty+tools"),
    related=["check-beauty-product-listing", "how-we-pick"],
)

page(
    slug="jewelry-accessories", kind="hub", cat="jewelry",
    title="Jewelry Buying Guide: Materials, Sizes and Plating",
    desc="What to check before buying jewelry online: metals, plating, stone types, ring sizes and chain lengths, plus how to read customer photos and reviews.",
    h1="Jewelry and accessories buying guide",
    lead="Two necklaces can look identical in a photo and be made of very different materials. These checks help you tell them apart.",
    body="""
<h2>What this guide covers</h2>
<p>Necklaces, rings, earrings, bracelets and everyday accessories bought from online marketplaces. We focus on materials, sizing and how to read a listing.</p>
""",
    checks_title="Before you order: 6 jewelry checks",
    checks=[
        "The listing names the metal (for example sterling silver, stainless steel or brass) and any plating.",
        "Silver items say 925 or sterling, and a close-up photo shows the stamp.",
        "Stones are named: cubic zirconia, moissanite, glass, lab-grown or natural.",
        "Ring size or chain length is given in millimeters or inches, and the sizing standard is stated.",
        "Customer photos show the item after weeks of wear, not only when new.",
        "If you have sensitive skin, the listing says nickel-free and you know which metals suit you.",
    ],
    body2="""
<h2>Common mistakes</h2>
<ul>
<li><strong>Mixing up gold plated and solid gold.</strong> The words look similar in a title but describe very different items. See <a href="gold-plated-vs-sterling-silver-jewelry.html">the materials guide</a>.</li>
<li><strong>Ordering ring size by label.</strong> US, UK, EU and Asian ring sizes do not match. Measure your finger and use the millimeter chart.</li>
<li><strong>Judging by studio photos.</strong> Lighting and zoom make small items look larger and brighter. Look at photos from buyers.</li>
</ul>
""",
    cta=("Search jewelry on AliExpress", ALI + "sterling+silver+jewelry"),
    related=["gold-plated-vs-sterling-silver-jewelry", "how-we-pick"],
)

page(
    slug="womens-clothing", kind="hub", cat="clothing",
    title="Women's Clothing Buying Guide for Marketplace Shoppers",
    desc="Order women's clothing online with fewer wrong sizes: how to read size charts, check fabric, use customer photos and understand delivery and returns.",
    h1="Women's clothing buying guide",
    lead="Most clothing returns come down to size and fabric. These checks help you order the right fit the first time.",
    body="""
<h2>What this guide covers</h2>
<p>Dresses, tops, trousers, knitwear and everyday clothing from online marketplaces where sizes and quality vary between sellers.</p>
""",
    checks_title="Before you order: 6 clothing checks",
    checks=[
        "The size chart gives measurements in centimeters or inches, not only S, M and L.",
        "You measured your bust, waist and hips and compared them to the chart.",
        "The chart says whether it shows body measurements or garment measurements.",
        "The listing states the fabric composition, not just words like soft or premium.",
        "Customer photos show the same color and fit as the listing photos.",
        "Delivery time, return rules and import duties for your country are clear.",
    ],
    body2="""
<h2>Common mistakes</h2>
<ul>
<li><strong>Ordering your usual size.</strong> Sizes differ between sellers, and many listings use smaller sizing than you may expect. Use the chart, not the letter.</li>
<li><strong>Ignoring stretch.</strong> A fitted dress in a fabric with no stretch needs more room than the same dress in a stretchy knit.</li>
<li><strong>Trusting color in studio photos.</strong> Screens and lighting change colors. Compare with customer photos.</li>
</ul>
""",
    cta=("Search women's clothing on AliExpress", ALI + "women+dress"),
    related=["aliexpress-size-chart-guide", "how-we-pick"],
)

# ---------------------------------------------------------------- GUIDES
page(
    slug="gold-plated-vs-sterling-silver-jewelry", kind="guide", cat="jewelry",
    parent="jewelry-accessories",
    title="Gold Plated vs Sterling Silver Jewelry: What's the Difference?",
    desc="Gold plated, gold filled, vermeil, solid gold and sterling silver explained in plain English, with what to expect from each and how to read a jewelry listing.",
    h1="Gold plated vs sterling silver jewelry: what's the difference?",
    lead="A listing title can use five metal terms in one line. Here is what each one usually means and how long you can expect it to last.",
    body="""
<h2>The short answer</h2>
<p>Sterling silver is a solid metal that is 92.5% silver. Gold plated jewelry is a thin layer of gold over a different metal, so the gold can wear away. Which one suits you depends on how often you will wear the piece and what you want to spend.</p>

<h2>What each term usually means</h2>
<table>
<thead><tr><th>Term</th><th>What it usually means</th><th>What to expect</th></tr></thead>
<tbody>
<tr><td>Solid gold (10k, 14k, 18k)</td><td>Gold mixed with other metals. 14k is 58.3% gold and 18k is 75% gold.</td><td>Does not plate off. Highest price.</td></tr>
<tr><td>Gold vermeil</td><td>A gold layer over sterling silver.</td><td>Lasts longer than thin plating, but the layer can still wear.</td></tr>
<tr><td>Gold filled</td><td>A thick gold layer bonded to a base metal.</td><td>Holds up to daily wear better than plating.</td></tr>
<tr><td>Gold plated</td><td>A very thin gold layer over a base metal such as brass.</td><td>Can fade with sweat, water, perfume and friction.</td></tr>
<tr><td>Sterling silver (925)</td><td>92.5% silver mixed with other metals for strength.</td><td>Can tarnish, but you can polish it.</td></tr>
<tr><td>Stainless steel</td><td>An iron-based alloy that resists rust.</td><td>Durable and does not tarnish easily. Often priced lower.</td></tr>
</tbody>
</table>
<p>Standards for words like vermeil and gold filled differ between countries. If a listing uses them, look for the layer thickness or gold percentage.</p>

<h2>How to read a jewelry listing</h2>
<ul>
<li>Look for the base metal. "Gold plated" alone does not say what is underneath.</li>
<li>Find a close-up photo of the stamp. A 925 stamp is a good sign, but a stamp alone does not prove the metal.</li>
<li>Check whether the listing names the stone: cubic zirconia, moissanite, glass or lab-grown.</li>
<li>Read reviews with photos taken after a few weeks of wear.</li>
</ul>

<h2>Our take</h2>
<p>For jewelry you wear every day, sterling silver or stainless steel is a safer buy than thin plating. For occasional pieces, a plated item can be fine if the price matches. If you have sensitive skin, look for listings that say nickel-free and ask a doctor if you are unsure about a metal.</p>
<h2>Care tips</h2>
<p>Take jewelry off before showers, swimming and workouts. Apply perfume and lotion first, then put it on. Store pieces separately in a dry place.</p>
""",
    cta=("Search sterling silver jewelry on AliExpress", ALI + "925+sterling+silver+jewelry"),
    related=["jewelry-accessories", "how-we-pick"],
)

page(
    slug="aliexpress-size-chart-guide", kind="guide", cat="clothing",
    parent="womens-clothing",
    title="How to Read an AliExpress Size Chart (Avoid Wrong Sizes)",
    desc="A step-by-step guide to measuring yourself and reading a clothing size chart on AliExpress, so you can pick the right size and avoid returns.",
    h1="How to read an AliExpress size chart and avoid wrong sizes",
    lead="The letter on the label does not tell you how a garment will fit. The size chart does. Here is how to use it.",
    body="""
<h2>Why sizes differ</h2>
<p>Sellers on large marketplaces use different size standards. A size L from one seller can fit like an M from another. That is why you should compare measurements, not labels.</p>

<h2>Five steps to the right size</h2>
<ol class="steps">
<li><strong>Measure yourself.</strong> Use a soft tape measure. Measure your bust at the fullest point, your waist at the narrowest point and your hips at the widest point. Write the numbers down in centimeters or inches.</li>
<li><strong>Find the size chart.</strong> It is usually in the listing photos or the description. If you cannot find one, think twice before ordering.</li>
<li><strong>Check what the chart measures.</strong> Some charts show body measurements and some show garment measurements. Garment measurements are the size of the clothing itself and should be larger than your body.</li>
<li><strong>Allow room for the fabric.</strong> For fitted, non-stretch fabric, choose a garment size with a few centimeters of ease. For stretch fabric, you can choose closer to your body size.</li>
<li><strong>Cross-check with reviews.</strong> Look for customer photos and comments about fit. If many buyers say it runs small, size up.</li>
</ol>

<h2>Worked example</h2>
<table>
<thead><tr><th>Your bust</th><th>Chart says</th><th>Fabric</th><th>Pick</th></tr></thead>
<tbody>
<tr><td>90 cm</td><td>M = 88 cm, L = 92 cm (body)</td><td>No stretch</td><td>L</td></tr>
<tr><td>90 cm</td><td>M = 88 cm, L = 92 cm (body)</td><td>Stretch knit</td><td>M or L, check reviews</td></tr>
</tbody>
</table>
<p>These numbers are an example only. Always use the chart in the listing you are buying from.</p>

<h2>Before you pay</h2>
<p>Check the fabric composition, the delivery time and the return rules for your country. Marketplace rules change, so read the current terms on the platform.</p>
""",
    cta=("Search women's clothing on AliExpress", ALI + "women+clothing"),
    related=["womens-clothing", "how-we-pick"],
)

page(
    slug="check-beauty-product-listing", kind="guide", cat="beauty",
    parent="beauty-health",
    title="How to Check a Beauty Product Listing Before You Buy",
    desc="A practical checklist for reviewing beauty and hair product listings online: ingredients, claims, seller details, voltage and what to do when the product arrives.",
    h1="How to check a beauty product listing before you buy",
    lead="Beauty listings are full of photos and promises. Here is how to find the details that matter.",
    body="""
<h2>Step by step</h2>
<ol class="steps">
<li><strong>Find the ingredient list.</strong> It should be readable text, ideally using standard ingredient names. If it is missing, you cannot judge the product.</li>
<li><strong>Read the claims carefully.</strong> Be wary of promises to treat or cure a skin or health condition. Those claims belong to medicines, not to beauty tools or cosmetics.</li>
<li><strong>Look at the seller.</strong> Check the store rating and how long the store has operated, as shown by the marketplace. A brand name, batch number or expiry date is a good sign for creams and makeup.</li>
<li><strong>Check electrical details.</strong> For hair dryers, straighteners and similar tools, find the voltage and plug type. Make sure both match your country.</li>
<li><strong>Read reviews with photos.</strong> Compare buyers' photos with the listing. Look for comments about smell, texture and how the item looked on arrival.</li>
<li><strong>Test when it arrives.</strong> Try a small amount of a new skincare product on a small area first, and wait before using it widely.</li>
</ol>

<h2>When to stop</h2>
<p>If a product irritates your skin, stop using it. If irritation continues, ask a pharmacist or doctor. This guide is general information, not medical advice.</p>
<h2>What we do not cover</h2>
<p>PickWise does not recommend medicines, supplements or medical devices. For those, speak to a health professional.</p>
""",
    cta=("Search beauty tools on AliExpress", ALI + "makeup+brushes"),
    related=["beauty-health", "how-we-pick"],
)

# ---------------------------------------------------------------- INFO
page(
    slug="guides", kind="list",
    title="All Buying Guides | PickWise",
    desc="Every PickWise buying guide in one place: jewelry materials, clothing size charts and beauty listing checks, plus our category guides.",
    h1="All buying guides",
    lead="Start with a category guide, or read a how-to when you already know what you want to buy.",
    listing=["beauty-health", "jewelry-accessories", "womens-clothing",
             "aliexpress-size-chart-guide", "gold-plated-vs-sterling-silver-jewelry", "check-beauty-product-listing"],
)

page(
    slug="how-we-pick", kind="info",
    title="How We Pick: PickWise Standards and Methods",
    desc="How PickWise reviews listings and chooses what to recommend: what we check, what we never do, and how affiliate commissions fit in.",
    h1="How we pick",
    lead="This page explains what we look at when we write a guide or recommend a product, and what we do not do.",
    body="""
<h2>What we look at</h2>
<ul>
<li><strong>Listing detail.</strong> Full specifications, materials, sizes and photos.</li>
<li><strong>Customer photos and recent reviews.</strong> We prefer photos from buyers over studio images.</li>
<li><strong>Seller track record.</strong> Store ratings and history, as shown by the marketplace.</li>
<li><strong>Price against similar items.</strong> A price far below the rest is a reason to look closer.</li>
<li><strong>Delivery and return terms.</strong> These change the real cost of a mistake.</li>
</ul>

<h2>What we do not do</h2>
<ul>
<li>We do not claim to have tested a product unless we actually did, and we will say so on the page.</li>
<li>We do not accept payment to rank or praise a product.</li>
<li>We do not recommend medicines, supplements or medical devices.</li>
<li>We do not invent prices. Prices change, so we link to the live listing instead.</li>
</ul>

<h2>How money works</h2>
<p>Some links may be affiliate links. If you buy through one, we may earn a commission at no extra cost to you. Commissions do not change which items we write about or how we describe them. Read the full <a href="affiliate-disclosure.html">affiliate disclosure</a>.</p>

<h2>Corrections</h2>
<p>If you spot an error, <a href="contact.html">tell us</a> and include the page address. We fix mistakes and update the date on the page.</p>
""",
)

page(
    slug="affiliate-disclosure", kind="info", disclose=False,
    title="Affiliate Disclosure | PickWise",
    desc="How PickWise earns money: affiliate links, advertising and what that means for the guides you read. Plain-English disclosure.",
    h1="Affiliate disclosure",
    lead="PickWise is free to read. This page explains how the site may earn money.",
    body="""
<h2>Affiliate links</h2>
<p>Some links on PickWise may be affiliate links. If you click one and buy something, we may earn a commission from the merchant. It costs you nothing extra. We mark these links with the sponsored attribute so search engines can see them.</p>

<h2>Advertising</h2>
<p>We may show ads in the future. If we do, they will be labeled as ads and kept separate from our guides.</p>

<h2>What this does not change</h2>
<ul>
<li>Our guides explain how to check listings. They do not depend on which merchant pays a commission.</li>
<li>We do not sell products and we do not process orders or payments. You buy from the merchant's own website.</li>
<li>PickWise is an independent site and is not owned by or officially connected to AliExpress or any other merchant.</li>
</ul>

<h2>Questions</h2>
<p>Write to us through the <a href="contact.html">contact page</a>.</p>
""",
)

page(
    slug="about", kind="info",
    title="About PickWise: Who Runs This Site",
    desc="PickWise is an independent English-language buying-guide site run from Morocco by Amine Boubker. Learn who writes the guides and how we work.",
    h1="About PickWise",
    lead="PickWise helps online shoppers check listings before they order beauty, jewelry and women's clothing.",
    body="""
<h2>Who runs it</h2>
<p>PickWise is created and maintained by Amine Boubker, based in Morocco. The site is written in English for shoppers around the world.</p>

<h2>What you will find here</h2>
<ul>
<li>Category guides with a checklist to run before you order.</li>
<li>How-to guides on sizes, materials and listing details.</li>
<li>Clear notes on what we have and have not tested.</li>
</ul>

<h2>What PickWise is not</h2>
<p>PickWise is not a store. We do not sell, ship or take payments. Purchases happen on the merchant's website.</p>

<h2>Money and independence</h2>
<p>Some links may earn us a commission. Read the <a href="affiliate-disclosure.html">affiliate disclosure</a> and <a href="how-we-pick.html">how we pick</a>.</p>

<h2>Started as an SEO project</h2>
<p>This site began as a free practice project for learning search engine optimization, and the work is documented in the <a href="seo-case-study.html">SEO case study</a>.</p>
""",
)

page(
    slug="contact", kind="info",
    title="Contact PickWise: Questions and Corrections",
    desc="Contact PickWise with questions, corrections or ideas for new buying guides. We read every message.",
    h1="Contact PickWise",
    lead="Questions, corrections and ideas for new guides are welcome.",
    body="""
<h2>Email us</h2>
<p>Write to <a href="mailto:boubkeramine795@gmail.com">boubkeramine795@gmail.com</a>. Messages are read by Amine Boubker, who runs this site.</p>

<h2>What to include</h2>
<ul>
<li>The page you are writing about.</li>
<li>Your question, or the correction you suggest.</li>
<li>A source if you are reporting outdated information.</li>
</ul>
<p>We reply when we can. PickWise does not sell products, so we cannot help with orders. Contact the merchant for order problems.</p>
""",
)

# ---------------------------------------------------------------- CASE STUDY (kept from the first version of the site)
page(
    slug="seo-case-study", kind="study", disclose=False,
    title="SEO Case Study: Growing a New Site from Zero | PickWise",
    desc="A transparent SEO case study: baseline Search Console data, every change made and the results for a brand-new site. Updated as data arrives.",
    h1="SEO Case Study: Growing a New Site from Zero",
    lead="This page documents what it takes to get a brand-new site found on Google, with real numbers and no inflated claims. The site has no custom domain and no backlinks, so every result here comes from content, technical SEO and structure. I update this page as the data changes.",
    published="2026-12-01", updated="2026-12-02",
    body="""
<h2>A change of direction (2 December 2026)</h2>
<p>This site started as <em>Morocco Freelance Hub</em>, a set of guides for freelancers in Morocco. On 2 December 2026 I renamed it <strong>PickWise</strong> and turned it into an English buying-guide site for online shoppers. The address changed from <code>/seo-practice-site/</code> to <code>/PickWise/</code>. GitHub Pages does not redirect old project addresses, so the old URLs now return a 404. The old pages had 0 clicks, so little was lost. The baseline below describes the first version of the site.</p>

<h2>The starting point (1 December 2026)</h2>
<p>Data comes from Google Search Console, the property owner's own account.</p>
<table>
<thead><tr><th>Metric</th><th>Baseline</th></tr></thead>
<tbody>
<tr><td>Pages on the site</td><td>14 (10 guides, home, guides hub, About, Contact)</td></tr>
<tr><td>Pages Google reports as indexed</td><td>3 of 14</td></tr>
<tr><td>Pages unknown to Google</td><td>11 of 14</td></tr>
<tr><td>Search impressions, last 28 days</td><td>0</td></tr>
<tr><td>Search clicks, last 28 days</td><td>0</td></tr>
<tr><td>Languages</td><td>English only</td></tr>
<tr><td>Sitemap status</td><td>Submitted, pending</td></tr>
</tbody>
</table>
<p>Takeaway: strong on-page basics do not create visibility by themselves. A new site first has to be discovered, crawled and trusted.</p>

<h2>Changes made, and why</h2>
<table>
<thead><tr><th>Date</th><th>Change</th><th>Why</th></tr></thead>
<tbody>
<tr><td>1 Dec 2026</td><td>Submitted the sitemap in Search Console</td><td>The robots.txt file sits in a project subfolder on github.io, so crawlers ignore it; the sitemap must be submitted directly.</td></tr>
<tr><td>1 Dec 2026</td><td>Removed the visible "target keyword" label from article bylines and reworded the footer</td><td>Those details helped planning but read as unfinished to visitors.</td></tr>
<tr><td>1 Dec 2026</td><td>Published this case study</td><td>Documenting changes before results exist keeps the record honest.</td></tr>
<tr><td>2 Dec 2026</td><td>Renamed the site to PickWise and moved it to a new address</td><td>The freelance topic was crowded and slow to monetize. A new niche needs a new Search Console property and a new sitemap.</td></tr>
<tr><td>2 Dec 2026</td><td>Rebuilt every page for the buying-guide topic, with disclosure, structured data and an updated sitemap</td><td>Pages must match what the site is about, and affiliate links need a clear disclosure.</td></tr>
</tbody>
</table>

<h2>What comes next</h2>
<ul>
<li>Add the new address as a Search Console property and submit the new sitemap.</li>
<li>Request indexing for the pages Google has not discovered yet.</li>
<li>Add new guides in small batches, each logged here with its target search and result.</li>
</ul>

<h2>Results</h2>
<p>No results yet. A new site usually needs several weeks before Search Console shows meaningful data, and a rename restarts that clock. Results will be added here with dates, including anything that does not work.</p>
<p>See the <a href="guides.html">full list of guides</a> or <a href="about.html">learn about this site</a>.</p>
""",
)
