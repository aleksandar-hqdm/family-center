# -*- coding: utf-8 -*-
import base64, io, sys, subprocess, os
try:
    from PIL import Image
except ImportError:
    subprocess.run([sys.executable, "-m", "pip", "install", "-q", "pillow"])
    from PIL import Image

R = r"C:\Users\User\family-center\renders"
OUT = r"C:\Users\User\family-center\family-center-business-plan.html"

def img(name, maxw=1400, q=82):
    im = Image.open(os.path.join(R, name)).convert("RGB")
    if im.width > maxw:
        im = im.resize((maxw, int(im.height * maxw / im.width)), Image.LANCZOS)
    buf = io.BytesIO(); im.save(buf, "JPEG", quality=q, optimize=True)
    return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()

hero = img("render_1.png", 1600, 80)

gallery = [
 ("render_9.png","ARRIVALS","A landmark, not a shop",
  "Its own identity, wayfinding and full accessibility. Open to everyone, with free and subsidised access days written into the mission, not bolted on."),
 ("render_2.png","THE ENGINE","Café & concept shop",
  "Specialty coffee, a menu that feels like a trip across Europe, and a curated shop. This pays the rent and provides the co-financing that grants demand. The social-enterprise layer can train and employ disadvantaged women."),
 ("render_4.png","THE MISSION","Playrooms & art studio",
  "The heart of what funders fund: early-childhood development and play-based learning, with free and subsidised places for low-income, Roma and disabled children. Your own render says it: childhood is a right."),
 ("render_5.png","SIGNATURE","Planetarium & stargazing",
  "Astronomy and science for children who would never otherwise stand under a dome. A magnet for science-education and corporate-STEM funding, and the room nobody else in Skopje has."),
 ("render_3.png","BELONGING","Family lounge & reading room",
  "Filter coffee, a children's library and the whole city at your feet. The founding-members' home, and where families come back every week."),
 ("render_7.png","COMMUNITY","The garden",
  "A growing garden, an outdoor café and summer family programs. Environmental learning and community cohesion, two more themes international funders pay for."),
 ("render_8.png","OWNERSHIP","Founders' wall & gallery",
  "Two hundred founding families, a rotating gallery of local artists, and the civic identity that turns customers into a movement that funders and the city want to back."),
 ("render_6.png","READY","The kitchen, already built",
  "Your partner's café-restaurant runs straight from here. No kitchen build-out, immediate food, drinks and alcohol service."),
]

CSS = """
*{box-sizing:border-box;margin:0;padding:0;-webkit-print-color-adjust:exact;print-color-adjust:exact}
@page{margin:11mm}
@media print{body{background:#fff}.hero{min-height:auto}.shot,.card,.engine,.ladder tr,.reality,.note{break-inside:avoid;page-break-inside:avoid}h2{break-after:avoid}}
body{font-family:-apple-system,'Segoe UI',Roboto,Helvetica,Arial,sans-serif;color:#2b2b28;background:#f6f3ee;line-height:1.55}
.wrap{max-width:1060px;margin:0 auto;padding:0 22px 80px}
.hero{position:relative;color:#fff;text-align:center;padding:0}
.hero img{width:100%;height:440px;object-fit:cover;display:block;filter:brightness(.62)}
.hero .ov{position:absolute;inset:0;display:flex;flex-direction:column;justify-content:center;align-items:center;padding:20px}
.hero .eyebrow{letter-spacing:4px;font-size:12px;text-transform:uppercase;color:#E9D6C3}
.hero h1{font-size:40px;font-weight:800;margin:10px 0 6px;line-height:1.08;text-shadow:0 2px 18px rgba(0,0,0,.4)}
.hero .sub{font-size:17px;max-width:680px;opacity:.95;text-shadow:0 1px 10px rgba(0,0,0,.5)}
.facts{display:flex;flex-wrap:wrap;justify-content:center;gap:30px;margin-top:24px}
.facts b{display:block;font-size:20px}.facts span{font-size:11px;text-transform:uppercase;letter-spacing:1px;color:#E9D6C3}
h2{font-size:27px;color:#2E4057;margin:50px 0 6px;font-weight:800}
h2 .num{color:#C17A54}
.lead{color:#54534c;margin-bottom:16px;font-size:16px}
.card{background:#fff;border-radius:14px;padding:22px 26px;margin:14px 0;box-shadow:0 1px 3px rgba(0,0,0,.06)}
.note{border-left:4px solid #C17A54;background:#fbf0e8;padding:15px 20px;border-radius:8px;margin:14px 0;font-size:15px}
.note b{color:#a85a32}
.reality{border:2px solid #2E4057;background:#eef2f6;border-radius:12px;padding:20px 24px;margin:16px 0}
.reality h3{color:#2E4057;font-size:18px;margin-bottom:8px}
.reality li{margin:7px 0;font-size:15px}
.shot{border-radius:14px;overflow:hidden;margin:16px 0;background:#fff;box-shadow:0 1px 5px rgba(0,0,0,.08)}
.shot img{width:100%;height:360px;object-fit:cover;display:block}
.shot .meta{padding:18px 24px}
.shot .eyebrow{letter-spacing:2px;font-size:11px;font-weight:700;text-transform:uppercase;color:#C17A54}
.shot h3{font-size:21px;color:#2E4057;margin:5px 0 8px}
.shot p{font-size:15px;color:#555}
.grid2{display:grid;grid-template-columns:1fr 1fr;gap:16px}
.engine{border-radius:14px;padding:22px 24px;color:#fff}
.engine h3{font-size:19px;margin-bottom:6px}.engine p{font-size:14.5px;opacity:.95}.engine ul{margin:8px 0 0 18px}.engine li{font-size:14px;margin:4px 0}
.pill{display:inline-block;background:#6B8F71;color:#fff;font-size:12px;font-weight:700;padding:3px 11px;border-radius:20px;margin-bottom:10px}
table{width:100%;border-collapse:collapse;margin:8px 0;font-size:14.5px}
th,td{text-align:left;padding:9px 12px;border-bottom:1px solid #eee;vertical-align:top}
th{color:#2E4057;font-size:11px;text-transform:uppercase;letter-spacing:.5px}
.ladder td:first-child{font-weight:700;color:#2E4057;white-space:nowrap}
ul.clean{margin:6px 0 6px 20px}ul.clean li{margin:5px 0;font-size:15px}
.foot{text-align:center;color:#999;font-size:12px;margin-top:54px}
@media(max-width:720px){.grid2,.shot{grid-template-columns:1fr}}
"""

def shot(s):
    src, eb, t, d = s
    return f'<div class="shot"><img src="{img(src)}" alt="{t}"><div class="meta"><div class="eyebrow">{eb}</div><h3>{t}</h3><p>{d}</p></div></div>'

gallery_html = "".join(shot(s) for s in gallery)

html = """<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Center for Family Culture — Plan & Path to Scale</title><style>""" + CSS + """</style></head><body>

<div class="hero">
  <img src=\"""" + hero + """\" alt="The Center for Family Culture">
  <div class="ov">
    <div class="eyebrow">Центар за семејна култура · Skopje</div>
    <h1>The Center for Family Culture</h1>
    <div class="sub">A flagship home for children and families, and a mission-driven institution built to attract funding from across Europe, the UN, the US and beyond.</div>
    <div class="facts">
      <div><b>900 m²</b><span>flagship in Zdanec</span></div>
      <div><b>Self-funding</b><span>café · shop · events</span></div>
      <div><b>5 missions</b><span>that funders pay for</span></div>
      <div><b>Skopje</b><span>panoramic hillside</span></div>
    </div>
  </div>
</div>

<div class="wrap">

<h2><span class="num">01</span>&nbsp; Two things at once</h2>
<div class="card lead">
This is a business and an institution in one building. <b>The business</b> is a premium family café, a concept shop and paid events that pay the rent and stand on their own. <b>The institution</b> is the Center for Family Culture: a non-profit delivering programs in early-childhood development, child rights and inclusion, play-based learning, STEM access and community cohesion, the themes that international funders actually fund. The beautiful house is the flagship that makes both real: the engine that earns, and the showcase that wins funders. One is your floor, the other is your ceiling.
</div>

<h2><span class="num">02</span>&nbsp; The vision, made real</h2>
<p class="lead">Each space is also a program. The commercial rooms earn the money; the mission rooms attract the grants. Your own renders already carry the language of an institution, not a shop: a founders' wall, a gallery, a children's garden, "childhood is our right."</p>
""" + gallery_html + """

<h2><span class="num">03</span>&nbsp; Two engines, and why you need both</h2>
<div class="grid2">
  <div class="engine" style="background:#C17A54">
    <div style="font-size:12px;letter-spacing:1px;opacity:.9">ENGINE ONE · EARNED</div>
    <h3>The business pays the bills</h3>
    <p>Café, restaurant, concept shop, events and 200 founding members.</p>
    <ul><li>Covers rent, staff and heating from day one</li><li>~€9,600/month combined profit at mature run-rate</li><li>Survives any donor collapse</li><li>Provides the co-financing every EU grant demands</li></ul>
  </div>
  <div class="engine" style="background:#2E4057">
    <div style="font-size:12px;letter-spacing:1px;opacity:.9">ENGINE TWO · FUNDED</div>
    <h3>The mission attracts the world</h3>
    <p>Free and subsidised programs for children who need them.</p>
    <ul><li>Early-childhood, inclusion, STEM, cohesion</li><li>Funded by EU, UN, foundations, embassies</li><li>Grows from small grants to multi-year programs</li><li>The reason this is fundable at all</li></ul>
  </div>
</div>
<div class="note"><b>This is the strategic insight from the funding research.</b> The organisations in this region that reach large budgets are the ones with earned revenue and many donors, not the ones chasing one big grant. Your café is not a distraction from the grand vision. It is the single thing that makes the grand vision survivable and fundable. Earned income is your co-financing, your resilience, and your proof to funders that you are real.</div>

<h2><span class="num">04</span>&nbsp; The five missions that unlock funding</h2>
<div class="card"><ul class="clean">
<li><b>Early-childhood development & play-based learning.</b> The playrooms and art studio. Funders: UNICEF, LEGO Foundation, Erasmus+, the EU.</li>
<li><b>Child rights & inclusion.</b> Free and subsidised access for low-income, Roma and disabled children. Funders: EU CERV (open to North Macedonia since 2025), UNICEF, Swiss SDC, Open Society, embassies.</li>
<li><b>STEM & science access.</b> The planetarium and science corner, taken to schools that have nothing like it. Funders: EU, corporate STEM programs, science foundations.</li>
<li><b>Family & community cohesion.</b> Bringing mixed communities together around children. Funders: EU IPA, Swiss SDC, the German Marshall Fund's Balkan Trust.</li>
<li><b>Women's economic empowerment.</b> The café and shop as a social enterprise that trains and employs disadvantaged women. Funders: UN Women, Sida, EU.</li>
</ul></div>

<h2><span class="num">05</span>&nbsp; An honest word on "millions"</h2>
<div class="reality">
<h3>What the funding research actually found</h3>
<ul class="clean">
<li>A <b>€1M/year</b> budget would put an organisation in roughly the <b>top 1%</b> of North Macedonia's entire civil-society sector.</li>
<li>The country's <b>leading children's-rights organisation</b>, founded in 1992, runs on about <b>€70,000–100,000 a year</b> after three decades. That is the category benchmark.</li>
<li><b>New organisations receive almost no grant money in years 1–3.</b> Big funders require 2+ years of track record, audited accounts, co-financing and a child-safeguarding policy before they will even consider you.</li>
<li><b>No one writes a €1M cheque to a new children's NGO.</b> The organisations that reach seven figures got there by <b>stacking many donors over many years</b> (one regional foundation assembled its €2.7M budget from 56 partners), by becoming a re-granting hub, or by adding earned revenue.</li>
<li>And the climate is <b>contracting</b>: the 2025 USAID shutdown wiped out 10–20% of the income of North Macedonia's CSOs almost overnight. Depending on one donor is dangerous.</li>
</ul>
</div>
<div class="note">So the honest target is not "millions next year." It is a <b>diversified mid-six-figure budget within four to five years</b>, anchored by the self-funding flagship, with a real (not guaranteed) path toward seven figures only by becoming a multi-donor, re-granting or earned-revenue institution. That is still a remarkable outcome, and your renders show you already understand the kind of institution that gets there.</div>

<h2><span class="num">06</span>&nbsp; The realistic ladder, year by year</h2>
<table class="ladder">
<tr><th>Phase</th><th>What you do</th><th>Sources</th><th>Realistic scale</th></tr>
<tr><td>Year 0–1</td><td>Register the association. Open the flagship. Set up safeguarding policy, basic impact tracking and clean books.</td><td>Founders, local & diaspora giving, crowdfunding, Japan GGP, GEF, municipal, Civica Mobilitas</td><td>Four to low-five figures in grants, plus earned revenue</td></tr>
<tr><td>Years 1–3</td><td>Build a two-year track record and audited accounts. Join EU projects as a junior partner.</td><td>Western Balkans micro-grants (CC4WBs, RYCO, Visegrad+), Heartefact, FOSM, Erasmus+ KA210</td><td>€15k–50k per grant</td></tr>
<tr><td>Years 3–5</td><td>Lead or co-lead EU consortia. Become a UNICEF / Swiss SDC implementing partner. Use earned income as co-financing.</td><td>Erasmus+ KA220, Creative Europe, CERV, IPA Civil Society Facility, Allianz Foundation</td><td>Project budgets in the low six figures</td></tr>
<tr><td>Years 5+</td><td>Run a standing multi-donor portfolio. Add a re-granting or earned-revenue layer.</td><td>EU + UN + bilateral embassies + foundations + earned + diaspora major-donors</td><td>Mid-six figures, approaching seven with diversification</td></tr>
</table>

<h2><span class="num">07</span>&nbsp; The real anchors (verified, accessible from North Macedonia)</h2>
<table>
<tr><th>Instrument</th><th>Size</th><th>How you access it</th></tr>
<tr><td><b>EU IPA III Civil Society Facility</b></td><td>€250k–350k, 2–3 yrs</td><td>Direct, but as a consortium with 2+ co-applicants; needs 2-yr track record + co-financing. Your biggest recurring anchor.</td></tr>
<tr><td><b>Creative Europe Cooperation</b></td><td>€200k–2M</td><td>Direct as coordinator (or first as partner). North Macedonia is eligible. Frame culture + play + STEM.</td></tr>
<tr><td><b>Erasmus+ KA220</b></td><td>€120k–400k</td><td>Direct, with partners in 3 countries. The most accessible large EU grant for an education-focused org.</td></tr>
<tr><td><b>EU CERV (child rights)</b></td><td>Low six figures</td><td>Direct / consortium. North Macedonia eligible since Jan 2025. Matches the inclusion mission exactly.</td></tr>
<tr><td><b>UNICEF North Macedonia</b></td><td>Partner agreements</td><td>Implementing partner, not an open grant. The strongest thematic match. Build this relationship early.</td></tr>
<tr><td><b>Swiss SDC (via Heartefact / Civica)</b></td><td>up to ~€62k institutional</td><td>Direct to the sub-schemes. Switzerland is the largest bilateral donor in the country.</td></tr>
<tr><td><b>Allianz Foundation</b></td><td>€80k–200k</td><td>Direct, two-stage. North Macedonia eligible. Arts/culture + community-spaces angle.</td></tr>
<tr><td><b>LEGO Foundation</b></td><td>Multi-million</td><td>Invitation / occasional open challenges only. Aim for it later, via a challenge or as a sub-partner.</td></tr>
</table>
<div class="note"><b>Do not waste effort on these:</b> EEA / Norway Grants (North Macedonia is not eligible), IKEA Foundation and Bernard van Leer (invitation-only, North Macedonia not in scope), Fondation Botnar (North Macedonia not on its open-call list), Bosch and Jacobs (research / Germany-led, no cold applications).</div>

<h2><span class="num">08</span>&nbsp; How to take money from the whole world</h2>
<div class="card"><ul class="clean">
<li><b>Register the association now.</b> Cheap and fast, and it starts the two-year clock funders require. Add a registered foundation later only if a €10,000 endowment is genuinely worth the prestige; the label alone does not move international funders.</li>
<li><b>For US donations,</b> use a fiscal-sponsor "American Friends" fund (such as Myriad USA) or a GlobalGiving listing rather than building your own US charity. They give American donors a tax receipt without the cost of your own 501(c)(3).</li>
<li><b>For Europe,</b> note there is no single clean pan-EU tax-deductible route, because North Macedonia sits outside the Transnational Giving Europe network. You rely on each funder's own process, or a Dutch foundation vehicle if Benelux donors are real.</li>
<li><b>Build the gates early:</b> a board-approved child-safeguarding policy, simple impact measurement, and audited accounts. These are pass/fail for every serious child funder, and most applicants fail them, not the idea.</li>
</ul></div>

<h2><span class="num">09</span>&nbsp; The flagship's own numbers</h2>
<p class="lead">The commercial engine, at the listed €3,900 rent and your own revenue figures, mature run-rate.</p>
<div class="grid2">
<div class="card"><div class="pill">Monthly</div><table>
<tr><td>Food & drink</td><td style="text-align:right">€20,800</td></tr>
<tr><td>Concept shop</td><td style="text-align:right">€5,200</td></tr>
<tr><td>Events</td><td style="text-align:right">€1,500</td></tr>
<tr><td>Cost of goods, rent, staff, heating</td><td style="text-align:right">−€17,900</td></tr>
<tr><td><b>Combined monthly profit</b></td><td style="text-align:right"><b>~€9,600</b></td></tr>
</table></div>
<div class="card"><div class="pill">Launch capital</div><table>
<tr><td>200 founding members × €400</td><td style="text-align:right">€80,000</td></tr>
<tr><td>You + partner</td><td style="text-align:right">€30,000</td></tr>
<tr><td>Japan GGP (equipment + dome)</td><td style="text-align:right">€60–80k</td></tr>
<tr><td>Setup (kitchen already done)</td><td style="text-align:right">−€23,000</td></tr>
</table></div>
</div>
<div class="note"><b>Two checks before you sign:</b> the rent is listed at <b>€3,900</b>, not the €2,900 mentioned earlier (a €12,000/year difference), and the house has <b>electric heating across 900 m²</b>, the scariest line in a Skopje winter. Get the last 12 months of bills. And settle the partner deal: do you split one combined business, or does he run the café as his own and pay the center rent?</div>

<h2><span class="num">10</span>&nbsp; The path</h2>
<div class="card"><ul class="clean">
<li><b>Now:</b> register the association; confirm rent and heating; settle the partner deal; run pop-up family days to test demand and start the founding-member list; draft the child-safeguarding policy.</li>
<li><b>Months 1–6:</b> pre-sell founding memberships; email Japan GGP; sign the lease with a fit-out concession; open the ground floor and garden; launch the first free access days.</li>
<li><b>Months 6–18:</b> open the playrooms and planetarium; run the first funded programs; win your first Western Balkans micro-grants; build the audited-accounts track record.</li>
<li><b>Years 2–5:</b> climb the ladder to EU consortia, a UNICEF partnership and a diversified portfolio. Keep the engine earning and the donors many.</li>
</ul></div>

<div class="foot">Center for Family Culture · Working draft · 18 June 2026 · Funding figures verified against official EU, UN, foundation and sector sources. All commercial figures are planning estimates to confirm against the real lease, heating bills and your partner's actual numbers.</div>
</div></body></html>"""

with open(OUT, "w", encoding="utf-8") as f:
    f.write(html)
print("wrote", OUT, round(len(html)/1024), "KB")
