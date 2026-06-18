from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

NAVY='1F4E79'; LIGHT='DDEBF7'; GREEN='C6EFCE'; YEL='FFEB9C'; GREY='D9D9D9'; WHITE='FFFFFF'

# Each row: Opportunity, Funder, Region, Apply via, Type, Amount(EUR), NM eligible, Cycle/next deadline, Why it fits, Priority, Link
rows = [
# ---- North Macedonia: national & local ----
("Ministry of Culture — Annual Program (projects of national interest)","Ministry of Culture","NM national","NGO","Program","~€2k–30k/project","Yes","Annual; opens 1 Oct (next ~Oct 2026 for 2027)","Best-fit national channel; STEM/planetarium, events, local-art programming all map to culture lines.","B","https://kultura.gov.mk/mk-MK/konkursi/konkurs-za-godisna-programa"),
("Government Support for Associations & Foundations","General Secretariat (NGO Cooperation Dept.)","NM national","NGO","Operating","€10k–14.6k","Yes (≥2 yrs)","Annual; watch nvosorabotka.gov.mk","Core operating support once the NGO has a 2-yr track record; civil-society framing.","B","https://nvosorabotka.gov.mk/"),
("City of Skopje — Cultural Programs of City Interest","City of Skopje","NM local","NGO","Program","€650–3,250/project","Yes","Annual; deadline ~Feb–Mar (next 2027)","Small, winnable, designed for exactly this kind of local cultural programming & events.","A","https://skopje.gov.mk/mk/apliciraj/javni-povici/"),
("Skopje 2028 — European Capital of Culture co-financing","City of Skopje (ECoC bid)","NM local","NGO","Program","€3k–50k (tiered)","Yes","Calls through 2028 (Mar 2026 round closed)","Local, generous tiers; venue can host/co-produce ECoC-aligned family/heritage programming.","A","https://skopje.gov.mk/mk/apliciraj/javni-povici/"),
("Your municipality CSO + culture calls (ReLOaD3)","Aerodrom / Centar / Karpoš + UNDP","NM local","NGO","Program","€2.4k–25k","Yes (seat-gated)","Annual; ~Jan–Mar (next early 2027)","Location unlocks it. Centar has a kids/teachers/parents extracurricular line; Aerodrom funds creative-arts+youth.","A","https://www.undp.org/north-macedonia"),
("Agency for Youth and Sport — support for youth orgs","Agency for Youth & Sport","NM national","NGO (youth reg.)","Program","Modest","Yes (youth-register +1 yr)","Annual; watch ams.gov.mk","Fits kids/teen STEM + youth programming once registered as a youth org.","B","http://www.ams.gov.mk/odnosi-so-javnosta/soopstenija"),
("FITR — Startup & Spin-off co-financed grant","Fund for Innovation & Tech Development","NM national","LLC","Startup capital","Up to €30k (85%)","Via LLC","Recurring calls; check fitr.mk","Route an innovative STEM/edu product or experience through the commercial company.","B","https://fitr.mk/en/start-up-3/"),
("FITR — 'Startapuvaj' early-stage grant","Fund for Innovation & Tech Development","NM national","LLC","Startup","Smaller (per round)","Via LLC","Periodic calls; check fitr.mk","Lowest-barrier FITR door for a brand-new SME (the commercial arm).","B","https://fitr.mk/сите-повици/"),
# ---- EU programmes ----
("Creative Europe — European Cooperation Projects","European Commission","EU","NGO (+ 3 countries)","Program","€200k–1M (consortium)","Yes (≥2 yrs)","Annual; 5 May 2026 closed (next 2027)","Flagship EU culture grant; build a multi-country family/learning/art project.","B","https://culture.ec.europa.eu/funding/calls/2026-european-cooperation-projects"),
("Creative Europe — Culture Moves Europe (mobility)","European Commission","EU","Individual","Mobility","€85/day + travel","Yes (resident)","Rolling; last 2026 round 30 Apr (next cycle)","Send program staff/partner artists abroad to build the STEM/arts methods.","B","https://culture.ec.europa.eu/culture-moves-europe"),
("Creative Europe — Up Grants: Culture for Democracy","ENCC","EU","NGO","Microgrant","€4k + conference","Yes","Annual; 2026 closed (watch 2027)","The call literally aimed at socio-cultural centres like yours. Perfect theme.","B","https://encc.eu/articles/up-grants-2026"),
("Erasmus+ KA210 — Small-scale Partnerships","EU / NA Mobilnost","EU","NGO (+1 country)","Program","€30k or €60k (lump)","Yes","Annual; ~5 Mar (next ~Mar 2027)","Best first EU grant: low admin, no track record needed, family/STEM learning.","A","https://erasmus-plus.ec.europa.eu/programme-guide/part-b/key-action-2/small-scale-partnerships"),
("Erasmus+ KA220 — Cooperation Partnerships","EU / NA Mobilnost","EU","NGO (+ 3 countries)","Program","€120k–400k (lump)","Yes (≥2 yrs)","Annual; ~5 Mar (next ~Mar 2027)","Scale a family-learning / STEM model with established foreign partners.","B","https://erasmus-plus.ec.europa.eu/programme-guide/part-b/key-action-2/cooperation-partnerships"),
("European Solidarity Corps — Volunteering","EU / NA Mobilnost","EU","NGO","People/operating","Unit costs","Yes (needs Quality Label)","18 Feb + optional 1 Oct 2026","Volunteers (18–30) staff the kids/STEM/event programming. Funds people.","B","https://youth.europa.eu/solidarity/organisations/calls-for-proposals_en"),
("CERV — Citizens' Engagement & Participation","European Commission","EU","NGO (+ EU partner)","Civic","Min €75k","Yes","Annual; 29 Apr 2026 closed","Use the center for a family/youth civic-participation project; needs an EU-member partner.","B","https://commission.europa.eu/funding-and-tenders/find-funding/eu-funding-programmes/citizens-equality-rights-and-values-programme_en"),
("UNESCO — International Fund for Cultural Diversity (IFCD)","UNESCO","EU/UN","NGO","Program","Up to ~$100k","Yes (direct)","Annual; closes ~6 May (next 2027)","Direct, no EU partner. Frame local-artist development + cultural events as creative industries.","A","https://www.unesco.org/creativity/en/ifcd/apply"),
("Culture & Creativity for the Western Balkans (CC4WBs)","EU / UNESCO / British Council / AICS","EU/Regional","NGO / Individual","Program","Up to €80k (project); €10k peer; small indiv.","Yes (direct)","Individual small grants OPEN to 30 Jun 2026","The live EU-funded WB culture vehicle; strong regional direct fit. Act on the open individual call.","A","https://www.unesco.org/en/articles/culture-and-creativity-western-balkans-cc4wbs"),
("Interreg IPA Cross-Border (NM–Albania/Greece/Kosovo/Serbia)","EU IPA","EU/Regional","NGO (+ neighbour partner)","Program","€10k–1.5M","Via partner","Periodic; NM–Albania P2P ~Mar 2026","Cross-border family-culture / cultural-tourism with a neighbouring partner. P2P is the small entry.","B","https://mep.gov.mk/en-GB/fondovi/ipa-2021-2027"),
("IPA III Civil Society Facility / EU Delegation calls","EU Delegation Skopje","EU","NGO","Operating/Program","€10k–350k","Yes (≥2 yrs)","Periodic; last Jan 2026 (more coming)","Chase the smaller re-granting facilities; informal-learning / youth / inclusion framing.","B","https://www.eeas.europa.eu/delegations/north-macedonia_en"),
# ---- European foundations / bilateral ----
("Heartefact — Culture for Development NM","Heartefact Fund (Swiss SDC)","Bilateral (CH)","NGO","Program/Operating","Up to ~€31k (Boost)","Yes","Rolling scheme calls to 2028","Best long-term anchor for the NGO's cultural/educational programming. Build a track record first.","A","https://heartefact.org/en/culture-for-development-north-macedonia/"),
("Civica Mobilitas","Swiss SDC / MCIC","Bilateral (CH)","NGO","Program/Institutional","Unverified","Yes","Periodic; phase ends Dec 2026","Funds NGO community-engagement programming + org capacity. Watch for the next call.","B","https://civicamobilitas.mk/en/"),
("British Council — Connections Through Culture (WB)","British Council","Bilateral (UK)","NGO (+ UK partner)","Program","Up to £10k (~€11.7k)","Via UK partner","2026 call closes 12 Aug 2026","Line up a UK children's-museum / STEM / arts partner. Strong for the planetarium angle.","A","https://arts.britishcouncil.org/connections-through-culture"),
("Goethe-Institut Skopje — project funding & READ residency","Goethe-Institut","Bilateral (DE)","NGO (+ partner)","Program/In-kind","Varies","Via partner","Rolling","Co-produce a German-themed family/STEM/literacy event; bring an illustrator into kids' programming.","B","https://www.goethe.de/ins/mk/kul/sup.html"),
("Institut français — Franco-German Cultural Fund","Institut français de Skopje","Bilateral (FR/DE)","NGO (+ partner)","Program","Up to €10k","Via partner","Annual (2026 committee met Mar)","Co-brand a kids/family critical-thinking or arts workshop series.","B","https://www.institutfrancais.com/en/programme/project-support/franco-german-cultural-fund"),
("Allianz Foundation — Arts & Culture / civil society","Allianz Foundation","Euro foundation","NGO","Program","€80k–200k","Likely yes (confirm)","Annual themed call (2026 TBC)","Theme is 'open community spaces'. Ambitious; apply with a partner/track record.","B","https://allianzfoundation.org/apply/"),
("ifa — zivik Funding Programme","ifa (German Foreign Office)","Bilateral (DE)","NGO","Program","Unverified","Yes","Annual","Only fits if you run an explicit social-cohesion / inter-community program for families.","C","https://www.ifa.de/en/funding/zivik/"),
("Prince Claus Fund — Seed Award","Prince Claus Fund","Euro foundation (NL)","Individual","Award","€5k","Via individual","Annual; 2026 closed Jan","Seed a young artist-educator who then runs programming at the center.","C","https://princeclausfund.nl/awards-and-programmes/seed-award"),
("European Cultural Foundation — Culture of Solidarity","ECF","Euro foundation","NGO","Program","Varies","Watch (now Ukraine-only)","Periodic open calls","Current open calls are Ukraine-specific; monitor for a future Europe-wide round.","C","https://culturalfoundation.eu/open-calls/"),
("Creative Europe — Residency Hosts","European Commission","EU","NGO","Mobility (host)","€50/day per resident","Yes","Annual; 2026 closed Mar (next round)","Turn the center into an artist-residency host for the local-art / events angle.","C","https://culture.ec.europa.eu/culture-moves-europe/call-for-residency-hosts"),
# ---- US funders ----
("US Embassy — Public Diplomacy Small Grants","U.S. Dept. of State (PAS Skopje)","US","NGO","Program","$1k–20k","Yes","Annual (2026 TBC); watch grants page","Best US fit: STEAM-for-youth + environmental ed + civic participation are named priorities.","A","https://mk.usembassy.gov/grants/"),
("US Embassy — Democracy Commission Small Grants","U.S. Dept. of State (PAS Skopje)","US","NGO","Program","Up to $24k","Yes","Periodic; SkopjeGrants@state.gov","Small, direct, local-eligible; civic-engagement framing of the family center.","A","https://mk.usembassy.gov/grants/"),
("AEIF 2026 — Alumni Engagement Innovation Fund","U.S. Dept. of State","US","NGO (via alumnus)","Award","~$25k","Via exchange alumnus","24 Apr 2026 closed (annual)","Only if you / a co-founder is a US-exchange alumnus. STEM/culture project fits.","C","https://mk.usembassy.gov/grants/"),
("NED — National Endowment for Democracy","NED","US","NGO","Program/Operating","~$50k avg","Yes","Deadlines Jan / Jun / Sep 2026","Democracy-first; needs a credible civic framing. Better as a year-2 target.","B","https://www.ned.org/apply-for-grant/en/"),
("Balkan Trust for Democracy","German Marshall Fund (US)","US/Regional","NGO","Program","$5k–50k","Yes","Rolling (1-page concept note)","Low-friction entry; community-cohesion / civic-space framing. Apply anytime.","A","https://www.gmfus.org/grants/balkantrust"),
("Trust for Mutual Understanding","TMU (US foundation)","US","NGO (via US partner)","Program (exchange)","Mid 5-figures $","Via US partner","Inquiry 1 May / 1 Nov","Arts/environment exchange via a US partner; does NOT fund youth-primary projects.","C","https://www.tmuny.org/"),
("Foundation Open Society – Macedonia (FOSM)","Open Society Foundations","US/Local","NGO","Program","Varies","Yes","Periodic open calls; watch fosm.mk","Local regranter that funds new local CSOs; STEM→'digital', eco-ed→'green transition'.","B","https://fosm.mk/en/"),
("Ambassadors Fund for Cultural Preservation (AFCP)","U.S. Dept. of State","US","NGO","Capital","$25k–250k","Weak fit","Annual; Mar–Apr","Only if you add a real heritage-preservation component (crafts/traditional arts). Not your core.","C","https://mk.usembassy.gov/u-s-ambassadors-fund-for-cultural-preservation-afcp-freedom-250-grants-program/"),
# ---- Asia / UN / children ----
("Japan — Grant Assistance for Grassroots Human Security (GGP)","Embassy of Japan, Skopje","Asia (JP)","NGO","Capital + equipment","€60k–80k","Yes (direct, unsolicited)","Rolling; email ggp@sk.mofa.go.jp","TOP target for the build + STEM/play equipment. Apply as the NGO (no for-profits).","A","https://www.at.emb-japan.go.jp/mk/en/40_bilateral/020_ggp/"),
("GEF Small Grants Programme","UNDP","UN","NGO","Program","Up to ~$30k","Yes (direct)","Deadline ~10 Aug 2026","Fund an environmental / climate-literacy kids program in the STEM corner. Winnable solo.","A","https://www.undp.org/north-macedonia/news/call-proposals-gef-small-grants-programme-north-macedonia"),
("TIKA — Turkish Cooperation & Coordination Agency","TIKA","Asia (TR)","NGO","In-kind","Unverified","Direct outreach (no open call)","Relationship-driven","Very active in NM; realistic as in-kind (e.g., equip the planetarium/STEM or events space).","B","https://tika.gov.tr/en/office/north-macedonia-skopje-program-coordination-office/"),
("The Japan Foundation (Budapest office)","The Japan Foundation","Asia (JP)","NGO","Program","Up to €1k","Yes","1 Aug 2026 / 1 Dec 2026","Micro-grant for ONE Japan-themed family event (origami / anime / culture day).","C","https://www.japanalapitvany.hu/en/lpsp-arts-and-culture-202526"),
("UNICEF North Macedonia — partnership (PCA)","UNICEF","UN","NGO (via EOI)","Program","Varies","Via EOI only","Ad-hoc (no unsolicited)","Apply only when UNICEF posts an Expression of Interest; early-childhood / adolescent angles.","C","https://www.unicef.org/northmacedonia/work-unicef"),
("LEGO Foundation — play-based learning","LEGO Foundation","Asia/Global","NGO","Program","Large","Occasional open call","No standing application","Strongest theme fit (play-based learning) but invite-leaning; watch for a posted competition.","C","https://www.legofoundation.com/about-the-lego-foundation"),
("Korea Foundation","Korea Foundation","Asia (KR)","NGO","Program","Unverified","Weak fit","Annual (mid-year)","Targets Korean-culture programming at established institutions. Weak unless you add that.","C","https://apply.kf.or.kr"),
# ---- Regional / corporate / crowdfunding / impact ----
("Western Balkans Fund — Grants for Grassroots Initiatives","Western Balkans Fund","Regional","NGO (+ 2 WB partners)","Grant","Up to €15k","Yes","8th Call 20 Apr 2026 closed; annual","Culture+education+youth is its lane; a STEM/storytelling twinning with 2 WB partners.","A","https://westernbalkansfund.org/grant-schemes-in-2026/"),
("International Visegrad Fund — Visegrad+ Grants","Visegrad Fund","Regional","NGO (+ V4/WB partners)","Grant","€25k–35k","Via partner","Opens 1 May / closes 1 Jun (annual)","'Culture & common identity' + 'education' fit a regional knowledge-exchange project.","B","https://www.visegradfund.org/apply/grants/visegrad-plus-grants/"),
("RYCO — Western Balkans Youth Cultural Fund","Regional Youth Cooperation Office","Regional","NGO","Grant","Up to €6k (CSO)","Yes","Annual open calls","Small, winnable 'first grant' for a kids/youth cultural component.","A","https://www.rycowb.org/westernbalkansyouthculturalfund/"),
("SMART Balkans","Norway MFA / CRPM Skopje","Regional","NGO","Program/Grant","Unverified","Yes / via partner","Periodic batched calls","Institution-builder for the NGO; community/inclusion programming. Check live status.","B","https://smartbalkansproject.org/grants/"),
("Social Impact Award North Macedonia","ERSTE Foundation network","Regional","Individual / LLC","Award/Accelerator","Small seed + mentoring","Yes","Annual cohort (spring–autumn)","Validate the social-enterprise model, get mentoring + credibility for later grants.","B","https://north-macedonia.socialimpactaward.net/"),
("Impact Hub / RISE — social-enterprise accelerator","Impact Hub / RISE (AFD+EU+RYCO)","Regional","LLC","Accelerator","Mostly non-cash","Yes","Periodic cohorts","Capacity-building for the commercial + social-mission structure. Pairs with SIA.","B","https://impacthub.net/"),
("Yunus Social Business Balkans","Yunus Social Business","Regional","LLC","Impact investment","Up to €500k (loan/equity)","Yes","Periodic cohorts; balkans@yunussb.com","For the commercial/social-business side; patient capital, not a grant.","B","https://www.balkanimpact.com"),
("Foundation Telekom for Macedonia","Makedonski Telekom","Corporate","NGO (open call/partner)","CSR","Up to ~$20k","Via call/partnership","Periodic themed challenges","Frame the STEM/digital-learning corner as digital inclusion / ECD. Best corporate target.","B","https://www.telekom.mk/digital-responsibility"),
("InspireMe.Fund — crowdfunding","InspireMe.Fund (NM platform)","Crowdfunding","Anyone","Crowdfunding","Whatever you raise","Yes","Rolling — launch anytime","Run a launch/fit-out campaign (build the play space, fund the planetarium dome). Local-pride story.","A","https://north-macedonia.inspireme.fund/"),
("Corporate CSR — A1, EVN, NLB, Alkaloid, Sparkasse, Coca-Cola HBC","Companies operating in NM","Corporate","Sponsorship","CSR (case-by-case)","Negotiated","Via partnership","Rolling (no open call)","In-kind sponsorship ('STEM corner powered by ___', branded family days). Use the donations-tax law.","B","https://ecnl.org/macedonian-parliament-adopts-law-on-donations-and-sponsorships-2/"),
]

wb = Workbook()
ws = wb.active
ws.title = "Funding Tracker"
headers = ["#","Opportunity","Funder / Source","Region","Apply via","Type","Amount (EUR)","NM eligible","Cycle / next deadline","Why it fits","Priority","Link"]
ws.append(headers)
for c in range(1,len(headers)+1):
    cell = ws.cell(row=1,column=c)
    cell.font = Font(name='Arial',bold=True,color=WHITE,size=10)
    cell.fill = PatternFill('solid',start_color=NAVY)
    cell.alignment = Alignment(horizontal='center',vertical='center',wrap_text=True)

prio_fill = {'A':GREEN,'B':YEL,'C':GREY}
thin = Side(style='thin',color='D9D9D9')
bd = Border(left=thin,right=thin,top=thin,bottom=thin)
for i,r in enumerate(rows,start=1):
    ws.append([i]+list(r))
    rr = i+1
    for c in range(1,len(headers)+1):
        cell = ws.cell(row=rr,column=c)
        cell.font = Font(name='Arial',size=9)
        cell.alignment = Alignment(vertical='top',wrap_text=(c in (2,10)))
        cell.border = bd
    pcell = ws.cell(row=rr,column=11)
    pcell.fill = PatternFill('solid',start_color=prio_fill.get(r[9],WHITE))
    pcell.alignment = Alignment(horizontal='center',vertical='center')
    pcell.font = Font(name='Arial',size=10,bold=True)

widths = [4,34,24,13,15,15,18,12,24,42,9,46]
for i,w in enumerate(widths,start=1):
    ws.column_dimensions[get_column_letter(i)].width = w
ws.freeze_panes = "B2"
ws.auto_filter.ref = f"A1:L{len(rows)+1}"

# Legend / how-to tab
leg = wb.create_sheet("How to use")
L=[("How to use this tracker","header"),
("","" ),
("Filter the Priority column to plan your time:","b"),
("  A  =  Apply now / realistically winnable by a new org (green)","A"),
("  B  =  Strong, but needs a partner, a track record, or is bigger/competitive (yellow)","B"),
("  C  =  Watch / invitation-only / weak fit / longshot (grey)","C"),
("","" ),
("Two-vehicle rule:","b"),
("  Apply through the ASSOCIATION (NGO) for all culture / education / civic / GGP grants.","" ),
("  Apply through the COMPANY (LLC) for FITR, Yunus, accelerators (commercial / product).","" ),
("","" ),
("Timing reality (today = 18 Jun 2026):","b"),
("  Most big EU & NM culture windows for 2026 already closed (Feb–May).","" ),
("  Still open in H2 2026: CC4WBs individuals (30 Jun), Japan Fdn (1 Aug), GEF SGP (10 Aug),","" ),
("  British Council (12 Aug), CERV Town-Twinning (23 Sep), ESC (1 Oct), NED (Sep round).","" ),
("  Always open (rolling): Japan GGP, Balkan Trust, InspireMe crowdfunding, TIKA outreach,","" ),
("  Heartefact, FOSM, Foundation Telekom, corporate CSR.","" ),
("  Prepare now for the Q1 2027 wave: Erasmus+, Creative Europe, IFCD, WBF, City of Skopje,","" ),
("  Skopje 2028, Ministry of Culture (opens Oct 2026).","" ),
("","" ),
("Skip these (famous but not worth your time):","b"),
("  Bernard van Leer Foundation — invitation-only AND North Macedonia not in scope.","" ),
("  IKEA Foundation, Porticus — invitation-only, no unsolicited proposals.","" ),
("  C.S. Mott Foundation — no unsolicited proposals since 2025 (reach via Trag Foundation).","" ),
("  Rockefeller Brothers Fund — funds mostly Bosnia/Kosovo/Serbia; <1% unsolicited success.","" ),
("  KOICA — needs a Korea-registered NGO as applicant.","" ),
("  EU4Culture — current phase is Eastern Partnership, not the Western Balkans.","" ),
("","" ),
("Networks worth joining (not funding, but doors):","b"),
("  Trans Europe Halles (independent cultural centres) — membership currently closed; attend a 2026 gathering.","" ),
]
for i,(txt,tag) in enumerate(L,start=1):
    cell = leg.cell(row=i,column=1,value=txt)
    if tag=="header": cell.font=Font(name='Arial',bold=True,size=14,color=NAVY)
    elif tag=="b": cell.font=Font(name='Arial',bold=True,size=10)
    elif tag in ('A','B','C'):
        cell.font=Font(name='Arial',size=10,bold=True)
        cell.fill=PatternFill('solid',start_color=prio_fill[tag])
    else: cell.font=Font(name='Arial',size=10)
leg.column_dimensions['A'].width=104

wb.save(r"C:\Users\User\family-center\funding-opportunities.xlsx")
print("saved", len(rows), "opportunities")
