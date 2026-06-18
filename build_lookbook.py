# -*- coding: utf-8 -*-
import base64, os

LIST = r"C:\Users\User\family-center\listing"
OUT  = r"C:\Users\User\family-center\family-center-business-plan.html"

def b64(name):
    with open(os.path.join(LIST, name), "rb") as f:
        return "data:image/jpeg;base64," + base64.b64encode(f.read()).decode()

# (photo, eyebrow, title, what-goes-here)
spaces = [
 ("photo_06.jpg","THE DESTINATION","A panoramic family house in Zdanec",
  "Three floors and a rooftop terrace on a Karpoš hillside with open city and mountain views. Five parking spaces and a private gated garden. The kind of place families plan a whole afternoon around, not just a quick stop."),
 ("photo_09.jpg","GROUND FLOOR","Café, concept shop & market hall",
  "The big open hall with warm hardwood and classical white paneling becomes the heart: a specialty coffee bar, light-wood café tables, low shelving with wooden toys, books and local art on consignment, and room to clear for weekend markets and small events."),
 ("photo_07.jpg","GARDEN ROOM","Family café & reading nook",
  "Floor-to-ceiling glass, marble light and a direct view over the city. Soft seating, a little library, board games and filter coffee. Where parents actually relax while the little ones are within sight."),
 ("photo_03.jpg","FIRST FLOOR","Playrooms & art studio",
  "A second large open floor, divisible into age-zoned playrooms (toddlers / 3-6 / 6+) and a messy-friendly art studio with easels, a clay table and a wall for the kids' own exhibitions. Sliding glass partitions keep it flexible for parties and workshops."),
 ("photo_01.jpg","TOP FLOOR & ROOF","Planetarium & stargazing terrace",
  "The best view in the house. A dome planetarium and a STEM corner inside; a stargazing terrace outside. This is the signature room and the strongest grant hook (science education funders love it)."),
 ("photo_10.jpg","THE KITCHEN","Your partner's café-restaurant base",
  "Already fully equipped. Your partner installs his food, drinks and alcohol service straight in, with the 'trip to Europe' menu. No kitchen build-out needed, which is a major saving."),
 ("photo_05.jpg","THE GARDEN","Outdoor café, kids' garden & summer events",
  "Manicured lawn, mature trees and paved paths. Outdoor café seating, a little growing garden for nature workshops, and the natural home for summer markets and open-air family days."),
 ("photo_04.jpg","ENTRANCE GALLERY","Welcome & local-art wall",
  "The stone-and-marble corridor becomes the first impression: a rotating wall of local artists' work (for sale on consignment) and the founding-members' honour wall."),
 ("photo_02.jpg","ARRIVALS","Covered carport, courtyard & parking",
  "Covered drop-off for prams and car seats, a paved courtyard for outdoor seating, and five parking spaces, which almost no city venue in Skopje can offer families."),
 ("photo_11.jpg","FINISHED THROUGHOUT","Family & baby-care ready",
  "Marble bathrooms already done on every floor. Add changing tables and a quiet nursing corner and the place is genuinely parent-friendly from day one."),
 ("photo_08.jpg","PRIVATE & SAFE","Gated, secure, peace of mind",
  "Fully walled and gated with a single controlled entrance. For a children's venue, safety and a contained outdoor area are not a nice-to-have, they are the product."),
]

floors = [
 ("Roof + top floor","Planetarium, STEM corner, stargazing terrace, view event space","#2E4057"),
 ("Second floor","Founding-members family lounge: football table, ping-pong, arcades, music, kitchenette","#4A6670"),
 ("First floor","Playrooms by age + art studio + party / workshop rooms","#6B8F71"),
 ("Ground floor + garden","Café-restaurant, concept shop, art gallery, outdoor terrace","#C17A54"),
]

prompts = [
 ("Café & concept shop (from the ground-floor hall)",
  "Interior photo of a large open-plan room with warm dark hardwood floors, white classical wall panelling and columns, a coffered ceiling and big windows. Reimagined as a bright Scandinavian family cafe and concept shop: a specialty coffee bar in light oak, small cafe tables, low wooden shelving displaying wooden toys, books and local art, hanging plants, warm pendant lighting, a few parents with young children, cosy Nordic atmosphere, soft natural daylight, editorial interior photography, photorealistic."),
 ("Playroom & art studio (from the first-floor hall)",
  "Interior photo of a large open hardwood-floored room with white panelled walls, transformed into a bright children's playroom and art studio: soft foam play shapes and a small climbing structure in one zone, child-height art tables with easels and paint, a wall pinned with children's drawings, light wood furniture, sage-green and warm-terracotta accents, large windows, joyful but calm Scandinavian design, photorealistic."),
 ("Planetarium & lounge (top floor with the view)",
  "Interior photo of a top-floor room with panoramic city and mountain views through large glass, transformed into a small family planetarium: a white dome projector in the centre showing stars on a darkened ceiling, soft floor cushions and bean bags, a STEM corner with telescopes and models, warm low lighting, families with children lying back looking up, wonder and cosiness, photorealistic."),
 ("Garden café (from the side garden)",
  "Photo of a private landscaped garden with mature pine trees, manicured lawn and paved paths, set up as an outdoor family cafe: light wooden tables and benches with linen cushions, a small kids' growing garden with raised beds, string lights, parasols, a summer afternoon, children playing on the lawn, warm and welcoming, photorealistic."),
 ("Garden lounge reading room (from the marble glass room)",
  "Interior photo of a bright room with floor-to-ceiling glass overlooking a city view and white marble floors, turned into a family reading lounge: low soft sofas, a small children's library with rounded wooden shelves, board games, a filter-coffee station, plants, warm textiles softening the marble, calm and airy Nordic feel, photorealistic."),
]

CSS = """
* { box-sizing: border-box; margin: 0; padding: 0; -webkit-print-color-adjust: exact; print-color-adjust: exact; }
@page { margin: 12mm; }
@media print { body { background:#fff; } .hero{ padding:40px 22px 30px; } .space,.card,.prompt,.cols>div,.floors{ break-inside:avoid; page-break-inside:avoid; } h2{ break-after:avoid; page-break-after:avoid; } }
body { font-family: -apple-system, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif;
  color: #2b2b28; background: #f6f3ee; line-height: 1.55; }
.wrap { max-width: 1040px; margin: 0 auto; padding: 0 22px 80px; }
.hero { background: #2E4057; color: #f6f3ee; padding: 56px 22px 48px; text-align: center; }
.hero .eyebrow { letter-spacing: 3px; font-size: 12px; text-transform: uppercase; color: #C9A98C; }
.hero h1 { font-size: 38px; font-weight: 800; margin: 12px 0 8px; line-height: 1.1; }
.hero p { font-size: 17px; max-width: 720px; margin: 6px auto 0; opacity: .9; }
.facts { display: flex; flex-wrap: wrap; justify-content: center; gap: 26px; margin-top: 30px; }
.facts div { text-align: center; }
.facts b { display: block; font-size: 22px; color: #fff; }
.facts span { font-size: 12px; text-transform: uppercase; letter-spacing: 1px; color: #C9A98C; }
h2 { font-size: 26px; color: #2E4057; margin: 46px 0 6px; font-weight: 800; }
h2 .num { color: #C17A54; }
.lead { color: #5b5b54; margin-bottom: 18px; font-size: 16px; }
.card { background: #fff; border-radius: 14px; padding: 22px 24px; margin: 16px 0;
  box-shadow: 0 1px 3px rgba(0,0,0,.06); }
.flag { border-left: 4px solid #C17A54; background: #fbf0e8; padding: 14px 18px; border-radius: 8px; margin: 12px 0; }
.flag b { color: #a85a32; }
.space { display: grid; grid-template-columns: 1fr 1fr; gap: 0; background: #fff;
  border-radius: 14px; overflow: hidden; margin: 18px 0; box-shadow: 0 1px 4px rgba(0,0,0,.07); }
.space img { width: 100%; height: 100%; min-height: 240px; object-fit: cover; display: block; }
.space .meta { padding: 26px 28px; align-self: center; }
.space:nth-child(even) .imgwrap { order: 2; }
.space .eyebrow { letter-spacing: 2px; font-size: 11px; text-transform: uppercase; color: #C17A54; font-weight: 700; }
.space h3 { font-size: 21px; color: #2E4057; margin: 6px 0 10px; }
.space p { font-size: 15px; color: #555; }
.floors { margin: 18px 0; }
.floor { display: flex; align-items: center; color: #fff; padding: 16px 22px; }
.floor b { width: 200px; font-size: 15px; flex-shrink: 0; }
.floor span { font-size: 14px; opacity: .95; }
table { width: 100%; border-collapse: collapse; margin: 8px 0 4px; font-size: 15px; }
th, td { text-align: left; padding: 9px 12px; border-bottom: 1px solid #eee; }
th { color: #2E4057; font-size: 12px; text-transform: uppercase; letter-spacing: .5px; }
td.n { text-align: right; font-variant-numeric: tabular-nums; }
.tot td { font-weight: 700; border-top: 2px solid #2E4057; border-bottom: none; }
.cols { display: grid; grid-template-columns: 1fr 1fr; gap: 16px; }
.pill { display: inline-block; background: #6B8F71; color: #fff; font-size: 12px; font-weight: 700;
  padding: 3px 10px; border-radius: 20px; margin-bottom: 8px; }
.prompt { background: #2b2b28; color: #e8e4dd; border-radius: 10px; padding: 14px 16px; margin: 10px 0;
  font-family: 'SF Mono', Consolas, monospace; font-size: 12.5px; line-height: 1.5; }
.prompt .h { color: #C9A98C; font-weight: 700; display: block; margin-bottom: 6px; font-family: inherit; }
ul { margin: 6px 0 6px 20px; } li { margin: 4px 0; font-size: 15px; }
.foot { text-align: center; color: #999; font-size: 12px; margin-top: 50px; }
@media (max-width: 720px){ .space, .cols { grid-template-columns: 1fr; } .floor b { width: 130px; } }
"""

def space_html(p):
    img, eb, title, desc = p
    return f"""<div class="space">
      <div class="imgwrap"><img src="{b64(img)}" alt="{title}"></div>
      <div class="meta"><div class="eyebrow">{eb}</div><h3>{title}</h3><p>{desc}</p></div>
    </div>"""

floors_html = "".join(
    f'<div class="floor" style="background:{c}"><b>{n}</b><span>{d}</span></div>'
    for n,d,c in floors)

prompts_html = "".join(
    f'<div class="prompt"><span class="h">{h}</span>{t}</div>' for h,t in prompts)

html = f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Family Cultural Center — Business Plan</title><style>{CSS}</style></head><body>
<div class="hero">
  <div class="eyebrow">Business Plan & Design Vision</div>
  <h1>A Family Cultural Center in Skopje</h1>
  <p>A bright, Northern-European-style place where families with kids spend the whole afternoon: play, art, a planetarium, a concept shop, and a café that feels like a small trip across Europe.</p>
  <div class="facts">
    <div><b>900 m&sup2;</b><span>3 floors + roof</span></div>
    <div><b>Zdanec, Karpoš</b><span>panoramic Skopje</span></div>
    <div><b>5</b><span>parking spaces</span></div>
    <div><b>&euro;3,900<small>/mo</small></b><span>listed rent</span></div>
  </div>
</div>
<div class="wrap">

<h2><span class="num">01</span> &nbsp;The idea in one paragraph</h2>
<div class="card lead">
Take one of the most beautiful houses in Skopje and turn it into a family destination that doesn't exist here yet: the feel of a Copenhagen or Amsterdam family spot, under one roof. Ground floor is a café-restaurant and a concept shop of things you can't find locally. The middle floors are playrooms and an art studio. The top floor, with the best view in the house, holds a planetarium and a founding-members' family lounge. The garden carries it outdoors in summer. Two engines run it: a commercial company (the café, shop and paid events) that pays the bills, and a non-profit association (the public, educational and cultural programming) that the grants fund.
</div>

<div class="flag"><b>Two numbers to confirm before anything else.</b> The listing shows <b>&euro;3,900/month</b> (reduced from &euro;5,500), not the &euro;2,900 mentioned earlier — that &euro;1,000/month gap is &euro;12,000/year, so confirm which is real. And the house uses <b>electric heating</b> across 900 m². In a Skopje winter that is the single most dangerous line in the budget; ask the landlord for the last 12 months of bills before you sign.</div>

<h2><span class="num">02</span> &nbsp;The building becomes the vision</h2>
<p class="lead">These are the real rooms of the house, each mapped to what it becomes. The bones are already done — hardwood floors, an equipped kitchen, finished marble bathrooms, landscaped garden — so this is furnishing and fit-out, not renovation.</p>
{''.join(space_html(p) for p in spaces)}

<h2><span class="num">03</span> &nbsp;Floor by floor</h2>
<div class="card" style="padding:14px"><div class="floors">{floors_html}</div>
<p style="font-size:14px;color:#777;margin-top:10px">Open the ground floor and garden first, then grow upward into the playrooms and the planetarium as revenue and grants come in. 900 m² is far too much to fit out at once; phasing is the plan, not a compromise.</p></div>

<h2><span class="num">04</span> &nbsp;Who it's for & why it works here</h2>
<div class="cols">
<div class="card"><div class="pill">The market</div>
<ul><li>Young families in Karpoš, Aerodrom, Taftalidze, Kapištec, plus the expat and diplomatic crowd.</li>
<li>Skopje has utilitarian birthday-party playrooms, but nothing design-led and integrated.</li>
<li>A warm indoor destination is exactly what parents crave through a five-month winter.</li>
<li>Five parking spots and a private gated garden: almost no city venue offers this.</li></ul></div>
<div class="card"><div class="pill">The edge</div>
<ul><li>Premium, photogenic, and genuinely educational (planetarium + art + play).</li>
<li>A café-restaurant run by an experienced partner, not a hobby coffee corner.</li>
<li>Products families can't find anywhere else in the city.</li>
<li>A founding-members club that turns customers into a community.</li></ul></div>
</div>

<h2><span class="num">05</span> &nbsp;How the money works</h2>
<p class="lead">At a mature, busy run-rate (your figures: &euro;800/day food &amp; drink, &euro;200/day shop, &euro;1,500/month events), open ~26 days a month.</p>
<div class="cols">
<div class="card"><div class="pill">Monthly revenue</div>
<table>
<tr><th>Line</th><th class="n">&euro; / month</th></tr>
<tr><td>Food &amp; drink</td><td class="n">20,800</td></tr>
<tr><td>Concept shop</td><td class="n">5,200</td></tr>
<tr><td>Events</td><td class="n">1,500</td></tr>
<tr class="tot"><td>Total sales</td><td class="n">27,500</td></tr>
</table></div>
<div class="card"><div class="pill">Monthly costs</div>
<table>
<tr><th>Line</th><th class="n">&euro; / month</th></tr>
<tr><td>Cost of goods (~35%)</td><td class="n">9,500</td></tr>
<tr><td>Rent</td><td class="n">3,900</td></tr>
<tr><td>Staff (6 &times; &euro;500)</td><td class="n">3,000</td></tr>
<tr><td>Utilities + heating*</td><td class="n">1,500</td></tr>
<tr class="tot"><td>Combined monthly profit</td><td class="n">~9,600</td></tr>
</table></div>
</div>
<div class="flag"><b>The one variable that decides your share:</b> who keeps the food &amp; drink revenue? If you and your partner run one combined business, you split the ~&euro;9,600/month. If he runs the café as his own and pays the center rent or a percentage, your side lives on events + shop + memberships + his rent, which is thinner. Define this deal before you sign anything; it moves your income more than any grant. <br><small>* Electric heat on 900 m² could push winter months well above this. Break-even is roughly &euro;13,000&ndash;14,000/month in sales; the figures above are a mature run-rate to ramp into, not month one.</small></div>

<h2><span class="num">06</span> &nbsp;What it costs to open, and how it's paid</h2>
<div class="cols">
<div class="card"><div class="pill">One-time setup</div>
<table>
<tr><td>Furniture &amp; fit-out (phased)</td><td class="n">10,000</td></tr>
<tr><td>Planetarium + STEM (phase 2)</td><td class="n">8,000</td></tr>
<tr><td>Opening inventory</td><td class="n">2,000</td></tr>
<tr><td>Permits, registration, legal</td><td class="n">3,000</td></tr>
<tr class="tot"><td>Setup (the kitchen is already done)</td><td class="n">~23,000</td></tr>
</table></div>
<div class="card"><div class="pill">Where the capital comes from</div>
<table>
<tr><td>Founding members (200 &times; &euro;400)</td><td class="n">80,000</td></tr>
<tr><td>You + partner</td><td class="n">30,000</td></tr>
<tr><td>Japan GGP (equipment + dome)</td><td class="n">60,000&ndash;80,000</td></tr>
<tr><td>Crowdfunding (the planetarium story)</td><td class="n">+</td></tr>
</table></div>
</div>
<p class="lead" style="margin-top:14px">The build is small because the house is already finished. The real capital story is the <b>founding-member pre-sale</b>: 200 families at &euro;400 is &euro;80,000, which on its own funds the entire launch. Selling those memberships is the single thing to prove first. One caution: &euro;400 for "forever" gives away future recurring revenue, so the monthly credits should carry a small ongoing fee, or the lounge becomes a cost center after year one.</p>

<h2><span class="num">07</span> &nbsp;The funding strategy</h2>
<div class="card">
<p style="margin-bottom:10px">Grants do not pay rent or the commercial build. Their job is to fund the <b>association's</b> side: the planetarium and STEM equipment, and the free, public, educational programming. Keep the café and shop inside the company and out of every grant budget. From the 54-opportunity tracker, the realistic order is:</p>
<ul>
<li><b>Japan GGP</b> (rolling, &euro;60&ndash;80k) &mdash; your top capital target for the planetarium and play equipment. Apply through the association; email the Skopje embassy now.</li>
<li><b>Crowdfunding (InspireMe.Fund)</b> &mdash; a "help us build the planetarium" campaign tied to founding-member perks.</li>
<li><b>Balkan Trust for Democracy</b> (rolling, low-friction) and <b>GEF Small Grants</b> (deadline ~10 Aug) for community and nature-education programs.</li>
<li><b>Heartefact Culture for Development</b>, <b>FOSM</b>, <b>Foundation Telekom</b> &mdash; get on the lists for the next windows.</li>
<li>Prepare now for the <b>Q1 2027 wave</b>: Erasmus+, Creative Europe, IFCD, Western Balkans Fund, City of Skopje, Skopje 2028, Ministry of Culture.</li>
</ul></div>

<h2><span class="num">08</span> &nbsp;Structure, risks & the path</h2>
<div class="cols">
<div class="card"><div class="pill">Set it up like this</div>
<ul><li><b>Association (Здружение)</b> receives grants, runs the public programming. Register now to start the eligibility clock.</li>
<li><b>Company (ДООЕЛ)</b> signs the lease, runs the café, shop and paid events with your partner.</li>
<li>Negotiate a <b>5-year lease</b> + a rent-free fit-out period; confirm the heating bills.</li></ul></div>
<div class="card"><div class="pill">Watch these</div>
<ul><li><b>Heating</b> on 900 m² electric &mdash; the biggest opex risk. Verify before signing.</li>
<li><b>The &euro;3,900 vs &euro;2,900</b> question &mdash; &euro;12k/year.</li>
<li><b>Selling 200 memberships</b> &mdash; the whole capital plan rests on it; test it with pop-ups first.</li>
<li><b>The partner F&amp;B deal</b> &mdash; combined vs tenant.</li></ul></div>
</div>
<div class="card" style="margin-top:6px"><div class="pill">The path</div>
<ul>
<li><b>Now:</b> register the association; confirm rent + heating; agree the partner deal; run 2&ndash;3 pop-up family days to test demand and start the founding-member list.</li>
<li><b>Months 1&ndash;3:</b> pre-sell founding memberships; email Japan GGP; sign the lease with a fit-out concession; open the ground floor + garden café.</li>
<li><b>Months 3&ndash;9:</b> open the playrooms; launch the funded cultural programming; build events.</li>
<li><b>Months 9+:</b> build the planetarium (GGP + crowdfunding); open the members' lounge; aim for the Q1 2027 grant wave.</li>
</ul></div>

<h2><span class="num">09</span> &nbsp;Appendix: make photoreal renders yourself</h2>
<p class="lead">I can't repaint your photos with the tools I have here, but paste any of these into an image generator (Midjourney, DALL&middot;E, or a "nano-banana"-style image model) together with the matching room photo to get a photoreal "after". Each one describes the real room and the target look.</p>
{prompts_html}

<div class="foot">Prepared 18 June 2026 &middot; Working draft &middot; All figures are planning estimates to validate against the real lease, heating bills and your partner's actual café numbers.</div>
</div></body></html>"""

with open(OUT, "w", encoding="utf-8") as f:
    f.write(html)
print("wrote", OUT, round(len(html)/1024), "KB")
