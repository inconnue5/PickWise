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
