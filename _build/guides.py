# guides.py - full text of the buying guides rewritten on 2026-12-28. content.py calls apply() last.
D = '2026-12-28'
FTC='<a href="https://www.ecfr.gov/current/title-16/chapter-I/subchapter-B/part-23" rel="noopener">Federal Trade Commission guides</a>'
CPSC='<a href="https://www.cpsc.gov/FAQ/Jewelry" rel="noopener">Consumer Product Safety Commission</a>'
TAENK='<a href="https://taenk.dk/chemistry-test-jewelry" rel="noopener">Danish Consumer Council test</a>'


def apply(A):
    by = {a['slug']: a for a in A}
    by['is-aliexpress-jewelry-safe'].update(updated=D,
     desc='Some AliExpress jewelry is fine to wear and some is not. See what an independent test found, what a 925 stamp proves, and what to check on a listing.',
     lead='Some pieces are, some are not, and a listing alone cannot tell you which. Here is what you can check.',
     body=f'''
<h2>The short answer</h2>
<p>AliExpress jewelry is made and sold by many different sellers, so safety depends on the seller and the piece. The main concerns are nickel, which can cause a rash, and cadmium or lead, which you cannot see. A "925" stamp or the words "stainless steel" do not prove what a piece is made of.</p>
<p>Your risk is lower with a piece that names its exact metal and has recent buyer photos. Avoid cheap metal jewelry for children, new piercings and anyone with a nickel allergy. We have not lab tested any product on PickWise.</p>

<h2>What an independent test found</h2>
<p>In May 2025, a {TAENK} covered 23 low-cost pieces, 16 of them bought from online marketplaces.</p>
<table>
<thead><tr><th>What they checked</th><th>Result</th></tr></thead>
<tbody>
<tr><td>All 16 marketplace pieces</td><td>6 had high cadmium, released too much nickel, or both</td></tr>
<tr><td>Pieces sold as "925" silver</td><td>3, from Wish and eBay, were almost entirely cadmium</td></tr>
<tr><td>Lead</td><td>Only small traces, below the legal limit</td></tr>
<tr><td>The one AliExpress piece</td><td>Earrings listed as stainless steel. The post released too much nickel. No cadmium or lead problem</td></tr>
</tbody>
</table>
<p>One pair of earrings cannot tell you about every AliExpress seller. It does show that the metal named in a title can be a poor guide to how a piece behaves on skin.</p>

<h2>Does AliExpress sell real jewelry?</h2>
<p>Some listings claim solid sterling silver or gold. Many others are fashion jewelry, such as plated brass, alloy or stainless steel. The wording usually tells you which one the seller is claiming:</p>
<table>
<thead><tr><th>Words in the listing</th><th>What the seller is claiming</th></tr></thead>
<tbody>
<tr><td>S925, 925 sterling silver</td><td>Solid silver, 92.5% pure</td></tr>
<tr><td>Silver plated, silver color, silver tone</td><td>Another metal with a silver look</td></tr>
<tr><td>18K gold plated</td><td>A thin gold layer over another metal</td></tr>
<tr><td>Solid 14K or 18K gold</td><td>Gold all the way through. Be very careful if the price is low</td></tr>
<tr><td>Zircon, cubic zirconia, CZ</td><td>A man-made stone, not a diamond</td></tr>
</tbody>
</table>
<p>These are claims, not proof. For an expensive piece, buy where you can get a hallmark or certificate checked.</p>

<h2>Is AliExpress 925 silver real?</h2>
<p>It can be, but the stamp does not prove it. "925" means the metal is claimed to be 92.5% silver. US {FTC} say the word "sterling" should only be used at that level, but anyone can stamp a number on a cheap item.</p>
<ul>
<li>Check that the title, description and stamp photo agree.</li>
<li>Be careful when the price is far below similar sterling items.</li>
<li>If it matters to you, ask a local jeweler to test the piece.</li>
</ul>

<h2>Checklist: read a jewelry listing in 7 steps</h2>
<ol class="steps">
<li><strong>Find the exact metal.</strong> "316L stainless steel" or "S925" tells you more than "metal" or "alloy".</li>
<li><strong>Compare the title with the specifications.</strong> If the title says silver and the material line says zinc alloy or copper, believe the material line.</li>
<li><strong>For earrings, check the post.</strong> The hoop and the post can be different metals.</li>
<li><strong>Read the newest reviews first.</strong> Search them for "green", "rash", "itchy" and "faded".</li>
<li><strong>Look at buyer photos.</strong> They show the real color and size better than the seller's photos.</li>
<li><strong>Check the size in millimeters.</strong> Close-up photos make small pieces look large.</li>
<li><strong>Read the return terms for your country before you pay.</strong></li>
</ol>

<h2>Metal risks in cheap jewelry</h2>
<p>In the US, the {CPSC} says there are no mandatory federal requirements written specifically for jewelry. Children's jewelry must still meet the rules for children's products, which include lead limits.</p>
<ul>
<li>Do not give low-cost metal jewelry to young children, who may put it in their mouths.</li>
<li>Do not use it in a new or healing piercing.</li>
<li>Stop wearing a piece that irritates your skin, and ask a doctor if it does not clear up.</li>
</ul>
<p>If your skin itches or turns green, read <a href="jewelry-green-skin-nickel-allergy.html">does AliExpress jewelry turn your skin green</a>.</p>

<h2>Browse our jewelry picks</h2>
<p>We choose these from listing details and reviews, not hands-on testing. Use the checklist above on each one.</p>
<ul>
<li><a href="necklaces.html">Necklaces</a></li>
<li><a href="earrings.html">Earrings</a></li>
<li><a href="bracelets.html">Bracelets</a></li>
<li><a href="rings.html">Rings, with cleaning tips</a></li>
<li><a href="anklets.html">Anklets, with a measuring guide</a></li>
</ul>
<p>Next: <a href="gold-plated-vs-sterling-silver-jewelry.html">gold plated vs sterling silver</a> or <a href="does-stainless-steel-jewelry-rust.html">does stainless steel jewelry rust?</a></p>
''')
    rows=[(c,c/2.54) for c in range(60,121,2)]; h=16
    tr=''.join('<tr>'+''.join(f'<td>{rows[i][0]} cm</td><td>{rows[i][1]:.1f} in</td>' if i<len(rows) else '<td></td><td></td>' for i in (k,k+h))+'</tr>\n' for k in range(h))
    s=by['aliexpress-size-chart-guide']; b=s['body']
    b=b.replace('<h2>Why sizes differ</h2>','''<h2>The short answer</h2>
<p>Ignore the letter. Measure your bust, waist and hips in centimeters, then pick the row of that listing's own chart that fits your largest measurement. If you are between two sizes and the fabric does not stretch, take the larger one.</p>

<h2>Where to measure</h2>
<p><img src="where-to-measure.svg" alt="Body outline showing where to measure: bust at the fullest point, waist at the narrowest point, hips at the widest point" width="420" height="460" loading="lazy" style="max-width:100%;height:auto"></p>
<p>Keep the tape flat and level. It should be snug, not tight.</p>

<h2>Why sizes differ</h2>''',1)
    b=b.replace('<h2>Worked example</h2>',f'''<h2>Centimeters to inches</h2>
<p>Most charts are in centimeters. Find your number here, or divide centimeters by 2.54.</p>
<table>
<thead><tr><th>cm</th><th>inches</th><th>cm</th><th>inches</th></tr></thead>
<tbody>
{tr}</tbody>
</table>

<h2>Words you will see on a size chart</h2>
<table>
<thead><tr><th>Chart says</th><th>What to measure</th></tr></thead>
<tbody>
<tr><td>Bust or chest</td><td>Around the fullest part of your chest</td></tr>
<tr><td>Waist</td><td>Around the narrowest part of your middle</td></tr>
<tr><td>Hip</td><td>Around the widest part of your hips</td></tr>
<tr><td>Shoulder</td><td>Across the back, from one shoulder seam to the other</td></tr>
<tr><td>Sleeve</td><td>From the shoulder seam to the cuff</td></tr>
<tr><td>Length</td><td>Usually from the top of the shoulder, or the waistband, to the hem</td></tr>
</tbody>
</table>
<p>Some charts measure a garment lying flat, for example "bust 45 cm". Double a flat width before you compare it with your body.</p>

<h2>Worked example</h2>''',1)
    b=b.replace('<a href="skirts.html">skirts</a> on','<a href="skirts.html">skirts</a>, <a href="knitwear.html">knitwear</a> and <a href="activewear.html">activewear</a> on')
    s.update(body=b,updated=D,desc='Measure your bust, waist and hips, convert cm to inches with the table, and match them to the size chart on the AliExpress listing.')
    new=dict(slug='does-stainless-steel-jewelry-rust',parent='jewelry',crumb='Does stainless steel jewelry rust?',
     title='Does Stainless Steel Jewelry Rust or Tarnish? | PickWise',
     desc='Stainless steel jewelry resists rust but is not rust proof. See what damages it, how 304 and 316L differ, and how to clean and store it.',
     h1='Does stainless steel jewelry rust or tarnish?',lead='Rarely, with normal care. Salt, chlorine and worn plating cause most of the trouble.',updated=D,body='''
<h2>The short answer</h2>
<p>Stainless steel resists rust, but it is not rust proof. Chromium in the steel forms a very thin protective layer on the surface. Salt water and chlorine can break through that layer and leave small rust spots or pits. It does not tarnish the way silver does.</p>
<p>If a gold-colored steel piece changes color, the plating may be wearing off rather than the steel rusting.</p>

<h2>Rust, tarnish or worn plating?</h2>
<table>
<thead><tr><th>What you see</th><th>Likely cause</th><th>What to do</th></tr></thead>
<tbody>
<tr><td>Small orange or brown spots</td><td>Rust, often after salt water or chlorine</td><td>Clean gently and dry. Deep pits will not polish out</td></tr>
<tr><td>Gold color fading to silver</td><td>The gold layer is wearing off</td><td>Cleaning will not bring it back</td></tr>
<tr><td>Dull, cloudy film</td><td>Soap, lotion or sweat</td><td>Wash with mild soap, rinse and dry</td></tr>
<tr><td>Green mark on your skin</td><td>Usually copper, so the piece may not be plain steel</td><td><a href="jewelry-green-skin-nickel-allergy.html">Read about green marks</a></td></tr>
</tbody>
</table>

<h2>304 or 316L: which is better?</h2>
<p>Both are common stainless steels. 316 also contains molybdenum, which makes it hold up better against chlorides such as salt (<a href="https://bssa.org.uk/bssa_articles/3-an-introduction-to-the-corrosion-resistance-of-stainless-steels/" rel="noopener">British Stainless Steel Association</a>). The "L" means low carbon.</p>
<ul>
<li><strong>304</strong> is fine for everyday wear if you keep it dry.</li>
<li><strong>316L</strong> is the better choice if you sweat a lot or live near the sea.</li>
</ul>
<p>Neither one is immune. Stainless steel can still pit in water that contains chlorides (<a href="https://worldstainless.org/about-stainless/properties/corrosion-properties/" rel="noopener">worldstainless</a>).</p>

<h2>Can you wear it in water?</h2>
<table>
<thead><tr><th>Where</th><th>Plain stainless steel</th><th>Gold-plated steel</th></tr></thead>
<tbody>
<tr><td>Washing hands</td><td>Fine. Dry it after</td><td>Better to take it off</td></tr>
<tr><td>Shower</td><td>Usually fine. Soap can leave a film</td><td>Take it off</td></tr>
<tr><td>Pool or hot tub</td><td>Take it off</td><td>Take it off</td></tr>
<tr><td>Sea</td><td>Take it off, or rinse in fresh water and dry at once</td><td>Take it off</td></tr>
</tbody>
</table>
<p>"Waterproof" on a listing is the seller's word. We have not tested it.</p>

<h2>How to clean stainless steel jewelry</h2>
<ol class="steps">
<li>Mix a little mild dish soap with warm water.</li>
<li>Wipe the piece with a soft cloth. Use a soft toothbrush for chains.</li>
<li>Rinse in clean water.</li>
<li>Dry it fully, including the clasp and links.</li>
<li>Store it in a dry pouch, away from other metal pieces that can scratch it.</li>
</ol>
<p>Do not use bleach, chlorine cleaners or steel wool. Rub plated pieces as little as possible.</p>

<h2>Is it safe for sensitive skin?</h2>
<p>Stainless steel contains nickel. Grades such as 316L usually hold on to it well, so many people with sensitive skin can wear them (<a href="https://myhealth.alberta.ca/Health/Pages/conditions.aspx?hwid=sta123185" rel="noopener">Alberta Health</a>). The label is not a guarantee, though. In a 2025 <a href="https://taenk.dk/chemistry-test-jewelry" rel="noopener">Danish Consumer Council test</a>, one pair of earrings sold as stainless steel released more nickel than EU rules allow.</p>
<p>If nickel gives you a rash, ask a doctor what is safe for you. This page is general information, not medical advice.</p>

<h2>What to check on a listing</h2>
<ul>
<li>The grade: "316L stainless steel" is clearer than "steel" or "titanium steel".</li>
<li>The finish: plain steel keeps its color. Gold-colored steel is coated.</li>
<li>Recent reviews that mention "rust", "faded" or "shower".</li>
</ul>
<p>Browse <a href="necklaces.html">necklaces</a>, <a href="bracelets.html">bracelets</a>, <a href="earrings.html">earrings</a>, <a href="rings.html">rings</a> and <a href="anklets.html">anklets</a>, or read <a href="is-aliexpress-jewelry-safe.html">is AliExpress jewelry safe?</a></p>
''')
    A.append(new)

    # ---- study of 50 "925 silver" listings, data in silver-listings-2026-12-28.csv
    A.append(dict(slug='aliexpress-925-silver-listings-checked',parent='jewelry',crumb='50 silver listings checked',
     title='We Checked 50 AliExpress 925 Silver Listings | PickWise',
     desc='We read 50 AliExpress listings sold as 925 silver. 44 said they had a certificate, but only 9 gave a certificate number. See what to check.',
     h1='We checked 50 AliExpress 925 silver listings: what they show',
     lead='Most listings say "silver" and "certificate". Few give a number you could check.',updated=D,body=f'''
<h2>The short answer</h2>
<p>A listing cannot prove that a piece is real silver. We read 50 AliExpress listings with "925" in the title on 28 December 2026. <strong>44 of 50 said they had a certificate, but only 9 gave a certificate number.</strong> We did not buy or test any of the pieces, so this page does not say which ones are real.</p>

<h2>What the 50 listings said</h2>
<table>
<thead><tr><th>In the listing details</th><th>Listings</th><th>Share</th></tr></thead>
<tbody>
<tr><td>Metal type is "silver"</td><td>47 of 50</td><td>94%</td></tr>
<tr><td>Says it has a certificate</td><td>44 of 50</td><td>88%</td></tr>
<tr><td>Metal stamp is "925, Sterling"</td><td>37 of 50</td><td>74%</td></tr>
<tr><td>Gives a certificate number</td><td>9 of 50</td><td>18%</td></tr>
</tbody>
</table>

<h2>Three things that did not add up</h2>
<ul>
<li><strong>Certificate numbers that are not numbers.</strong> Eight listings filled in that box with something else, such as "item", "original design", "/" or the product name.</li>
<li><strong>"No certificate", but a certificate type.</strong> Six listings said they had no certificate. Five of them still named a certificate type.</li>
<li><strong>Silver in the title, "None" in the details.</strong> Three listings with "925" in the title gave "None" as the metal type.</li>
</ul>
<p>These can be simple form mistakes. They do not prove that a piece is fake, but they show why the details box is weak evidence.</p>

<h2>Results by type</h2>
<table>
<thead><tr><th>Type</th><th>Listings</th><th>925 stamp listed</th><th>Certificate number</th></tr></thead>
<tbody>
<tr><td>Rings</td><td>13</td><td>9</td><td>4</td></tr>
<tr><td>Earrings</td><td>13</td><td>9</td><td>3</td></tr>
<tr><td>Necklaces</td><td>12</td><td>8</td><td>1</td></tr>
<tr><td>Bracelets</td><td>12</td><td>11</td><td>1</td></tr>
</tbody>
</table>
<p>The groups are small, so do not read much into the differences between them.</p>

<h2>What 925 should mean</h2>
<p>925 means 92.5% silver. In the US, the {FTC} say "sterling silver" should only be used for metal that is at least 925 parts silver per 1,000. A stamp or a listing is still the seller's claim. An independent {TAENK} covers what a lab found in low-cost jewelry, and we explain it in <a href="is-aliexpress-jewelry-safe.html">is AliExpress jewelry safe?</a></p>

<h2>How to use this when you shop</h2>
<ol>
<li>Open the specifications and compare them with the title. Skip the listing if they disagree.</li>
<li>If a certificate matters to you, ask the seller for its number and who issued it before you order.</li>
<li>Check what the certificate covers. On moissanite jewelry it may be about the stone, not the silver.</li>
<li>Look for buyer photos that show the stamp, and read the low-star reviews.</li>
<li>For an expensive piece, have a jeweler test it while you can still return it.</li>
</ol>

<h2>How we did it</h2>
<ul>
<li>We searched AliExpress for 925 sterling silver rings, earrings, necklaces and bracelets.</li>
<li>We took the first listings in AliExpress's own order with "925" or "S925" in the title that matched the type: 50 in total.</li>
<li>We read the specifications of each one on 28 December 2026, from Morocco, with the help of an AI tool to collect and count the details.</li>
<li>A certificate number counted if it had at least six digits in a row. One of the nine starts with "GRA", a name we saw on moissanite listings, so it may be about the stone.</li>
</ul>
<p><strong>Limits:</strong> 50 listings is a small sample, search results differ by country, and sellers can edit a listing at any time. We did not check stamps in photos, contact sellers or verify certificates.</p>
<p>You can <a href="silver-listings-2026-12-28.csv">download the data (CSV)</a>. We left out listing numbers so that no seller is singled out.</p>

<p>Next: <a href="gold-plated-vs-sterling-silver-jewelry.html">gold plated vs sterling silver</a>, or browse <a href="rings.html">rings</a>, <a href="earrings.html">earrings</a>, <a href="necklaces.html">necklaces</a> and <a href="bracelets.html">bracelets</a>.</p>
'''))

    JM='<a href="https://www.jewelersmutual.com/resources/individuals/gold/does-gold-plated-jewelry-tarnish" rel="noopener">Jewelers Mutual</a>'
    JMC='<a href="https://www.jewelersmutual.com/resources/individuals/cleaning/how-to-clean-gold-plated-jewelry" rel="noopener">Jewelers Mutual cleaning guide</a>'
    CFR='<a href="https://www.law.cornell.edu/cfr/text/16/23.3" rel="noopener">US Federal Trade Commission guides</a>'
    VER='<a href="https://www.law.cornell.edu/cfr/text/16/23.4" rel="noopener">2.5 microns</a>'
    A.append(dict(slug='does-gold-plated-jewelry-tarnish',parent='jewelry',crumb='Does gold plated jewelry tarnish?',
     title='Does Gold Plated Jewelry Tarnish? How Long It Lasts | PickWise',
     desc='Yes, gold plated jewelry can tarnish once the thin gold layer wears. See why it happens, how to slow it down and how to clean it safely.',
     h1='Does gold plated jewelry tarnish?',lead='Yes, with time. The metal under the gold is usually what changes color.',updated=D,body=f'''
<h2>The short answer</h2>
<p>Gold plated jewelry can tarnish. The gold layer is thin, and friction or chemicals wear it away. The metal underneath then meets air and moisture and changes color. {JM}, a jewelry insurer, says plated pieces generally last several years with proper care.</p>

<h2>Tarnish or worn plating?</h2>
<table>
<thead><tr><th>What you see</th><th>Likely cause</th><th>Can you fix it at home?</th></tr></thead>
<tbody>
<tr><td>Dull film, color still even</td><td>Lotion, soap or light tarnish</td><td>Often, with a gentle clean</td></tr>
<tr><td>Dark, brown or green patches</td><td>Copper or brass showing through</td><td>Only partly. The gold is worn there</td></tr>
<tr><td>Silver-colored patches on edges</td><td>Steel or silver showing through</td><td>No. It needs new plating</td></tr>
</tbody>
</table>

<h2>What makes it wear faster</h2>
<ul>
<li><strong>Friction:</strong> rings and bracelets rub against things more than earrings do.</li>
<li><strong>Sweat and water:</strong> take pieces off for workouts, showers and swimming.</li>
<li><strong>Chemicals:</strong> chlorine, bleach and harsh cleaners damage the layer.</li>
</ul>

<h2>How thick is the gold?</h2>
<p>Thicker gold takes longer to wear through. These are the minimum thicknesses in the {CFR}:</p>
<table>
<thead><tr><th>Term</th><th>Minimum gold layer</th></tr></thead>
<tbody>
<tr><td>Gold plated or gold electroplate</td><td>0.175 microns</td></tr>
<tr><td>Heavy gold electroplate</td><td>2.5 microns</td></tr>
<tr><td>Vermeil, over sterling silver</td><td>{VER}</td></tr>
</tbody>
</table>
<p>So the vermeil minimum is about 14 times thicker than the basic plating minimum. These are US guides. Sellers in other countries may use the words more loosely, so look for a number in microns on the listing.</p>

<h2>How to clean it</h2>
<ol>
<li>Mix a few drops of mild dish soap into warm water.</li>
<li>Soak the piece for a few minutes. Do not leave pearls or opals to soak.</li>
<li>Brush it gently with a soft brush.</li>
<li>Rinse, then dry it at once with a soft, lint-free cloth.</li>
</ol>
<p>The {JMC} says to avoid baking soda, vinegar, hydrogen peroxide, bleach and ammonia. Polishing can lift light tarnish, but it will not bring back gold that has worn off. A jeweler can plate the piece again.</p>

<h2>How to make it last</h2>
<ul>
<li>Put on perfume and lotion first, and jewelry last.</li>
<li>Wipe the piece with a soft, dry cloth after you wear it.</li>
<li>Store each piece separately in a dry place.</li>
</ul>

<h2>What to check before you buy</h2>
<ul>
<li>The metal under the gold: stainless steel resists rust, while brass and copper tarnish more easily.</li>
<li>A thickness in microns. If there is none, expect a thin layer.</li>
<li>Buyer photos taken after some weeks of wear. "Tarnish free" is only the seller's claim.</li>
</ul>
<p>For daily wear, plain stainless steel has no gold layer to lose. See <a href="does-stainless-steel-jewelry-rust.html">does stainless steel jewelry rust?</a>, compare metals in <a href="gold-plated-vs-sterling-silver-jewelry.html">gold plated vs sterling silver</a>, or browse <a href="necklaces.html">necklaces</a>, <a href="rings.html">rings</a> and <a href="bracelets.html">bracelets</a>. If your skin turns green, read <a href="jewelry-green-skin-nickel-allergy.html">why jewelry turns skin green</a>.</p>
'''))

    by = {a['slug']: a for a in A}
    def sub(slug, *pairs):
        b = by[slug]['body']
        for old, new_ in pairs:
            assert b.count(old) == 1, (slug, old, b.count(old))
            b = b.replace(old, new_)
        by[slug].update(body=b, updated=D)
    sub('gold-plated-vs-sterling-silver-jewelry',
        ('<p>Standards for words like vermeil and gold filled differ between countries.', f'<p>In the US, the {CFR} set minimums for these words. For example, basic gold plating needs 0.175 microns of gold and vermeil needs {VER}. Other countries have different rules.'),
        ('but a stamp alone does not prove the metal.', 'but a stamp alone does not prove the metal. In <a href="aliexpress-925-silver-listings-checked.html">50 silver listings we checked</a>, only 9 gave a certificate number.'),
        ('<p>Words like "tarnish free" are', '<p>Read more: <a href="does-gold-plated-jewelry-tarnish.html">does gold plated jewelry tarnish?</a></p>\n<p>Words like "tarnish free" are'))
    sub('aliexpress-size-chart-guide',
        ('It should be snug, not tight.', 'It should be <a href="https://pubs.nmsu.edu/_c/C220/" rel="noopener">snug, not tight</a>, says New Mexico State University\'s measuring guide. Use a tape that does not stretch.'))
    sub('is-aliexpress-jewelry-safe',
        ('<p>Next: <a href="gold-plated', '<p>We also read <a href="aliexpress-925-silver-listings-checked.html">50 AliExpress listings sold as 925 silver</a>. Only 9 gave a certificate number.</p>\n<p>Next: <a href="gold-plated'))
    sub('does-stainless-steel-jewelry-rust',
        ('Cleaning will not bring it back', 'Cleaning will not bring it back. <a href="does-gold-plated-jewelry-tarnish.html">More on worn plating</a>'))
