"""Second wave of pages: visa library, visa tools, guides, hire-by-occupation,
company pages and jobs by city. Exports PAGES3 in the same format as PAGES2
and NAV (the dropdown menus), both used by build_pages.py."""
from divisions import DIVS
from site_pages import (hero, band, head, faq, ticks, pi, CONSENT, status, CONTACT_FIELDS, DIV_OPTS, MIG_SUB, MIG_DISC, mig_cta, EMP_SUB, CAN_SUB)
from visa_data import V, GROUPS, VISA_BY_SLUG
from more_data import GUIDES, GUIDE_SLUGS, OCC, DIV_CTX, slugify

DNAME = {d["key"]: d["name"] for d in DIVS}
GNAME = dict(GROUPS)
P = []  # PAGES3 entries: (file, title, description, section, body)

MIG_SUB2 = MIG_SUB[:1] + [("visas.html", "Visa library")] + MIG_SUB[1:]
VISA_TOOLS = [("points-calculator.html", "Points calculator"), ("eligibility-checker.html", "Visa eligibility checker")]

def href(slug):
    if slug in VISA_BY_SLUG: return f"visa-{slug}.html", VISA_BY_SLUG[slug]["name"]
    if slug in GUIDE_SLUGS: return f"guide-{slug}.html", next(g[1] for g in GUIDES if g[0] == slug)
    special = {"points-calculator": ("points-calculator.html", "Points calculator"), "executive": ("executive-search.html", "Executive search"),
               "consulting": ("migration-consulting.html", "Immigration consulting"), "scam-alert.html": ("scam-alert.html", "Scam alert"),
               "submit-resume.html": ("submit-resume.html", "Submit your resume"), "post.html?slug=first-month-in-australia-checklist": ("post.html?slug=first-month-in-australia-checklist", "First month in Australia checklist")}
    return special[slug]

def related_links(slugs):
    return '<div class="pills">' + "".join(f'<a class="pill" href="{u}">{t} →</a>' for u, t in (href(s) for s in slugs)) + '</div>'

def ul(items): return "<ul>" + "".join(f"<li>{x}</li>" for x in items) + "</ul>"

# ======================= VISA LIBRARY =======================
def visa_title(v): return f'{v["name"]} ({v["code"]})' if any(c.isdigit() for c in v["code"]) else v["name"]

def visa_page(v):
    facts = f'''<aside class="vfacts"><p class="vk">At a glance</p>
<dl><dt>Visa</dt><dd>{v["code"]}</dd><dt>Type</dt><dd>{v["kind"]}</dd><dt>Category</dt><dd>{GNAME[v["group"]]}</dd></dl>
<a class="btn pri" href="visa-assessment.html">Free visa assessment</a><a class="btn ghost" href="migration-consulting.html">Book a consultation</a></aside>'''
    body = hero(visa_title(v), v["short"], "assets/img/banner-migrate.jpg", [("Migration", "migration.html"), ("Visa library", "visas.html"), (v["name"], "")], MIG_SUB2, "visas.html")
    body += band(f'''<div class="vgrid"><div><p class="big">{v["intro"]}</p><h2 style="margin-top:28px">Who it's for</h2>{ticks(v["who"])}</div>{facts}</div>''')
    inner = head("Key features") + f'<div class="cols2">{ticks(v["features"])}</div>'
    if v["streams"]:
        inner += '<h2 style="margin:40px 0 18px">' + ("Streams" if v["group"] in ("employer", "skilled", "regional", "study") and "Guide" not in v["kind"] else "What's involved") + '</h2><div class="visa-list">'
        for n, d, link in v["streams"]:
            inner += f'<article class="visa-item"><h3>{n}</h3><p>{d}</p>{f"<p><a class=go href=visa-{link}.html>Read more →</a></p>" if link else ""}</article>'
        inner += "</div>"
    body += band(inner, soft=True)
    inner = '<div class="split"><div>' + "<h2>Main requirements</h2>" + ticks(v["reqs"]) + "</div><div>"
    if v["steps"]:
        inner += '<h2>Steps</h2><ol class="vsteps">' + "".join(f"<li>{s}</li>" for s in v["steps"]) + "</ol>"
    if v["pathway"]:
        inner += f'<div class="notice" style="margin-top:18px"><b>Next steps and pathways.</b> {v["pathway"]}</div>'
    inner += "</div></div>"
    body += band(inner)
    inner = ""
    if v["faqs"]: inner += head("Questions") + faq(v["faqs"])
    inner += f'<h2 style="margin:36px 0 14px">Related</h2>{related_links(v["related"])}' + MIG_DISC
    body += band(inner, soft=True) + mig_cta()
    return body

for v in V:
    P.append((f'visa-{v["slug"]}.html', visa_title(v), v["short"], "Migration", visa_page(v)))

lib = hero("Visa library", "Plain-English guides to the Australian visas we help with, for employers, skilled workers, families, students and visitors.", "assets/img/banner-migrate.jpg", [("Migration", "migration.html"), ("Visa library", "")], MIG_SUB2, "visas.html")
lib += band('<div class="pills" id="vfilter" role="group" aria-label="Filter visas"><button class="pill on" data-g="">All visas</button>' + "".join(f'<button class="pill" data-g="{k}">{n}</button>' for k, n in GROUPS) + '</div>'
  + '<div class="vlib">' + "".join(f'<a class="vcard" data-g="{v["group"]}" href="visa-{v["slug"]}.html"><span class="vchip">{v["code"]}</span><h3>{v["name"]}</h3><p>{v["short"]}</p><small>{v["kind"]}</small></a>' for v in V) + '</div>'
  + f'<div class="two" style="margin-top:40px"><a class="act" href="points-calculator.html">{pi("star")}<div><h3>Points calculator</h3><p>Estimate your score for the 189, 190 and 491 skilled visas.</p><b>Calculate my points →</b></div></a><a class="act" href="eligibility-checker.html">{pi("check")}<div><h3>Visa eligibility checker</h3><p>Answer six quick questions to see which visas may suit you.</p><b>Check my options →</b></div></a></div>' + MIG_DISC)
lib += '''<script>document.getElementById("vfilter").addEventListener("click",e=>{const b=e.target.closest("button");if(!b)return;document.querySelectorAll("#vfilter .pill").forEach(c=>c.classList.toggle("on",c===b));document.querySelectorAll(".vcard").forEach(c=>c.hidden=!!b.dataset.g&&c.dataset.g!==b.dataset.g);});</script>'''
P.append(("visas.html", "Visa library", "Guides to Australian work, skilled, family, study and visitor visas.", "Migration", lib))

# ======================= VISA TOOLS =======================
def sel(name, label, opts):
    return f'<label>{label}<select name="{name}">' + "".join(f'<option value="{v}">{t}</option>' for v, t in opts) + '</select></label>'
calc = hero("Skilled visa points calculator", "Estimate your points for the Skilled Independent (189), Skilled Nominated (190) and Skilled Work Regional (491) visas.", "assets/img/path-visa.jpg", [("Migration", "migration.html"), ("Points calculator", "")], MIG_SUB2, "visas.html")
calc += band(f'''<div class="calc"><form id="pts" class="form formcard">
{sel("visa", "Visa", [("0", "189 Skilled Independent"), ("5", "190 Skilled Nominated (+5)"), ("15", "491 Skilled Work Regional (+15)")])}
{sel("age", "Your age", [("25", "18 to 24"), ("30", "25 to 32"), ("25", "33 to 39"), ("15", "40 to 44"), ("x", "45 or over")])}
{sel("eng", "English level", [("0", "Competent (IELTS 6 or equivalent)"), ("10", "Proficient (IELTS 7 or equivalent)"), ("20", "Superior (IELTS 8 or equivalent)")])}
{sel("os", "Skilled work outside Australia (last 10 years)", [("0", "Less than 3 years"), ("5", "3 to 4 years"), ("10", "5 to 7 years"), ("15", "8 years or more")])}
{sel("au", "Skilled work in Australia (last 10 years)", [("0", "Less than 1 year"), ("5", "1 to 2 years"), ("10", "3 to 4 years"), ("15", "5 to 7 years"), ("20", "8 years or more")])}
{sel("edu", "Highest qualification", [("0", "None of these"), ("10", "Diploma, trade qualification or recognised award"), ("15", "Bachelor or Master degree"), ("20", "Doctorate")])}
{sel("partner", "Partner", [("10", "Single, or partner is an Australian citizen or permanent resident"), ("10", "Partner has competent English and a skills assessment"), ("5", "Partner has competent English only"), ("0", "None of the above")])}
<fieldset class="full"><legend>Other points</legend>
<label class="ck"><input type="checkbox" name="b" value="10"> Master by research or doctorate from an Australian institution in a STEM field (+10)</label>
<label class="ck"><input type="checkbox" name="b" value="5"> Australian study requirement: at least 2 years of study in Australia (+5)</label>
<label class="ck"><input type="checkbox" name="b" value="5"> Studied in regional Australia (+5)</label>
<label class="ck"><input type="checkbox" name="b" value="5"> Completed a Professional Year in Australia (+5)</label>
<label class="ck"><input type="checkbox" name="b" value="5"> Accredited community language (NAATI) (+5)</label></fieldset>
</form>
<aside class="score" aria-live="polite"><p class="vk">Your estimate</p><p class="big-n" id="ptsN">0</p><p id="ptsMsg"></p><a class="btn pri" href="visa-assessment.html">Get a free assessment</a><p class="small">Work experience points from inside and outside Australia are capped at 20 combined. The pass mark is 65, but invitations often go to higher scores.</p></aside></div>''' + MIG_DISC)
calc += '''<script>(()=>{const f=document.getElementById("pts"),n=document.getElementById("ptsN"),m=document.getElementById("ptsMsg");
const go=()=>{const v=k=>f.elements[k].value;if(v("age")==="x"){n.textContent="–";m.innerHTML="<b>Not eligible.</b> You must be under 45 when invited for these visas. Employer-sponsored or talent visas may still be options.";return;}
let t=+v("visa")+(+v("age"))+(+v("eng"))+Math.min(20,+v("os")+(+v("au")))+(+v("edu"))+(+v("partner"));f.querySelectorAll("input[name=b]:checked").forEach(c=>t+=+c.value);
n.textContent=t;m.innerHTML=t>=65?"<b>At or above the pass mark of 65.</b> Higher scores improve your chances of an invitation.":"<b>Below the pass mark of 65.</b> Improving your English score or adding state nomination can help.";};
f.addEventListener("input",go);go();})();</script>'''
P.append(("points-calculator.html", "Skilled visa points calculator", "Estimate your points for the 189, 190 and 491 skilled visas.", "Migration", calc))

chk = hero("Visa eligibility checker", "Answer six quick questions to see which Australian visas may suit you. It takes about a minute.", "assets/img/path-visa.jpg", [("Migration", "migration.html"), ("Eligibility checker", "")], MIG_SUB2, "visas.html")
chk += band(f'''<div class="calc"><form id="elig" class="form formcard">
{sel("goal", "What is your main goal?", [("work", "Work in Australia"), ("partner", "Join my partner in Australia"), ("family", "Join my child or other family"), ("study", "Study in Australia"), ("visit", "Visit or holiday"), ("talent", "Move as a business owner, investor or top talent")])}
{sel("offer", "Do you have a job offer from an Australian employer?", [("no", "No"), ("yes", "Yes")])}
{sel("age", "Your age", [("u31", "Under 31"), ("u35", "31 to 35"), ("u45", "36 to 44"), ("45", "45 or over")])}
{sel("eng", "Your English", [("none", "Not tested yet or below competent"), ("comp", "Competent (IELTS 6 or equivalent)"), ("prof", "Proficient or higher (IELTS 7+)")])}
{sel("exp", "Years of skilled experience in your occupation", [("0", "Less than 1"), ("1", "1 to 2"), ("3", "3 or more")])}
{sel("reg", "Would you live outside Sydney, Melbourne and Brisbane?", [("yes", "Yes"), ("no", "No")])}
</form><aside class="score" aria-live="polite"><p class="vk">Visas to look at</p><div id="eligOut"></div><a class="btn pri" href="visa-assessment.html">Get a free assessment</a></aside></div>''' + MIG_DISC)
chk += '''<script>(()=>{const f=document.getElementById("elig"),o=document.getElementById("eligOut");
const L={"482-skills-in-demand":"Skills in Demand visa (482)","186-employer-nomination":"Employer Nomination Scheme (186)","494-employer-sponsored-regional":"Skilled Employer Sponsored Regional (494)","189-skilled-independent":"Skilled Independent (189)","190-skilled-nominated":"Skilled Nominated (190)","491-skilled-work-regional":"Skilled Work Regional (491)","partner-820-801":"Partner visa in Australia (820/801)","partner-309-100":"Partner visa outside Australia (309/100)","prospective-marriage-300":"Prospective Marriage visa (300)","family-visas":"Parent, child and family visas","500-student":"Student visa (500)","485-temporary-graduate":"Temporary Graduate visa (485)","600-visitor":"Visitor visa (600)","working-holiday":"Working Holiday visas (417/462)","858-national-innovation":"National Innovation visa (858)","business-visas":"Business and investor visas","employer-sponsorship":"Find a sponsoring employer"};
const go=()=>{const v=k=>f.elements[k].value,r=[];const g=v("goal");
if(g==="work"){if(v("offer")==="yes"){if(v("exp")!=="0")r.push(["482-skills-in-demand","A sponsoring employer can nominate you."]);if(v("exp")==="3"&&v("age")!=="45")r.push(["186-employer-nomination","Possible direct permanent residence with your employer."]);if(v("reg")==="yes"&&v("exp")==="3"&&v("age")!=="45")r.push(["494-employer-sponsored-regional","If the employer is in a regional area."]);}
 if(v("age")!=="45"&&v("eng")!=="none"&&v("exp")!=="0"){r.push(["189-skilled-independent","If your occupation is on the skilled list and your points are competitive."]);r.push(["190-skilled-nominated","If a state needs your occupation."]);if(v("reg")==="yes")r.push(["491-skilled-work-regional","Extra points for regional nomination."]);}
 if(v("age")==="u31"||v("age")==="u35")r.push(["working-holiday","If your passport is from an eligible country."]);
 if(v("offer")==="no")r.push(["employer-sponsorship","Register your resume so our recruiters can match you with employers."]);}
if(g==="partner"){r.push(["partner-820-801","If you are in Australia."]);r.push(["partner-309-100","If you are outside Australia."]);r.push(["prospective-marriage-300","If you are engaged."]);}
if(g==="family")r.push(["family-visas","Parent and child visas depend on your family's situation."]);
if(g==="study"){r.push(["500-student","For full-time study."]);r.push(["485-temporary-graduate","After you graduate."]);}
if(g==="visit"){r.push(["600-visitor","For tourism and family visits."]);if(v("age")!=="u45"&&v("age")!=="45")r.push(["working-holiday","If you'd like to work while you travel."]);}
if(g==="talent"){r.push(["858-national-innovation","For an internationally recognised record of achievement."]);r.push(["business-visas","Options for business owners and current 188 holders."]);}
o.innerHTML=r.length?"<ul class=elist>"+r.map(([s,w])=>`<li><a href="${s==="employer-sponsorship"?"submit-resume.html":"visa-"+s+".html"}">${s==="employer-sponsorship"?"Submit your resume":L[s]} →</a><span>${w}</span></li>`).join("")+"</ul>":"<p>Based on your answers, a standard visa may be hard to find. A consultation can explore other options.</p>";};
f.addEventListener("input",go);go();})();</script>'''
P.append(("eligibility-checker.html", "Visa eligibility checker", "Find out which Australian visas may suit you.", "Migration", chk))

# ======================= GUIDES =======================
RES_SUB = [("resources.html", "All guides"), ("news.html", "News"), ("scam-alert.html", "Scam alert"), ("points-calculator.html", "Points calculator")]
for slug, title, short, intro, sections, rel in GUIDES:
    inner = f'<div class="prose guide"><p class="big">{intro}</p>'
    for h, c in sections:
        inner += f"<h2>{h}</h2>" + (ul(c) if isinstance(c, list) else f"<p>{c}</p>")
    inner += f'<h2>Related</h2>{related_links(rel)}</div>' + MIG_DISC
    P.append((f"guide-{slug}.html", title, short, "Resources", hero(title, short, "assets/img/news-2.jpg", [("Resources", "resources.html"), (title, "")], RES_SUB, "resources.html") + band(inner)))

res = hero("Guides and resources", "Practical guides for skilled workers, families and employers, plus tools and the latest news.", "assets/img/news-2.jpg", [("Resources", "")], RES_SUB, "resources.html")
res += band(head("Guides") + '<div class="vlib">' + "".join(f'<a class="vcard" href="guide-{s}.html"><h3>{t}</h3><p>{sh}</p></a>' for s, t, sh, *_ in GUIDES) + '</div>')
res += band(head("Tools and more") + '<div class="vlib">' + "".join(f'<a class="vcard" href="{u}"><h3>{t}</h3><p>{d}</p></a>' for u, t, d in [
  ("visas.html", "Visa library", "Every visa we help with, explained in plain English."), ("points-calculator.html", "Points calculator", "Estimate your points for skilled visas."),
  ("eligibility-checker.html", "Visa eligibility checker", "See which visas may suit you."), ("news.html", "News and updates", "Migration changes and hiring advice."),
  ("scam-alert.html", "Scam alert", "How to spot fake job offers and protect yourself."), ("hire.html", "Hire by job type", "Recruitment for more than 100 occupations.")]) + '</div>', soft=True)
P.append(("resources.html", "Guides and resources", "Guides, tools and news for skilled workers, families and employers.", "Resources", res))

# ======================= HIRE BY OCCUPATION =======================
HIRE_SUB = EMP_SUB[:2] + [("hire.html", "Hire by job type")] + EMP_SUB[2:]
def hire_page(dk, occ, desc):
    d = next(x for x in DIVS if x["key"] == dk)
    others = [o for o, _ in OCC[dk] if o != occ]
    form = f'''<div class="formcard"><h3 style="margin-bottom:14px">Request {occ.lower()} candidates</h3><form class="form" data-table="vacancies">
<input type="hidden" name="division" value="{dk}">
<label>Company name<input name="company" autocomplete="organization" required></label>
<label>Your name<input name="contact_name" autocomplete="name" required></label>
<label>Email<input name="email" type="email" autocomplete="email" required></label>
<label>Phone<input name="phone" type="tel" autocomplete="tel" required></label>
<label>Job title<input name="role" value="{occ}" required></label>
<label>Work location<input name="location" required placeholder="Town or city"></label>
<label>Number of positions<input name="positions" type="number" min="1" value="1"></label>
<label>Open to visa sponsorship?<select name="sponsorship"><option>Yes</option><option>No</option><option>Not sure, please advise</option></select></label>
<label class="full">About the role<textarea name="details" placeholder="Duties, licences, start date, salary"></textarea></label>{CONSENT}
<button class="btn pri" type="submit">Send my request</button>{status()}</form></div>'''
    body = hero(f"Hire a {occ.lower()}", f"Skilled {occ.lower()} candidates from Australia and overseas, found by our {d['name']} recruiters, with visa sponsorship handled in-house.", f"assets/img/{d['img']}.jpg", [("Employers", "employers.html"), ("Hire by job type", "hire.html"), (occ, "")], HIRE_SUB, "hire.html")
    body += band(f'''<div class="formwrap"><aside><h2>Recruiting {occ.lower()} roles</h2>
<p class="big">Our {d['name']} team finds {occ.lower()} candidates who {desc}. We work with {DIV_CTX[dk]}.</p>
{ticks(["Search of local candidates and our international talent network", "Interviews, skills checks and reference checks before you meet anyone", "Visa sponsorship advice and applications from our migration team", "Clear fees agreed in writing before we start"])}
<p><a class="go" href="recruitment-{dk}.html">About AWR {d['name']} →</a></p></aside>{form}</div>''')
    body += band(head("Can I sponsor an overseas " + occ.lower() + "?") + f'''<div class="split"><div><p class="big">Many skilled roles can be filled through employer sponsorship if the occupation is on the relevant occupation list and the salary meets the market rate and income threshold. Some regional employers can also use the 494 visa or a DAMA.</p></div>
<div>{ticks(["We check the current occupation lists for this role", "We explain labour market testing, costs and timing", "We prepare the sponsorship, nomination and visa"])}<p><a class="go" href="visa-employer-sponsorship.html">How employer sponsorship works →</a></p></div></div>''', soft=True)
    body += band(head(f"Other {d['name']} roles we recruit") + '<div class="pills">' + "".join(f'<a class="pill" href="hire-{slugify(o)}.html">{o}</a>' for o in others) + '</div>')
    return body

for dk, occs in OCC.items():
    for occ, desc in occs:
        P.append((f"hire-{slugify(occ)}.html", f"Hire a {occ.lower()} in Australia", f"Recruitment and visa sponsorship for {occ.lower()} roles.", "Employers", hire_page(dk, occ, desc)))

hub = hero("Hire by job type", "Specialist recruitment for more than 100 occupations across our divisions. Choose a role to see how we can help.", "assets/img/path-employers.jpg", [("Employers", "employers.html"), ("Hire by job type", "")], HIRE_SUB, "hire.html")
hub += band('<div class="occ-groups">' + "".join(f'<section><h2><a href="recruitment-{dk}.html">AWR {DNAME[dk]}</a></h2><ul>' + "".join(f'<li><a href="hire-{slugify(o)}.html">{o}</a></li>' for o, _ in occs) + '</ul></section>' for dk, occs in OCC.items() if occs) + '</div>'
  + '<p class="notice" style="margin-top:28px">Don\'t see your role? We recruit for many more occupations. <a href="submit-vacancy.html">Submit a vacancy</a> and tell us what you need.</p>')
P.append(("hire.html", "Hire by job type", "Recruitment for more than 100 occupations in Australia, Europe and around the world.", "Employers", hub))

# ======================= COMPANY AND EMPLOYER EXTRAS =======================
hot = hero("Free employer hotline", "Talk to an experienced consultant about a hard-to-fill role, salary levels or sponsorship options. There's no cost and no obligation.", "assets/img/path-employers.jpg", [("Employers", "employers.html"), ("Free employer hotline", "")], HIRE_SUB, "")
hot += band(f'''<div class="formwrap"><aside><h2>Request a free call-back</h2><p class="big">Tell us a little about your business and when to call. A consultant will ring you, usually within one business day.</p>
{ticks(["Market advice on salaries and candidate availability", "Whether visa sponsorship could work for the role", "Realistic timelines and costs", "No obligation to use our services"])}</aside>
<div class="formcard"><form class="form" data-table="enquiries" data-kind="contact"><input type="hidden" name="subject" value="Free employer hotline: call-back request">{CONTACT_FIELDS}<label>Company<input name="company" autocomplete="organization" required></label>
<label>Best time to call<select name="call_time"><option>Morning</option><option>Afternoon</option><option>Any time</option></select></label>
<label class="full">What would you like to discuss?<textarea name="message" required placeholder="The role, location, and anything you'd like advice on"></textarea></label>{CONSENT}
<button class="btn pri" type="submit">Request a call-back</button>{status()}</form></div></div>''')
P.append(("employer-hotline.html", "Free employer hotline", "Free advice for employers on hiring and visa sponsorship.", "Employers", hot))

eu = hero("Recruitment in Europe", "We connect skilled people with employers in Europe, and help European employers reach talent from around the world.", "assets/img/gal-3.jpg", [("Employers", "employers.html"), ("Europe", "")], HIRE_SUB, "")
eu += band(f'''<div class="split"><div><h2>For employers in Europe</h2><p class="big">Our recruiters source, screen and shortlist skilled candidates for European employers in engineering, health, IT, trades, hospitality and more.</p>
{ticks(["Search across our international candidate network", "Interviews, skills checks and references", "Support with relocation planning for the people you hire"])}<p><a class="btn pri" href="submit-vacancy.html">Submit a vacancy</a></p></div>
<div><h2>For candidates</h2><p class="big">Looking for work in Europe? Register your resume and tell us which countries interest you.</p>{ticks(["Roles in countries such as Germany, Ireland, the Netherlands and the United Kingdom", "Guidance on what employers look for", "Job alerts for new European roles"])}<p><a class="btn ghost" href="jobs.html?country=Germany">See jobs in Europe</a></p></div></div>
<p class="notice" style="margin-top:28px"><b>Please note:</b> our migration advice covers Australian visas only. For work permits in Europe, the employer and the relevant national authorities or advisers handle the process. We'll point you to the right information.</p>''')
P.append(("europe.html", "Recruitment in Europe", "Recruitment for employers and candidates in Europe.", "Employers", eu))

gl = hero("Global recruitment", "Wherever your business is, and wherever the right person is, we can help. We recruit for employers in Australia, Europe and around the world.", "assets/img/gal-6.jpg", [("Employers", "employers.html"), ("Global recruitment", "")], HIRE_SUB, "")
gl += band(head("Three markets, one team") + f'''<div class="vlib">
<a class="vcard" href="employers.html"><span class="vchip">Australia</span><h3>Our home market</h3><p>Local and international recruitment for Australian employers, with visa sponsorship handled by our own migration team.</p><small>Recruitment in Australia →</small></a>
<a class="vcard" href="europe.html"><span class="vchip">Europe</span><h3>Employers across Europe</h3><p>Skilled candidates for European employers in engineering, health, IT, trades, hospitality and more.</p><small>Recruitment in Europe →</small></a>
<a class="vcard" href="submit-vacancy.html"><span class="vchip">Global</span><h3>New Zealand and beyond</h3><p>Employers in New Zealand, the Middle East, Asia and elsewhere can use our search, screening and shortlisting.</p><small>Submit a vacancy →</small></a></div>''')
gl += band(f'''<div class="split"><div><h2>How global recruitment works</h2><ol class="vsteps"><li>Tell us about the role, the location and your timeline.</li><li>We search our international network and advertise where the best candidates are.</li><li>We interview, check skills and references, and send a shortlist.</li><li>We support offers and relocation planning, and for Australian roles our migration agents handle the visa.</li></ol></div>
<div><h2>For candidates</h2><p class="big">Open to moving abroad? Register once and tell us which countries interest you. We'll contact you about roles that match.</p>{ticks(["Roles in Australia, Europe and other countries", "Honest advice about each role and location", "We never charge candidates for a job"])}<p><a class="btn pri" href="submit-resume.html">Submit your resume</a></p></div></div>
<p class="notice" style="margin-top:28px"><b>Please note:</b> our migration advice covers Australian visas only. Outside Australia, the employer and the local authorities or advisers handle work permits. We'll help you find the right information.</p>''', soft=True)
P.append(("global.html", "Global recruitment", "Recruitment for employers in Australia, Europe and around the world.", "Employers", gl))

scam = hero("Scam alert", "Fake job offers and visa scams are common. Here's how to recognise them and how to check that you're really talking to us.", "assets/img/news-1.jpg", [("Resources", "resources.html"), ("Scam alert", "")], RES_SUB, "scam-alert.html")
scam += band(f'''<div class="split"><div><h2>Warning signs</h2>{ticks(["You're asked to pay for a job, a job offer or visa sponsorship", "The offer arrives on a messaging app from someone you don't know", "The pay seems too good for the work described", "You're pressured to decide or pay quickly", "Someone guarantees a visa outcome", "The email address doesn't match our official website domain"])}</div>
<div><h2>How we work</h2>{ticks(["We never ask candidates to pay for a job or for sponsorship", "We never offer 'free visas' or guaranteed outcomes", "We contact you from our official email domain or phone numbers listed on this website", "Migration advice is only given by registered migration agents, who you can check on the official register"])}</div></div>
<div class="notice" style="margin-top:32px"><b>Not sure if a message is from us?</b> Don't reply or pay. <a href="contact.html">Contact us</a> using the details on this website and we'll confirm. You can also report scams to Scamwatch (scamwatch.gov.au) and ReportCyber (cyber.gov.au).</div>''')
P.append(("scam-alert.html", "Scam alert", "How to recognise job and visa scams.", "Resources", scam))

car = hero("Careers at Aussie Worldwide Recruitment", "Join a team that helps people build new careers and helps businesses grow.", "assets/img/gal-5.jpg", [("About us", "about-us.html"), ("Careers", "")], None, "")
car += band(f'''<div class="formwrap"><aside><h2>Work with us</h2><p class="big">We're always keen to hear from recruiters, registered migration agents and support staff who care about doing things properly.</p>
{ticks(["Meaningful work changing people's lives", "Training and career development", "A supportive, multicultural team"])}<p class="notice">Looking for a job with one of our clients instead? <a href="jobs.html">Search jobs</a>.</p></aside>
<div class="formcard"><form class="form" data-table="applications"><input type="hidden" name="job_title" value="Careers at AWR (internal)"><input type="hidden" name="division" value="other">
<label>Full name<input name="name" autocomplete="name" required></label><label>Email<input name="email" type="email" autocomplete="email" required></label>
<label>Phone<input name="phone" type="tel" autocomplete="tel"></label><label>Location<input name="location" required></label>
<label>Role you're interested in<select name="interest"><option>Recruitment consultant</option><option>Registered migration agent</option><option>Administration and support</option><option>Other</option></select></label>
<label>Resume <small>PDF or Word, up to 5 MB</small><input name="resume" type="file" accept=".pdf,.doc,.docx,.rtf"></label>
<label class="full">Tell us about yourself<textarea name="message"></textarea></label>{CONSENT}
<button class="btn pri" type="submit">Send my details</button>{status()}</form></div></div>''')
P.append(("careers.html", "Careers", "Work at Aussie Worldwide Recruitment.", "", car))

# ======================= JOBS BY CITY =======================
CITIES = [("sydney", "Sydney", "New South Wales"), ("melbourne", "Melbourne", "Victoria"), ("brisbane", "Brisbane", "Queensland"), ("perth", "Perth", "Western Australia"),
          ("adelaide", "Adelaide", "South Australia"), ("canberra", "Canberra", "the Australian Capital Territory"), ("darwin", "Darwin", "the Northern Territory"), ("hobart", "Hobart", "Tasmania")]
CAN_SUB2 = CAN_SUB[:2] + [("jobs-by-city.html", "Jobs by city")] + CAN_SUB[2:]
for k, c, st in CITIES:
    b = hero(f"Jobs in {c}", f"Current roles in {c} and across {st}, with employers who welcome skilled local and international candidates.", "assets/img/path-jobseekers.jpg", [("Candidates", "candidates.html"), ("Jobs by city", "jobs-by-city.html"), (c, "")], CAN_SUB2, "jobs-by-city.html")
    b += band(head(f"Latest jobs in {c}") + f'<div class="jlist" data-q="{c}" data-limit="20"></div><p style="margin-top:20px"><a class="btn ghost" href="jobs.html?q={c}">Search all {c} jobs</a> <a class="btn pri" href="job-alerts.html">Get job alerts</a></p>')
    regional = "" if c in ("Sydney", "Melbourne", "Brisbane") else f" For migration purposes, {c} is a designated regional area, which can open up extra visa options such as the 494 and 491."
    b += band(f'<div class="split"><div><h2>Working in {c}</h2><p class="big">Employers in {c} regularly look for skilled people in health, trades, engineering, IT and hospitality.{regional}</p></div><div>{ticks(["Register your resume so we can match you with new roles", "Set up alerts for " + c, "Ask about visa sponsorship if you're overseas"])}</div></div>', soft=True)
    P.append((f"jobs-{k}.html", f"Jobs in {c}", f"Current jobs in {c}, {st}.", "Candidates", b))
jc = hero("Jobs by city", "Browse roles by location across Australia.", "assets/img/path-jobseekers.jpg", [("Candidates", "candidates.html"), ("Jobs by city", "")], CAN_SUB2, "jobs-by-city.html")
jc += band('<div class="vlib">' + "".join(f'<a class="vcard" href="jobs-{k}.html"><h3>{c}</h3><p>Jobs in {c} and across {st}.</p></a>' for k, c, st in CITIES) + f'<a class="vcard" href="europe.html"><h3>Europe</h3><p>Roles with employers in Europe.</p></a><a class="vcard" href="global.html"><h3>Worldwide</h3><p>Roles with employers in other countries.</p></a></div>')
P.append(("jobs-by-city.html", "Jobs by city", "Browse jobs by location across Australia.", "Candidates", jc))

PAGES3 = P

NAV = {
 "Migration": MIG_SUB2 + VISA_TOOLS,
 "Employers": [("employers.html", "Overview"), ("submit-vacancy.html", "Submit a vacancy"), ("hire.html", "Hire by job type"), ("visa-employer-sponsorship.html", "Sponsor a worker"), ("executive-search.html", "Executive search"), ("employer-hotline.html", "Free employer hotline"), ("global.html", "Global recruitment"), ("europe.html", "Recruitment in Europe"), ("employer-faqs.html", "Employer FAQs")],
 "Candidates": [("jobs.html", "Search jobs"), ("jobs-by-city.html", "Jobs by city"), ("submit-resume.html", "Submit your resume"), ("job-alerts.html", "Job alerts"), ("guide-find-a-sponsor.html", "Find a sponsor"), ("jobseeker-faqs.html", "Jobseeker FAQs")],
 "Resources": [("resources.html", "Guides and resources"), ("news.html", "News"), ("visas.html", "Visa library"), ("scam-alert.html", "Scam alert"), ("careers.html", "Careers at AWR"), ("contact.html", "Contact us")],
}
