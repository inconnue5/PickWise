# content.py - shop structure and page text for PickWise.
# Products live in products.json (see products.example.json). Rules: no invented products,
# prices, ratings or "tested" claims. Every product comes from the owner's own list.

SITE = "PickWise"
BASE = "https://inconnue5.github.io/PickWise/"
DATE = "2026-12-21"

CATS = [
    dict(key="beauty", slug="beauty-health", name="Beauty & Health", cls="beauty",
         title="Women's Beauty Finds: Makeup, Skincare and Nails | PickWise",
         desc="Browse makeup, skincare tools, hair tools and nail finds for women, each with a short tip and a link to the AliExpress listing.",
         lead="Makeup, skincare tools, hair tools and nail finds.",
         blurb="Makeup, skincare tools and hair tools",
         subs=[("makeup", "Makeup"), ("makeup-bags", "Makeup bags"), ("skincare-tools", "Skincare tools"), ("hair-tools", "Hair tools"), ("nails", "Nails")]),
    dict(key="jewelry", slug="jewelry-accessories", name="Jewelry & Accessories", cls="jewelry",
         title="Women's Jewelry, Hair Clips, Bags and Sunglasses | PickWise",
         desc="Browse necklaces, rings, earrings, bracelets, hair clips, bags and sunglasses for women, each with a short tip and a link to the AliExpress listing.",
         lead="Necklaces, rings, earrings, bracelets, hair clips, bags and sunglasses.",
         blurb="Jewelry, hair clips, bags and sunglasses",
         subs=[("necklaces", "Necklaces"), ("rings", "Rings"), ("earrings", "Earrings"), ("bracelets", "Bracelets"), ("anklets", "Anklets"),
               ("hair-clips", "Hair clips"), ("headbands", "Headbands and scrunchies"), ("bags", "Bags"), ("wallets", "Wallets"), ("watches", "Watches"), ("scarves", "Scarves"), ("sunglasses", "Sunglasses")]),
    dict(key="clothing", slug="womens-clothing", name="Women's Clothing", cls="clothing",
         title="Women's Clothing: Dresses, Tops, Sets and Skirts | PickWise",
         desc="Browse dresses, tops, sets, knitwear, skirts and activewear for women, each with a short fit tip and a link to the AliExpress listing.",
         lead="Dresses, tops, sets, knitwear, skirts and activewear.",
         blurb="Dresses, tops, sets, skirts and activewear",
         subs=[("dresses", "Dresses"), ("tops", "Tops"), ("sets", "Sets"), ("knitwear", "Knitwear"), ("skirts", "Skirts"), ("activewear", "Activewear")]),
]


# Search titles and descriptions for type pages. Each names product kinds that are on the page today
# (keyword volumes checked 2026-12-06, US). Update a line when the products on that page change.
SEO = {
    "makeup": ("Women's Makeup: Brush Set, Lash Clusters, Lip Kit | PickWise",
               "Makeup finds from AliExpress, including a soft brush set, DIY lash clusters and a lip liner and glaze kit. List prices in USD, tips."),
    "makeup-bags": ("Makeup Bags for Women: Travel and Cosmetic Bags | PickWise",
                    "Makeup bags from AliExpress, including a fur zipper pouch, a toiletry kit, a waterproof travel bag with a hook and a folding 4-in-1 bag. List prices, tips."),
    "headbands": ("Headbands and Scrunchies for Women | PickWise",
                  "Headbands and scrunchies from AliExpress, including a 7-piece sports headband set, polka dot wide bands and 19 and 50-piece scrunchie sets. List prices, tips."),
    "wallets": ("Wallets for Women: Small, Card and Zipper Wallets | PickWise",
                "Wallets for women from AliExpress, including an ultra-thin card wallet, a double zipper wallet, a mini tassel purse and an RFID card holder. List prices, tips."),
    "watches": ("Women's Watches: Quartz and Bracelet Watch Sets | PickWise",
                "Women's watches from AliExpress, including 2-piece quartz watch and bracelet sets, a rhinestone bracelet watch and a leather-band set. List prices in USD, tips."),
    "scarves": ("Scarves for Women: Bandana, Hijab, Silk-Style | PickWise",
                "Scarves from AliExpress, including a paisley bandana, a jersey hijab scarf, a 90 cm square silk-style scarf and a skinny tassel scarf. List prices."),
    "skincare-tools": ("Skincare Tools: Gua Sha, Ice Roller, Face Brush | PickWise",
                       "Skincare tools from AliExpress, including a steel gua sha, an ice roller set, a silicone face brush and a mini mist sprayer. List prices in USD and tips."),
    "hair-tools": ("Heatless Curls, Detangling Brush, Satin Bonnet | PickWise",
                   "Hair tools from AliExpress, including a heatless curling rod, a detangling brush, a satin sleep bonnet and an acetate hair fork. List prices in USD, tips."),
    "nails": ("Press-On Nails, Glass Nail File and Manicure Set | PickWise",
              "Nail finds from AliExpress, including short French press-on nails, a glass nail file, a manicure set in a case and lint-free wipes. List prices in USD, tips."),
    "necklaces": ("Women's Necklaces: Initial, Cross and Bar Styles | PickWise",
                  "Necklaces from AliExpress, including a gold-plated initial necklace, a zircon cross pendant, a silver sideways bar. List prices, tips."),
    "rings": ("Rings for Women: Halo, Knuckle and Gold Rings | PickWise",
              "Rings for women from AliExpress, including a halo ring set, a 23-piece knuckle set, dainty gold-plated rings and a six-claw solitaire style. Tips on each."),
    "earrings": ("Women's Earrings: Hoops, Studs and Earring Sets | PickWise",
                 "Earrings from AliExpress, including silver hoops, a pearl and gold hoop set, 12 pairs of zirconia studs and crystal cross studs. List prices in USD, tips."),
    "bracelets": ("Women's Bracelets: Charm, Beaded and Bangle | PickWise",
                  "Bracelets from AliExpress, including a silver charm chain, a stone beaded bracelet, a flower bangle and an 11-piece pearl set. List prices in USD, tips."),
    "anklets": ("Anklets for Women and How to Measure for One | PickWise",
                "How to measure your ankle for an anklet, plus zirconia chain, row and layered heart styles from AliExpress. List prices in USD."),
    "hair-clips": ("Claw Clips, Bow Clips and Hair Clips for Women | PickWise",
                   "Hair clips from AliExpress, including a 20-pack of matte claw clips, large floral claws, big satin bow clips and flat duckbill clips. List prices, tips."),
    "bags": ("Women's Bags: Tote, Shoulder and Crossbody Bags | PickWise",
             "Bags from AliExpress, including a large canvas tote, a leopard plush tote, a faux leather shoulder bag, a crossbody and a waist bag. List prices in USD, tips."),
    "sunglasses": ("Women's Sunglasses: Cat-Eye, Square, Wraparound | PickWise",
                   "Sunglasses from AliExpress, including rhinestone cat-eye frames, a polarized square pair, a double-bridge square and sporty wraparounds. List prices, tips."),
    "dresses": ("Women's Dresses: Maxi, Slip, Halter and Bodycon | PickWise",
                "Dresses from AliExpress, including a satin slip maxi, a halter evening maxi, a loose strapless home dress and a button-front mini. List prices, fit tips."),
    "tops": ("Crop Tops, Bodysuits and Tees for Women | PickWise",
             "Tops from AliExpress, including a strapless crop top, a beaded lace camisole, a white sleeveless bodysuit and an oversized basic tee. List prices, fit tips."),
    "sets": ("Matching Sets: Two-Piece, Skirt and Gym Sets | PickWise",
             "Matching sets from AliExpress, including a knit top and plaid skirt set, a floral top and pants set and a gym set. Each price covers the whole set."),
    "knitwear": ("Women's Knitwear: Sweater Vest and Knit Tops | PickWise",
                 "Knitwear from AliExpress, including a sleeveless turtleneck sweater, a lace V-neck sweater, a knit crop top and a knit halter bodysuit. Tips on each."),
    "skirts": ("Women's Skirts: Mini, Plaid and Corduroy Skirts | PickWise",
               "Skirts from AliExpress, including a striped mini, a ruffled plaid skirt, a stretch corduroy skirt and a high-waist knit mini. List prices, fit tips."),
    "activewear": ("Sports Bras, Yoga Leggings and Biker Shorts | PickWise",
                   "Activewear from AliExpress, including a seamless sports bra, pocket yoga leggings, high-waist biker shorts and a long-sleeve yoga jacket. Tips on each."),
}

HOME = dict(
    # hero cards that turn over: product ids whose tip corrects the photo. The middle one starts turned.
    flip=["3256808092302200", "3256809152611375", "3256803312861945"],
    # guides on the home page, most searched first; the study has its own panel
    guides=["is-aliexpress-jewelry-safe", "aliexpress-size-chart-guide", "gold-plated-vs-sterling-silver-jewelry",
               "does-gold-plated-jewelry-tarnish"],
    title="PickWise: Beauty, Jewelry and Fashion Picks for Women",
    desc="A small, growing shop of beauty, jewelry and clothing finds for women. Every item has a short tip and links to its AliExpress listing.",
    h1="Beauty, jewelry and fashion, picked for women",
    lead="AliExpress finds with a short tip on each one. Turn a card over to see what its photo leaves out.",
    trust=[
        ("Every item links to its AliExpress listing", "See the full photos, reviews and seller details there."),
        ("Checkout and delivery are on AliExpress", "PickWise does not take payments or ship orders."),
        ("A short tip on every product", "Fit, size or care notes written for women shoppers."),
    ],
)

SHOP = dict(
    slug="shop",
    title="All Products | PickWise",
    desc="Search and filter every PickWise product across beauty, jewelry and women's clothing.",
    h1="All products",
    lead="Search, filter and sort the whole collection.",
)

INFO = [
    dict(slug="about", title="About PickWise: Who Runs This Shop",
         desc="PickWise is an independent shop-style collection of women's beauty, jewelry and clothing finds, run from Morocco by Amine Boubker.",
         h1="About PickWise",
         lead="A small collection of finds for women, with a short tip on every product.",
         body="""
<h2>What PickWise is</h2>
<p>PickWise collects beauty, jewelry and clothing finds from AliExpress and adds a short note to each one, such as a sizing tip or a care reminder. You browse here, then open the product on AliExpress to see every detail before you order.</p>
<h2>What PickWise is not</h2>
<p>PickWise is not the seller. We do not take payments, ship parcels or handle returns. Checkout, delivery and returns happen on AliExpress. PickWise is independent and is not affiliated with AliExpress.</p>
<h2>Who runs it</h2>
<p>PickWise is created and maintained by Amine Boubker, a junior SEO specialist based in Morocco. The site is written in English for shoppers around the world. Amine is not a jeweler or a metal expert, so the guides link to test results, official rules and specialist sources.</p>
<h2>How the guides are made</h2>
<p>The guides use listing details, buyer reviews and outside sources. AI tools help with research, drafting and images, and Amine decides what goes online. Unless a page says so, we have not bought or worn the products. If you find a mistake, <a href="contact.html">tell us</a> and we will correct it.</p>
<h2>How the site earns</h2>
<p>Some links may earn us a commission at no extra cost to you. Read the <a href="affiliate-disclosure.html">affiliate disclosure</a>.</p>
"""),
    dict(slug="contact", title="Contact PickWise: Questions and Corrections",
         desc="Contact PickWise with questions, corrections or product suggestions. We read every message.",
         h1="Contact PickWise",
         lead="Questions, corrections and product suggestions are welcome.",
         body="""
<h2>Email us</h2>
<p>Write to <a href="mailto:boubkeramine795@gmail.com">boubkeramine795@gmail.com</a>. Messages are read by Amine Boubker, who runs this site.</p>
<h2>What to include</h2>
<ul>
<li>The product or page you are writing about.</li>
<li>Your question, or the correction you suggest.</li>
</ul>
<p>PickWise does not sell products, so we cannot help with an order. For order problems, contact AliExpress or the seller.</p>
"""),
    dict(slug="affiliate-disclosure", title="Affiliate Disclosure | PickWise",
         desc="How PickWise earns money: affiliate links and advertising, explained in plain English.",
         h1="Affiliate disclosure",
         lead="PickWise is free to use. This page explains how the site may earn money.",
         body="""
<h2>Affiliate links</h2>
<p>Some links on PickWise may be affiliate links. If you click one and buy something, we may earn a commission from the merchant. It costs you nothing extra. We mark these links as sponsored so search engines can see it.</p>
<h2>Advertising</h2>
<p>We may show ads in the future. If we do, they will be labeled as ads.</p>
<h2>What this does not change</h2>
<ul>
<li>We do not sell products and we do not process orders or payments. You buy from the merchant's own website.</li>
<li>PickWise is independent and is not owned by or officially connected to AliExpress or any other merchant.</li>
</ul>
<h2>Questions</h2>
<p>Write to us through the <a href="contact.html">contact page</a>.</p>
"""),
]

CASE_STUDY = dict(
    slug="seo-case-study",
    title="SEO Case Study: Growing a New Site from Zero | PickWise",
    desc="A transparent SEO case study: baseline Search Console data, every change made and the results for a brand-new site. Updated as data arrives.",
    h1="SEO Case Study: Growing a New Site from Zero",
    lead="This page documents what it takes to get a brand-new site found on Google, with real numbers and no inflated claims. The site has no custom domain and no backlinks, so every result here comes from content, technical SEO and structure. I update this page as the data changes.",
    published="2026-12-01", updated="2026-12-02",
    body="""
<h2>Changes of direction (2 December 2026)</h2>
<p>This site started as <em>Morocco Freelance Hub</em>, a set of guides for freelancers in Morocco. On 2 December 2026 I renamed it <strong>PickWise</strong> and moved it from <code>/seo-practice-site/</code> to <code>/PickWise/</code>. GitHub Pages does not redirect old project addresses, so the old URLs now return a 404. The old pages had 0 clicks, so little was lost. The same day I turned the site into a women's shop with a product catalog, and removed the buying guides. The baseline below describes the first version of the site.</p>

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
<tr><td>2 Dec 2026</td><td>Rebuilt the site as a product shop with category pages, search, filters and structured data</td><td>The site now matches what shoppers search for. Empty category pages are marked noindex until products are added.</td></tr>
</tbody>
</table>

<h2>What comes next</h2>
<ul>
<li>Add the new address as a Search Console property and submit the new sitemap.</li>
<li>Add real products, then remove the noindex from category pages that have them.</li>
<li>Log each batch of products here with the search it targets and the result.</li>
</ul>

<h2>Results</h2>
<p>No results yet. A new site usually needs several weeks before Search Console shows meaningful data, and a rename restarts that clock. Results will be added here with dates, including anything that does not work.</p>
""",
)


# Short buying notes shown under each type page (plain, non-medical, nothing we have not checked).
# RELATED links go in the same block so related types point at each other.
GUIDE = {
    "makeup": "Makeup from AliExpress is easiest to judge by what the listing shows: shade names, the number of pieces and the pack size. Look at the product photos for the exact shades, because lighting in photos varies. Brush sets and lash kits list the piece count, so compare it with the price rather than the headline. Lip products usually give a weight or volume in the description. Check the seller's shipping estimate for your country and read recent reviews for color accuracy. We have not tested any of these items, so the tips on each card come from the listing.",
    "makeup-bags": "For a makeup bag, the numbers that matter are the size in centimeters, the number of compartments and the closure. Measure what you carry, such as a palette, brushes and a full-size bottle, and compare it with the listed dimensions. Travel bags often add a hook, a waterproof lining or a folding layout, which are listing claims we have not verified. Zipper pouches and toiletry kits suit different uses, so decide whether you want one open space or sections. Colors can look different in photos, so check recent buyer photos.",
    "headbands": "Headbands and scrunchies are sold by the set, so compare the price per piece, not the total. Check the band width, the stretch and the fabric in the listing, because a wide band sits very differently from a thin one. Sports headbands list the material and whether they are one size. For scrunchies, look at the pack count and the color mix, since sets can include shades you will not wear. If you have thick hair, look for the listed diameter of the elastic.",
    "wallets": "Before buying a wallet, compare the size in centimeters with what you carry: cards, cash, a phone or keys. Card holders hold a listed number of card slots, while zipper wallets add a coin or bill pocket. A listing may mention RFID blocking, which we have not tested. Look at the closure type, the number of compartments and the material named in the listing, such as PU leather. Check recent reviews and buyer photos for the real color and the stitching.",
    "watches": "Women's watches on AliExpress are often sold as sets that include a bracelet, so check what is in the box. Look at the case diameter, the strap length range and the movement type, usually quartz, which needs a battery. Water resistance claims are listing claims that we have not verified, so avoid wearing a watch in water unless you can confirm it. Compare the strap material and the clasp in buyer photos, and check how long shipping takes to your country.",
    "scarves": "For scarves, the size is the first thing to check. A 90 cm square scarf can be tied on the neck, in the hair or on a bag, a skinny scarf is mainly an accent, a bandana is a small square for the head, neck or wrist, and a long jersey hijab scarf needs length to wrap. The listing names the fabric, and silk-style usually means a synthetic that looks like silk. We have not verified fabric claims. Look at buyer photos for the real color and the feel of the print, and check whether the edges are hemmed. Prices for scarves are low, so a small order is an easy way to try a style.",
    "skincare-tools": "Skincare tools such as a gua sha, an ice roller or a face brush are simple items, so the material and the size matter most. Check what the listing says the tool is made of, and whether it is a single piece or a set. Use any tool on clean skin and follow the seller's instructions, and stop if it irritates you. We make no health or skin claims about these items. Read recent reviews for how the product arrived and whether the finish matches the photos.",
    "hair-tools": "Hair tools vary widely, so start with your hair type and the job you want done, such as curling without heat, detangling or protecting hair at night. Check the size and the material in the listing, for example a satin bonnet's fabric and elastic or a brush's bristle type. Heat tools should list a plug type for your country, which is easy to miss. Read recent reviews with photos, and keep in mind that we have not tested these items ourselves.",
    "nails": "For nails, check the sizes included. Press-on sets list the number of nails and the size range, and some include glue or adhesive tabs. A glass nail file and a manicure set in a case are about the tools and the number of pieces, so compare those with the price. Measure your nail width if you can, because the sizing across sets varies. Read recent reviews for fit and how long the nails stayed on.",
    "necklaces": "A necklace listing should give the chain length, the pendant size and the material. Words such as gold-plated, zircon or stainless steel describe the listing, and we have not verified them. If you have sensitive skin, look for the metal named in the listing and read buyer reviews about tarnish and wear. Measure a necklace you already wear to see which length you prefer, since choker, princess and longer chains sit very differently. Check the clasp and any extender chain.",
    "rings": "Ring sizing is the main risk when you buy online. Check whether the listing uses US sizes or millimeters, then measure a ring you already own and compare. Sets of stacking or knuckle rings list the number of pieces and the sizes included, and some are adjustable. Materials such as gold-plated or zircon are listing claims we have not verified. Read recent reviews for color change over time and size accuracy.",
    "earrings": "Earring listings state the type, such as hoop, stud or drop, the size in millimeters and the post material. Many are sold as multi-pair sets, so compare the price per pair. If your ears are sensitive, read the material named in the listing and look for buyer comments about irritation, and note that we do not make health claims. Check the back type, since pushbacks and screw backs fit differently. Photos can make earrings look bigger, so go by the listed size.",
    "bracelets": "Bracelets come in chain, beaded, bangle and charm styles, and the sizing differs for each. Check the length, the adjustable range and the clasp type in the listing. A bangle needs an inner diameter that fits over your hand, while chains usually have an extender. Materials like silver-colored or zircon are listing words that we have not verified, so read recent reviews for color wear.",
    "anklets": "For an anklet, length is what decides the fit. Measure around your ankle just above the bone, then compare it with the listed length and any extender chain. A snug chain can mark the skin, while a loose one slides over the foot. Silver color and zirconia are listing words that we have not verified, so read recent reviews for color wear and for how the clasp holds. Buyer photos show the real width of the chain, which is often finer than the product photo suggests.",
    "hair-clips": "Hair clips depend on hair thickness and the clip's size. A large claw clip holds thick hair, while a small one suits fine hair. Check the length in centimeters, the material and the pack count, because many listings sell packs of 10 to 20 in mixed colors. Bow clips and duckbill clips are more for styling than for holding a lot of hair. Compare pack prices per clip, and check buyer photos for the real color.",
    "bags": "For a bag, check the dimensions, the strap length and the closure. A tote needs enough width for what you carry, and a crossbody needs an adjustable strap. Materials such as canvas, plush or faux leather are named in the listing, and we have not tested them. Look at the number of inner pockets and whether there is a zipper. Buyer photos show the real shape and color, and recent reviews tell you about the stitching and the strap hardware.",
    "sunglasses": "Sunglasses listings often mention UV400 or polarized lenses. Those are claims we have not verified, so look for them as a minimum and read reviews, and don't rely on any label for eye protection. Check the frame width in millimeters, because fit differs a lot between a cat-eye and a wraparound. Note the lens color and frame material, and see whether a case is included. If you wear them daily, compare the hinge and the nose pads in buyer photos.",
    "dresses": "For dresses, go by the size chart in the listing, not your usual size. Compare the bust, waist and length in centimeters with a dress you already own. Look at the fabric named in the listing, such as satin or knit, and whether the dress is lined or stretchy. A maxi dress length depends on your height, so check the listed length against your own. Recent reviews with photos are the best sign of fit, color and fabric feel.",
    "tops": "For tops, use the size chart in the listing and compare the chest and length with a top you own. Crop tops and bodysuits fit very differently from oversized tees, and bodysuits list a torso length that matters. Check the fabric, the stretch and whether the top is lined or sheer in buyer photos. Photos with the model's height help you judge the length. Read recent reviews for color accuracy and sizing.",
    "sets": "A matching set is priced as a whole, so check which pieces are included, such as a top and a skirt, or a top and pants. Compare each piece's size chart, because the top and the bottom can fit differently. Look at the fabric, the waist type and the length in the listing. If you want to wear the pieces separately, check that the colors and patterns work on their own. Recent reviews with photos show the true color and fit.",
    "knitwear": "For knitwear, check the fabric content in the listing and the stretch, since knit sweaters and tops vary in thickness. Compare the size chart in centimeters with a knit you already own. Crop lengths and cropped sleeves differ by style, so look at the listed length. Buyer photos show the thickness and the color better than the product photo. Check the care label or the seller's note, and read recent reviews for pilling and shrinking.",
    "skirts": "For skirts, check the waist, the hip and the length in centimeters, and look for stretch and a zipper or an elastic waist. A mini skirt's length on a model can be misleading, so compare the listed length with your own height. Fabric such as corduroy, plaid or knit changes the fit and the season, and linings are listed separately. Photos from buyers show the real fit. Read recent reviews for sizing.",
    "activewear": "For activewear, check the size chart and the fabric stretch, and decide the support level you want from the listing. A seamless sports bra, pocket leggings and biker shorts each have different fits, so read the waist rise and the inseam length. Compression and sweat-wicking are listing claims that we have not tested. Buyer photos show whether the fabric is see-through, which matters for leggings. Read recent reviews for sizing and fabric feel.",
}

RELATED = {
    "makeup": ["makeup-bags", "skincare-tools", "nails"],
    "makeup-bags": ["makeup", "bags", "wallets"],
    "headbands": ["hair-clips", "hair-tools", "scarves"],
    "wallets": ["bags", "makeup-bags", "watches"],
    "watches": ["bracelets", "wallets", "sunglasses"],
    "scarves": ["headbands", "bags", "sunglasses"],
    "skincare-tools": ["makeup", "hair-tools", "nails"],
    "hair-tools": ["hair-clips", "headbands", "skincare-tools"],
    "nails": ["makeup", "skincare-tools", "rings"],
    "necklaces": ["earrings", "rings", "bracelets"],
    "rings": ["necklaces", "bracelets", "earrings"],
    "earrings": ["necklaces", "rings", "bracelets"],
    "bracelets": ["anklets", "rings", "watches"],
    "anklets": ["bracelets", "necklaces", "rings"],
    "hair-clips": ["headbands", "hair-tools", "earrings"],
    "bags": ["wallets", "makeup-bags", "sunglasses"],
    "sunglasses": ["scarves", "bags", "watches"],
    "dresses": ["sets", "skirts", "bags"],
    "tops": ["skirts", "knitwear", "sets"],
    "sets": ["dresses", "tops", "skirts"],
    "knitwear": ["tops", "skirts", "scarves"],
    "skirts": ["tops", "knitwear", "sets"],
    "activewear": ["tops", "sets", "bags"],
}


# Buying guides and the how-we-pick page.
ARTICLES = [{'slug': 'gold-plated-vs-sterling-silver-jewelry', 'parent': 'jewelry', 'crumb': 'Gold plated vs sterling silver', 'title': 'Gold Plated vs Sterling Silver Jewelry | PickWise', 'desc': 'What gold plated, vermeil, gold filled, sterling silver and stainless steel mean on a jewelry listing, and which to choose for daily wear.', 'h1': "Gold plated vs sterling silver jewelry: what's the difference?", 'lead': 'A listing title can use five metal terms in one line. Here is what each one usually means.', 'body': '\n<h2>The short answer</h2>\n<p>Sterling silver is a solid metal that is 92.5% silver. Gold plated jewelry is a thin layer of gold over a different metal, so the gold can wear away. Which one suits you depends on how often you will wear the piece and what you want to spend.</p>\n\n<h2>What each term usually means</h2>\n<table>\n<thead><tr><th>Term</th><th>What it usually means</th><th>What to expect</th></tr></thead>\n<tbody>\n<tr><td>Solid gold (10k, 14k, 18k)</td><td>Gold mixed with other metals. 14k is 58.3% gold and 18k is 75% gold.</td><td>Does not plate off. Highest price.</td></tr>\n<tr><td>Gold vermeil</td><td>A gold layer over sterling silver.</td><td>Lasts longer than thin plating, but the layer can still wear.</td></tr>\n<tr><td>Gold filled</td><td>A thick gold layer bonded to a base metal.</td><td>Holds up to daily wear better than plating.</td></tr>\n<tr><td>Gold plated</td><td>A very thin gold layer over a base metal such as brass.</td><td>Can fade with sweat, water, perfume and friction.</td></tr>\n<tr><td>Sterling silver (925)</td><td>92.5% silver mixed with other metals for strength.</td><td>Can tarnish, but you can polish it.</td></tr>\n<tr><td>Stainless steel</td><td>An iron-based alloy that resists rust.</td><td>Durable and does not tarnish easily. Often priced lower.</td></tr>\n</tbody>\n</table>\n<p>Standards for words like vermeil and gold filled differ between countries. If a listing uses them, look for the layer thickness or gold percentage.</p>\n\n<h2>How to read a jewelry listing</h2>\n<ul>\n<li>Look for the base metal. "Gold plated" alone does not say what is underneath.</li>\n<li>Find a close-up photo of the stamp. A 925 stamp is a good sign, but a stamp alone does not prove the metal.</li>\n<li>Check whether the listing names the stone: cubic zirconia, moissanite, glass or lab-grown.</li>\n<li>Read reviews with photos taken after a few weeks of wear.</li>\n</ul>\n\n<h2>Our take</h2>\n<p>For jewelry you wear every day, sterling silver or stainless steel is a safer buy than thin plating. For occasional pieces, a plated item can be fine if the price matches. If you have sensitive skin, look for listings that say nickel-free and ask a doctor if you are unsure about a metal.</p>\n<h2>Care tips</h2>\n<p>Take jewelry off before showers, swimming and workouts. Apply perfume and lotion first, then put it on. Store pieces separately in a dry place.</p>\n<h2>Shop by type</h2>\n<p>See the <a href="necklaces.html">necklaces</a>, <a href="rings.html">rings</a>, <a href="earrings.html">earrings</a>, <a href="bracelets.html">bracelets</a> on PickWise, and read <a href="how-we-pick.html">how we pick</a>.</p>\n'}, {'slug': 'aliexpress-size-chart-guide', 'parent': 'clothing', 'crumb': 'AliExpress size charts', 'title': 'How to Read an AliExpress Size Chart | PickWise', 'desc': 'Five steps to choose the right size on AliExpress: measure yourself, check what the size chart measures, allow for fabric and read reviews.', 'h1': 'How to read an AliExpress size chart and avoid wrong sizes', 'lead': 'The letter on the label does not tell you how a garment will fit. The size chart does.', 'body': '\n<h2>Why sizes differ</h2>\n<p>Sellers on large marketplaces use different size standards. A size L from one seller can fit like an M from another. That is why you should compare measurements, not labels.</p>\n\n<h2>Five steps to the right size</h2>\n<ol class="steps">\n<li><strong>Measure yourself.</strong> Use a soft tape measure. Measure your bust at the fullest point, your waist at the narrowest point and your hips at the widest point. Write the numbers down in centimeters or inches.</li>\n<li><strong>Find the size chart.</strong> It is usually in the listing photos or the description. If you cannot find one, think twice before ordering.</li>\n<li><strong>Check what the chart measures.</strong> Some charts show body measurements and some show garment measurements. Garment measurements are the size of the clothing itself and should be larger than your body.</li>\n<li><strong>Allow room for the fabric.</strong> For fitted, non-stretch fabric, choose a garment size with a few centimeters of ease. For stretch fabric, you can choose closer to your body size.</li>\n<li><strong>Cross-check with reviews.</strong> Look for customer photos and comments about fit. If many buyers say it runs small, size up.</li>\n</ol>\n\n<h2>Worked example</h2>\n<table>\n<thead><tr><th>Your bust</th><th>Chart says</th><th>Fabric</th><th>Pick</th></tr></thead>\n<tbody>\n<tr><td>90 cm</td><td>M = 88 cm, L = 92 cm (body)</td><td>No stretch</td><td>L</td></tr>\n<tr><td>90 cm</td><td>M = 88 cm, L = 92 cm (body)</td><td>Stretch knit</td><td>M or L, check reviews</td></tr>\n</tbody>\n</table>\n<p>These numbers are an example only. Always use the chart in the listing you are buying from.</p>\n\n<h2>Before you pay</h2>\n<p>Check the fabric composition, the delivery time and the return rules for your country. Marketplace rules change, so read the current terms on the platform.</p>\n<h2>Shop by type</h2>\n<p>See the <a href="dresses.html">dresses</a>, <a href="tops.html">tops</a>, <a href="sets.html">sets</a>, <a href="skirts.html">skirts</a> on PickWise, and read <a href="how-we-pick.html">how we pick</a>.</p>\n'}, {'slug': 'how-we-pick', 'parent': None, 'crumb': 'How we pick', 'title': 'How We Pick Products | PickWise', 'desc': 'What PickWise looks at before listing a product, what it does not do, how affiliate commissions work and how to report a mistake.', 'h1': 'How we pick', 'lead': 'What we look at when we write a guide or list a product, and what we do not do.', 'body': '\n<h2>What we look at</h2>\n<ul>\n<li><strong>Listing detail.</strong> Full specifications, materials, sizes and photos.</li>\n<li><strong>Customer photos and recent reviews.</strong> We prefer photos from buyers over studio images.</li>\n<li><strong>Seller track record.</strong> Store ratings and history, as shown by the marketplace.</li>\n<li><strong>Price against similar items.</strong> A price far below the rest is a reason to look closer.</li>\n<li><strong>Delivery and return terms.</strong> These change the real cost of a mistake.</li>\n</ul>\n\n<h2>What we do not do</h2>\n<ul>\n<li>We do not claim to have tested a product unless we actually did, and we will say so on the page.</li>\n<li>We do not accept payment to rank or praise a product.</li>\n<li>We do not recommend medicines, supplements or medical devices.</li>\n<li>We do not invent prices. Prices shown are list prices in USD when last checked, so confirm the price on AliExpress.</li>\n</ul>\n\n<h2>How money works</h2>\n<p>Some links may be affiliate links. If you buy through one, we may earn a commission at no extra cost to you. Commissions do not change which items we write about or how we describe them. Read the full <a href="affiliate-disclosure.html">affiliate disclosure</a>.</p>\n\n<h2>Corrections</h2>\n<p>If you spot an error, <a href="contact.html">tell us</a> and include the page address. We fix mistakes and update the date on the page.</p>\n'}]

# Extra how-to sections on type pages.
HOWTO = {
    "anklets": """<section class="guide"><h2>How to measure for an anklet</h2>
<ol class="steps">
<li>Wrap a soft tape measure around your ankle, just above the ankle bone. No tape? Use a strip of paper or string, mark where it meets, then lay it flat against a ruler.</li>
<li>Keep it flat against your skin, but not tight.</li>
<li>Add about 1 to 2 cm (roughly half an inch) for a comfortable fit. Add a little more if you like it loose.</li>
<li>Compare that number with the length in the listing, including any extender chain.</li>
</ol>
<p>Example: if your ankle measures 22 cm, look for an anklet that can be worn at 23 to 24 cm.</p>
</section>
""",
}


# ---- long-tail sections added December 2026 ----
def _sec(title, inner):
    return '<section class="guide"><h2>%s</h2>%s</section>\n' % (title, inner)


HOWTO["rings"] = _sec("How to clean a cubic zirconia ring at home",
    '<ol class="steps"><li>Mix warm water with a few drops of mild dish soap.</li>'
    '<li>Let the ring soak for 5 to 10 minutes.</li>'
    '<li>Brush gently with a soft toothbrush, including the back of the stone.</li>'
    '<li>Rinse in a bowl or glass of clean water, not over an open sink.</li>'
    '<li>Pat dry with a soft cloth.</li></ol>'
    '<p>Skip abrasive cleaners. On plated rings, brush lightly, because scrubbing can wear the plating.</p>')

HOWTO["necklaces"] = _sec("Necklace length chart for women",
    '<table><thead><tr><th>Name</th><th>Usual length</th><th>Where it usually sits</th></tr></thead><tbody>'
    '<tr><td>Choker</td><td>14 to 16 in (36 to 41 cm)</td><td>Close to the neck</td></tr>'
    '<tr><td>Princess</td><td>17 to 19 in (43 to 48 cm)</td><td>Around the collarbone</td></tr>'
    '<tr><td>Matinee</td><td>20 to 24 in (51 to 61 cm)</td><td>Between collarbone and bust</td></tr>'
    '<tr><td>Opera</td><td>28 to 36 in (71 to 91 cm)</td><td>Around or below the bust</td></tr>'
    '</tbody></table><p>Names and ranges vary between sellers, and the fit depends on your neck and height. '
    'Check the length in the listing, including any extender chain.</p>')

HOWTO["hair-clips"] = _sec("How to wear a claw clip with short hair",
    '<ol class="steps"><li>Pick a small or medium clip. Large clips often slip out of short hair.</li>'
    '<li>For a half-up style, gather only the top section, twist it once and clip it at the back of your head.</li>'
    '<li>For chin-length hair, make a short low twist, turn the ends upward and clip across the twist.</li>'
    '<li>If the clip slides on very smooth hair, add a little texture spray or dry shampoo first.</li></ol>')

HOWTO["makeup-bags"] = _sec("How to pack a makeup bag for carry-on",
    '<ol class="steps"><li>Separate liquids, gels and creams, such as foundation, mascara, lip gloss and liquid lipstick.</li>'
    '<li>Under the US 3-1-1 rule, each of these must be 3.4 oz (100 ml) or less, and they go together in one clear quart-size bag.</li>'
    '<li>Pack powders and solid lipstick in your makeup bag.</li>'
    '<li>Close lids tightly and put fragile palettes in the middle, with soft items around them.</li></ol>'
    '<p>Rules differ between countries and can change, so check your airport and airline before you fly.</p>')


def _art(slug):
    return next(a for a in ARTICLES if a["slug"] == slug)


def _insert(slug, before, html_):
    a = _art(slug)
    assert before in a["body"], (slug, before)
    a["body"] = a["body"].replace(before, html_ + before, 1)


_insert("gold-plated-vs-sterling-silver-jewelry", "<h2>How to read a jewelry listing</h2>",
    """<h2>Gold plated vs stainless steel</h2>
<p>These terms describe different things: gold plating is a surface layer, and stainless steel is a metal that can sit underneath it.
Plain stainless steel has no gold layer to wear off. Gold plated stainless steel can still lose its gold color, but the metal under it resists rust.
For daily wear, plain stainless steel is the lower-maintenance choice. Choose plating when the gold look matters more than long life.</p>
<h2>Does AliExpress jewelry tarnish?</h2>
<p>Some does and some does not. It depends on the metal and the finish of the exact item, not on the marketplace.</p>
<ul>
<li><strong>Thin plating on brass or alloy:</strong> the color can fade or wear off, especially with water, sweat and perfume.</li>
<li><strong>Sterling silver:</strong> it can darken over time and can usually be polished.</li>
<li><strong>Stainless steel:</strong> it resists tarnish well.</li>
</ul>
<p>Words like "tarnish free" are the seller's claim. Look for reviews with photos taken after some weeks of wear.</p>
""")
_art("gold-plated-vs-sterling-silver-jewelry")["desc"] = (
    "Gold plated vs sterling silver and stainless steel, whether AliExpress jewelry tarnishes, and what to check on a listing.")

_insert("aliexpress-size-chart-guide", "<h2>Worked example</h2>",
    """<h2>AliExpress sizes to US sizes</h2>
<p>There is no single conversion that works for every seller. An M on one listing may not match a US M.
To find your size, take your own measurements and match them to the chart in that listing.
If the chart is in centimeters and you measured in inches, multiply inches by 2.54.</p>
""")

ARTICLES.insert(2, {
    "slug": "is-aliexpress-jewelry-safe", "parent": "jewelry", "crumb": "Is AliExpress jewelry safe?",
    "title": "Is AliExpress Jewelry Safe? Is 925 Silver Real? | PickWise",
    "desc": "What a 925 stamp can and cannot tell you, the metal risks in cheap jewelry, and how to lower your risk when you buy.",
    "h1": "Is AliExpress jewelry safe, and is the 925 silver real?",
    "lead": "Nobody can answer this for every seller. Here is what you can check, and where the limits are.",
    "body": """
<h2>The short answer</h2>
<p>It varies by seller and item. We have not lab tested any product on PickWise, so we cannot confirm the metal in a listing.</p>
<h2>Is AliExpress 925 silver real?</h2>
<p>It can be, but the stamp does not prove it. "925" means the metal is claimed to be 92.5% silver.
US <a href="https://www.ecfr.gov/current/title-16/chapter-I/subchapter-B/part-23" rel="noopener">Federal Trade Commission guides</a>
say the word "sterling" should only be used at that level, but anyone can stamp a number on a cheap item.</p>
<ul>
<li>Check that the title, description and stamp photo agree. "Silver plated" or "silver color" is not sterling silver.</li>
<li>Be careful when the price is far below similar sterling items.</li>
<li>If it matters to you, ask a local jeweler to test the piece.</li>
</ul>
<h2>Metal risks in cheap jewelry</h2>
<p>Low-cost metal jewelry from various shops has sometimes been found to contain lead or cadmium. A listing photo cannot show this.
In the US, the <a href="https://www.cpsc.gov/FAQ/Jewelry" rel="noopener">Consumer Product Safety Commission</a> notes that children's jewelry has legal lead limits,
while there are no mandatory federal rules written specifically for jewelry.</p>
<h2>How to lower your risk</h2>
<ul>
<li>Do not give low-cost metal jewelry to young children.</li>
<li>Prefer listings that name the metal clearly, and read recent reviews.</li>
<li>Stop wearing a piece that irritates your skin, and ask a doctor if it does not clear up.</li>
</ul>
<p>Next: <a href="gold-plated-vs-sterling-silver-jewelry.html">gold plated vs sterling silver and stainless steel</a>.</p>
"""})

SEO["rings"] = ("Rings for Women and How to Clean Zirconia Rings | PickWise",
    "Halo, knuckle and gold rings from AliExpress, plus how to clean a cubic zirconia ring at home. List prices in USD.")
SEO["necklaces"] = ("Women's Necklaces and Necklace Length Chart | PickWise",
    "Necklace length chart for women in inches and cm, plus initial, cross and bar styles from AliExpress. List prices in USD.")
SEO["hair-clips"] = ("Claw Clips for Women and Short Hair Tips | PickWise",
    "How to wear a claw clip with short hair, plus claw, bow and duckbill clips from AliExpress. List prices in USD.")
SEO["makeup-bags"] = ("Makeup Bags and Carry-On Packing Tips | PickWise",
    "How to pack a makeup bag for carry-on, plus pouches and travel bags from AliExpress. List prices in USD.")

_insert("gold-plated-vs-sterling-silver-jewelry", "<h2>How to read a jewelry listing</h2>",
    """<h2>Gold filled vs vermeil vs gold plated</h2>
<p>All three have gold on the outside. The difference is how much gold there is and what is underneath.
Gold filled has a thick layer bonded to a base metal, vermeil has gold over sterling silver, and ordinary plating is a very thin layer, often over brass.</p>
<h2>Does 925 sterling silver tarnish?</h2>
<p>Yes, it can. The metals mixed with the silver, and the silver itself, react with air and moisture and can darken. A silver polishing cloth usually restores the shine.</p>
<h2>Does cubic zirconia tarnish?</h2>
<p>The stone is not a metal, so it does not tarnish. It can look dull from soap, lotion or scratches, and the metal setting around it can tarnish or lose its plating.</p>
""")



# ---- December 24, 2026: FAQ blocks, per-guide dates, sensitive-skin guide ----
for _a in ARTICLES:
    _a.setdefault("updated", "2026-12-21")
_art("is-aliexpress-jewelry-safe")["body"] = _art("is-aliexpress-jewelry-safe")["body"].replace(
    '<p>Next: <a href="gold-plated-vs-sterling-silver-jewelry.html">',
    '<p>If your skin itches or turns green, read <a href="jewelry-green-skin-nickel-allergy.html">does AliExpress jewelry turn your skin green</a>. '
    'To keep pieces clean, see <a href="rings.html">how to clean a cubic zirconia ring</a>.</p>\n'
    '<p>Next: <a href="gold-plated-vs-sterling-silver-jewelry.html">')

ARTICLES.insert(3, {
    "slug": "jewelry-green-skin-nickel-allergy", "parent": "jewelry", "updated": "2026-12-24",
    "crumb": "Green skin and nickel",
    "title": "Does AliExpress Jewelry Turn Skin Green? | PickWise",
    "desc": "Why cheap jewelry can leave green marks, how that differs from a nickel rash, and which metals to look for if your skin is sensitive.",
    "h1": "Does AliExpress jewelry turn your skin green? Green marks vs nickel rash",
    "lead": "A green mark and an itchy rash are two different things. Here is how to tell them apart and what to look for in a listing.",
    "body": """
<h2>The short answer</h2>
<p>It can. Green marks usually come from copper in the metal, often under the plating. They are not a sign of allergy and wash off with soap and water.
An itchy, red rash where the jewelry touched your skin is different. That can be a nickel allergy.</p>

<h2>Green mark or rash?</h2>
<table>
<thead><tr><th></th><th>Green or dark mark</th><th>Itchy rash</th></tr></thead>
<tbody>
<tr><td>Usual cause</td><td>Copper reacting with sweat, water or lotion</td><td>An allergy, most often to nickel</td></tr>
<tr><td>How it feels</td><td>Nothing. You only see it</td><td>Itchy, red or bumpy skin</td></tr>
<tr><td>When it shows</td><td>Often after a warm or sweaty day</td><td>Usually a day or two after contact</td></tr>
<tr><td>What to do</td><td>Wash it off and keep the piece dry</td><td>Stop wearing the piece. See a doctor if it does not clear up</td></tr>
</tbody>
</table>

<h2>Why it happens with cheap jewelry</h2>
<p>Low-cost pieces are often brass or another copper alloy with a thin gold or silver layer on top. When the layer wears thin, the metal under it touches your skin.
Read more in <a href="gold-plated-vs-sterling-silver-jewelry.html">gold plated vs sterling silver</a>.</p>

<h2>Nickel and sensitive skin</h2>
<p>Nickel is one of the most common causes of skin allergy, and earrings are a frequent trigger. Health sites such as the
<a href="https://www.aad.org/public/diseases/eczema/insider/nickel-allergy" rel="noopener">American Academy of Dermatology</a> advise wearing nickel-free jewelry if you react to it.</p>
<p>Metals that are less likely to cause a reaction include:</p>
<ul>
<li>Titanium and niobium</li>
<li>Platinum</li>
<li>14k or 18k gold</li>
<li>300-series stainless steel, such as 316L</li>
</ul>
<p>Source: <a href="https://myhealth.alberta.ca/Health/Pages/conditions.aspx?hwid=sta123185" rel="noopener">Alberta Health, allergic reaction to metal</a>.</p>

<h2>What "nickel free" means on a listing</h2>
<p>It is the seller's claim. We cannot test it. In the EU, jewelry that touches the skin must not release more than a set amount of nickel,
and earring posts have a stricter limit (<a href="https://webgate.ec.europa.eu/reqs2/public/v2/requirement/auxi/eu/32006R1907_cherest_annex_17_nickel_27.pdf" rel="noopener">REACH Annex XVII, entry 27</a>).
A marketplace listing does not show whether an item meets that rule.</p>
<ul>
<li>Look for the exact metal, such as "titanium" or "316L stainless steel", not only "hypoallergenic".</li>
<li>For earrings, check what the post is made of. The post is what goes through your ear.</li>
<li>Read reviews from buyers who mention sensitive ears or skin.</li>
</ul>

<h2>How to stop green marks</h2>
<ol class="steps">
<li>Take jewelry off before showering, swimming, cleaning and workouts.</li>
<li>Put on lotion, perfume and sunscreen first, and let them dry.</li>
<li>Wipe pieces with a soft dry cloth after wearing them.</li>
<li>A thin coat of clear nail polish on the inside can help for a while. It wears off and needs redoing.</li>
</ol>

<h2>When to get help</h2>
<p>Stop wearing a piece that gives you a rash. If the rash does not get better, talk to a doctor or pharmacist. Get emergency help for any trouble breathing.
This page is general information, not medical advice.</p>

<h2>Related</h2>
<p><a href="is-aliexpress-jewelry-safe.html">Is AliExpress jewelry safe?</a> · <a href="earrings.html">Earrings</a> · <a href="rings.html">Rings and cleaning tips</a> · <a href="necklaces.html">Necklaces</a></p>
"""})

# Visible FAQ blocks; the same text feeds FAQPage structured data.
FAQ = {
    "necklaces": [
        ("What is a common necklace length for women?",
         "Around 18 inches (about 45 cm) is a popular everyday length. It usually sits near the collarbone, but it depends on your neck and height."),
        ("How do I find my necklace length?",
         "Lay a necklace you like flat and measure it from end to end, including the clasp. Or put a string around your neck where you want it to sit, then measure the string."),
        ("How do I layer necklaces?",
         "Pick lengths that are about 2 inches (5 cm) apart so the chains do not tangle. Start with the shortest one and mix a thin chain with a pendant."),
    ],
    "anklets": [
        ("What size anklet should I buy?",
         "Measure around your ankle just above the bone and add 1 to 2 cm. Compare that number with the length in the listing, including any extender chain."),
        ("Can I wear an anklet in the shower?",
         "It is better to take it off. Water, soap and sweat can fade gold plating. Plain stainless steel holds up better if you want to keep it on."),
        ("Which ankle do you wear an anklet on?",
         "Either one. It is a personal choice."),
    ],
    "hair-clips": [
        ("Do claw clips work on short hair?",
         "Yes, for hair that reaches about the chin or longer. Use a small or medium clip, because large clips often slip out of short hair."),
        ("What size claw clip is best for thick hair?",
         "A large clip with long teeth holds thick hair best. Check the length in centimeters in the listing."),
        ("How do I stop a claw clip from slipping?",
         "Twist the hair before you clip it, and add a little texture spray or dry shampoo if your hair is very smooth."),
    ],
    "makeup-bags": [
        ("Does makeup count as a liquid in carry-on?",
         "Liquids, gels and creams do, such as foundation, mascara and lip gloss. Powders and solid lipstick usually do not. Check your airport's current rules."),
        ("What size makeup bag do I need for travel?",
         "Measure what you carry, such as a palette, brushes and a bottle, and compare it with the listed size in centimeters. A bag with compartments keeps small items in place."),
        ("Can I put my makeup bag in my carry-on?",
         "Yes. Keep the liquids that follow the 100 ml (3.4 oz) rule in one clear bag so you can take them out at security."),
    ],
    "gold-plated-vs-sterling-silver-jewelry": [
        ("Is gold plated jewelry worth it?",
         "For pieces you wear now and then, it can be. For everyday wear, sterling silver or stainless steel usually lasts longer."),
        ("How long does gold plating last?",
         "It depends on how thick the layer is and how you wear it. Water, sweat, perfume and rubbing wear it down faster."),
        ("Is sterling silver better than gold plated?",
         "For daily wear, usually yes. Sterling silver is solid metal that can be polished, while plating is a thin layer that can wear off."),
    ],
}
_art("is-aliexpress-jewelry-safe")["updated"] = "2026-12-24"
_art("gold-plated-vs-sterling-silver-jewelry")["updated"] = "2026-12-24"

import guides
guides.apply(ARTICLES)

# 2026-12-30: titles and wording matched to Search Console queries (28 days to 2026-12-27).
_art("aliexpress-size-chart-guide").update(
    title="AliExpress Size Chart Guide: cm to Inches | PickWise",
    desc="How to read an AliExpress size chart: where to measure, a cm to inches table, and why AliExpress sizes do not match one US size.",
    updated="2026-12-30")
_art("gold-plated-vs-sterling-silver-jewelry").update(
    title="Gold Plated vs Sterling Silver vs Vermeil | PickWise",
    desc="Gold plated vs sterling silver, and what gold over sterling silver (vermeil) means. How each one wears, tarnishes and reads on a listing.",
    updated="2026-12-30")
_insert("gold-plated-vs-sterling-silver-jewelry", "<h2>Gold plated vs stainless steel</h2>", """
<h2>What is gold over sterling silver?</h2>
<p>It is a sterling silver piece with a layer of gold on the outside. Ordinary gold plated jewelry often has brass or another base metal underneath, so the main difference is what you see when the gold wears off: silver, or a base metal.</p>
<p>In the US, a piece can be called <a href="https://www.law.cornell.edu/cfr/text/16/23.4" rel="noopener">vermeil</a> when the gold is at least 10 karat and at least 2.5 microns thick. A listing that only says "gold over silver" may have a thinner layer, so look for the thickness.</p>
<p><strong>Is 10k gold plated over sterling silver good?</strong> The 10k tells you how pure the gold layer is, about 41.7% gold. It does not tell you how thick the layer is. Thickness and how often you wear the piece matter more for how long the color lasts.</p>
""")

_art("does-gold-plated-jewelry-tarnish")["title"] = "Does Gold Plated Jewelry Tarnish? | PickWise"
