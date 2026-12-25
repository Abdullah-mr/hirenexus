"""Migration, employer, candidate, resources, contact and legal pages.
Imported by build_pages.py, which wraps each body with the shared nav and footer.
Each entry in PAGES2 is (filename, title, description, section, body)."""
from divisions import DIVS, hexicon

def ico(d):
    return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{d}</svg>'
CHECK = ico('<path d="M5 12l5 5 9-10"/>')
I = {
 "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/>',
 "brief": '<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M8 7V5a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2M3 13h18"/>',
 "star": '<path d="M12 3l2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1L3.2 9.5l6.1-.9z"/>',
 "map": '<path d="M9 4L3 6v14l6-2 6 2 6-2V4l-6 2z"/><path d="M9 4v14M15 6v14"/>',
 "doc": '<path d="M14 3H6v18h12V7z"/><path d="M14 3v4h4M9 13h6M9 17h6"/>',
 "users": '<circle cx="9" cy="8" r="3"/><path d="M3 20a6 6 0 0 1 12 0M16 11a3 3 0 1 0 0-6M21 20a6 6 0 0 0-4-5.6"/>',
 "home": '<path d="M3 11l9-7 9 7v9H3z"/><path d="M9 20v-6h6v6"/>',
 "chat": '<path d="M21 12a8 8 0 0 1-11.6 7.1L4 20.5l1.4-4.9A8 8 0 1 1 21 12z"/>',
 "search": '<circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/>',
 "bell": '<path d="M6 9a6 6 0 0 1 12 0c0 7 3 8 3 8H3s3-1 3-8"/><path d="M10 21h4"/>',
 "shield": '<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M9 12l2 2 4-4"/>',
 "phone": '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/>',
 "upload": '<path d="M12 16V4M7 9l5-5 5 5"/><path d="M4 16v4h16v-4"/>',
 "check": '<circle cx="12" cy="12" r="9"/><path d="M8 12l3 3 5-6"/>',
 "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 "book": '<path d="M4 4h6a2 2 0 0 1 2 2v14a2 2 0 0 0-2-2H4zM20 4h-6a2 2 0 0 0-2 2v14a2 2 0 0 1 2-2h6z"/>',
}
def pi(k): return f'<i class="pi">{ico(I[k])}</i>'

def hero(title, lead, img, crumbs, sub=None, current=""):
    cr = " / ".join(f'<a href="{u}">{t}</a>' if u else f'<span>{t}</span>' for t, u in crumbs)
    nav = ""
    if sub:
        nav = '<div class="subnav" role="navigation" aria-label="In this section">' + "".join(f'<a href="{u}"{" aria-current=\"page\"" if u == current else ""}>{t}</a>' for u, t in sub) + '</div>'
    return f'''<header class="phero band">
  <img class="phero-bg" src="{img}" alt="">
  <div class="wrap">
    <p class="crumb"><a href="index.html">Home</a> / {cr}</p>
    <h1>{title}</h1>
    <p class="lead">{lead}</p>
    {nav}
  </div>
</header>'''

def band(inner, soft=False, id=""):
    return f'<section class="band{" soft" if soft else ""}"{f" id={chr(34)}{id}{chr(34)}" if id else ""}>\n  <div class="wrap">{inner}</div>\n</section>'
def head(h, p=""): return f'<div class="head"><h2>{h}</h2>{f"<p>{p}</p>" if p else ""}</div>'
def faq(items): return '<div class="faq">' + "".join(f'<details><summary>{q}</summary><div>{"".join(f"<p>{x}</p>" for x in a.split(chr(10)))}</div></details>' for q, a in items) + '</div>'
def ticks(items): return '<ul class="ticks">' + "".join(f'<li>{CHECK}<span>{t}</span></li>' for t in items) + '</ul>'
def cards(items, cls="cards3"):
    return f'<div class="{cls}">' + "".join(f'<a class="card" href="{u}">{pi(k)}<h3>{t}</h3><p>{d}</p><span class="go">{g} →</span></a>' for k, t, d, u, g in items) + '</div>'

DIV_OPTS = "".join(f'<option value="{d["key"]}">{d["name"]}</option>' for d in DIVS)
CONSENT = '<label class="consent full"><input type="checkbox" name="_consent" required> <span>I agree to the <a href="privacy.html" target="_blank">privacy policy</a> and to being contacted about this enquiry.</span></label>'
def status(): return '<p class="fstatus" role="status" aria-live="polite"></p>'
CONTACT_FIELDS = '''<label>Full name<input name="name" autocomplete="name" required></label>
<label>Email<input name="email" type="email" autocomplete="email" required></label>
<label>Phone <small>with country code</small><input name="phone" type="tel" autocomplete="tel"></label>'''

# ======================= MIGRATION =======================
MIG_SUB = [("migration.html", "Overview"), ("migration-employer-sponsored.html", "Employer sponsored"), ("migration-skilled.html", "Skilled visas"),
           ("migration-regional.html", "Regional visas"), ("migration-labour-agreements.html", "Labour agreements"), ("migration-other-visas.html", "Other visas"),
           ("migration-consulting.html", "Immigration consulting"), ("visa-assessment.html", "Free visa assessment")]
MIG_DISC = '<p class="notice" style="margin-top:28px"><b>General information only.</b> Visa rules, occupation lists, salary thresholds and fees change often. This page is a plain-English overview, not migration advice. Our registered migration agents will check the current rules for your situation before you apply.</p>'
VLINK = {"482": "482-skills-in-demand", "186": "186-employer-nomination", "494": "494-employer-sponsored-regional", "400": "400-short-stay-specialist", "407": "407-training",
         "189": "189-skilled-independent", "190": "190-skilled-nominated", "491": "491-skilled-work-regional", "485": "485-temporary-graduate", "191": "191-skilled-regional",
         "DAMA": "dama", "Family": "family-visas", "500": "500-student", "600": "600-visitor", "417 / 462": "working-holiday", "408": "408-temporary-activity",
         "858": "858-national-innovation", "Business": "business-visas", "155 / 157": "resident-return"}
def visa_items(items):
    more = lambda n: f'<p><a class="go" href="visa-{VLINK[n]}.html">Read the full guide →</a></p>' if n in VLINK else ""
    return '<div class="visa-list">' + "".join(f'<article class="visa-item"><em>{n}</em><h3>{t}</h3><p>{d}</p>{"<ul>" + "".join(f"<li>{x}</li>" for x in pts) + "</ul>" if pts else ""}{more(n)}</article>' for n, t, d, pts in items) + '</div>'
def mig_cta():
    return band(f'''<div class="two">
  <a class="act" href="visa-assessment.html">{pi("check")}<div><h3>Not sure which visa fits?</h3><p>Answer a few questions and a registered migration agent will review your options.</p><b>Get a free visa assessment →</b></div></a>
  <a class="act" href="submit-vacancy.html">{pi("brief")}<div><h3>Employer looking to sponsor?</h3><p>We can find the right person and handle the sponsorship together.</p><b>Submit a vacancy →</b></div></a>
</div>''', soft=True)

migration = hero("Australian migration services", "Registered migration agents working alongside our recruiters, helping employers sponsor skilled staff and helping skilled people, families and students make the move to Australia.", "assets/img/banner-migrate.jpg", [("Migration", "")], MIG_SUB, "migration.html") + band(f'''
<div class="split"><div><p class="kick">Why it matters</p><h2>The right visa, the first time</h2>
<p class="big">Australia's migration program is detailed and changes often. A strong application starts with the right visa choice and complete evidence. Our team assesses your eligibility first, explains the options and costs in writing, then prepares and lodges your application and keeps you updated until a decision.</p>
{ticks(["Advice from registered migration agents", "Recruitment and sponsorship handled by one team", "Clear written fee agreements before work starts", "Regular updates from lodgement to decision"])}</div>
<div class="pic"><img src="assets/img/rx-migration.jpg" alt="Migration agent reviewing documents with a client" loading="lazy"></div></div>''') + band(head("Visa services", "Choose a category to see the visas we help with.") + cards([
  ("brief", "Employer sponsored visas", "Skills in Demand (482), Employer Nomination Scheme (186), regional sponsorship (494) and short-term work visas.", "migration-employer-sponsored.html", "Employer sponsored"),
  ("star", "Skilled visas", "Points-tested visas for skilled professionals: 189, 190 and 491, plus the Temporary Graduate visa (485).", "migration-skilled.html", "Skilled visas"),
  ("map", "Regional visas", "Visas that reward living and working in regional Australia, with a pathway to permanent residence through the 191.", "migration-regional.html", "Regional visas"),
  ("doc", "Labour agreements", "Company-specific, industry and Designated Area Migration Agreements for employers with ongoing needs.", "migration-labour-agreements.html", "Labour agreements"),
  ("home", "Other visas", "Partner and family, student, visitor, working holiday, business and innovation, and resident return visas.", "migration-other-visas.html", "Other visas"),
  ("shield", "Immigration consulting", "Sponsor compliance, refusals and reviews, and strategy advice for businesses and individuals.", "migration-consulting.html", "Consulting"),
]), soft=True) + band(head("How we work") + '''<ol class="flow">
<li><span class="n">1</span><h3>Free assessment</h3><p>Tell us about your situation using our visa assessment form, or call us.</p></li>
<li><span class="n">2</span><h3>Consultation</h3><p>A registered migration agent explains your options, timing and costs.</p></li>
<li><span class="n">3</span><h3>Written agreement</h3><p>You receive our services agreement and fee estimate before any work starts.</p></li>
<li><span class="n">4</span><h3>Evidence and lodgement</h3><p>We prepare a checklist, review your documents and lodge the application.</p></li>
<li><span class="n">5</span><h3>Updates to decision</h3><p>We deal with the Department for you and keep you informed at every step.</p></li>
<li><span class="n">6</span><h3>After the grant</h3><p>We explain your visa conditions and help with renewals or next steps.</p></li></ol>''' + MIG_DISC) + mig_cta()

employer_sponsored = hero("Employer sponsored visas", "When the right person is overseas, sponsorship lets Australian businesses bring them on board. We handle the sponsorship, nomination and visa as one coordinated process.", "assets/img/banner-sponsor.jpg", [("Migration", "migration.html"), ("Employer sponsored", "")], MIG_SUB, "migration-employer-sponsored.html") + band(head("Visas we help with") + visa_items([
  ("482", "Skills in Demand visa", "A temporary work visa of up to four years for skilled workers sponsored by an approved Australian employer. It replaced the Temporary Skill Shortage visa in December 2024.", ["Specialist Skills stream for highly paid roles", "Core Skills stream for occupations on the Core Skills Occupation List", "Labour Agreement stream for employers with a labour agreement", "A possible pathway to permanent residence through the 186"]),
  ("186", "Employer Nomination Scheme", "A permanent visa for skilled workers nominated by an Australian employer.", ["Temporary Residence Transition stream for current 482 holders", "Direct Entry stream for people with the required skills assessment and experience", "Labour Agreement stream"]),
  ("494", "Skilled Employer Sponsored Regional", "A provisional visa for skilled workers sponsored by an employer in regional Australia, with a pathway to permanent residence through the 191.", []),
  ("400", "Temporary Work (Short Stay Specialist)", "For highly specialised, short-term, non-ongoing work in Australia.", []),
  ("407", "Training visa", "For workplace-based occupational training or professional development with an approved sponsor.", []),
])) + band(head("How employer sponsorship works", "Three linked applications, which we prepare together.") + '''<div class="cards3">
<article class="card"><span class="vchip">Step 1</span><h3>Become a sponsor</h3><p>Your business applies to be an approved Standard Business Sponsor. We check your eligibility and prepare the application.</p></article>
<article class="card"><span class="vchip">Step 2</span><h3>Nominate the role</h3><p>You nominate the position, showing it is genuine, that labour market testing is done where required, and that you will pay the market salary.</p></article>
<article class="card"><span class="vchip">Step 3</span><h3>Visa application</h3><p>Your new employee applies for the visa with evidence of skills, experience, English and health and character.</p></article></div>''' + f'''
<div class="split" style="margin-top:48px"><div><h2>Sponsor obligations</h2><p class="big">Approved sponsors take on ongoing obligations, such as paying the nominated salary, keeping records, and telling the Department about certain changes. We explain these clearly and can help you stay compliant.</p></div>
<div>{ticks(["Find the right candidate through our recruiters", "Check sponsorship and nomination eligibility", "Prepare and lodge all three applications", "Ongoing compliance support after approval"])}</div></div>''' + MIG_DISC, soft=True) + mig_cta()

skilled = hero("Skilled visas", "Points-tested visas for skilled professionals who want to live and work in Australia, with or without an employer sponsor.", "assets/img/path-visa.jpg", [("Migration", "migration.html"), ("Skilled visas", "")], MIG_SUB, "migration-skilled.html") + band(head("Visas we help with") + visa_items([
  ("189", "Skilled Independent visa", "A permanent visa for invited skilled workers who are not sponsored by an employer, a state or territory, or a family member.", ["Must be invited after submitting an Expression of Interest in SkillSelect", "Points-tested"]),
  ("190", "Skilled Nominated visa", "A permanent visa for skilled workers nominated by an Australian state or territory government.", ["Each state sets its own occupation lists and criteria", "Points-tested"]),
  ("491", "Skilled Work Regional (Provisional) visa", "A five-year provisional visa for skilled workers nominated by a state or territory, or sponsored by an eligible relative, to live and work in regional Australia.", ["Pathway to permanent residence through the 191"]),
  ("485", "Temporary Graduate visa", "For international students who have recently completed eligible study in Australia, so they can gain work experience.", []),
])) + band(head("What skilled visas usually need", "The details depend on the visa and your occupation.") + '''<div class="cards4">
<article class="card">''' + pi("doc") + '''<h3>Skills assessment</h3><p>A positive assessment of your qualifications and experience from the relevant assessing authority.</p></article>
<article class="card">''' + pi("chat") + '''<h3>English</h3><p>An accepted English test result at the level the visa requires, or a passport from an exempt country.</p></article>
<article class="card">''' + pi("star") + '''<h3>Points</h3><p>Points for age, English, experience, qualifications and more, at or above the current pass mark.</p></article>
<article class="card">''' + pi("check") + '''<h3>Invitation</h3><p>An invitation through SkillSelect after lodging an Expression of Interest, and a nomination where needed.</p></article></div>''' + MIG_DISC, soft=True) + mig_cta()

regional = hero("Regional visas", "Visas for skilled people ready to build a life outside Australia's largest cities, and for regional employers who need them.", "assets/img/div-agriculture.jpg", [("Migration", "migration.html"), ("Regional visas", "")], MIG_SUB, "migration-regional.html") + band(head("Regional pathways") + visa_items([
  ("494", "Skilled Employer Sponsored Regional", "Sponsored by an employer in a designated regional area. Holders live and work in regional Australia.", []),
  ("491", "Skilled Work Regional (Provisional)", "Nominated by a state or territory, or sponsored by an eligible relative living in a designated regional area.", []),
  ("191", "Permanent Residence (Skilled Regional)", "Permanent residence for 494 and 491 holders who have lived and worked in regional Australia and met the income requirement.", []),
  ("DAMA", "Designated Area Migration Agreements", "Agreements between the Australian Government and a regional area that give local employers access to more occupations and some concessions.", []),
])) + band(f'''<div class="split"><div><h2>Why regional Australia?</h2><p class="big">Regional areas offer strong demand for skilled workers in health, trades, agriculture, mining and hospitality, along with more affordable living. Regional visas can also offer additional points, more occupations and a clear pathway to permanent residence.</p>
{ticks(["Larger range of eligible occupations", "Pathway to permanent residence through the 191", "Employers in our Mining, Agriculture, Care and Hospitality divisions are often regional"])}</div>
<div class="pic"><img src="assets/img/rx-agriculture.jpg" alt="Workers on a regional farm" loading="lazy"></div></div>''' + MIG_DISC, soft=True) + mig_cta()

labour = hero("Labour agreements", "For employers with ongoing or large-scale needs that the standard sponsorship program can't meet.", "assets/img/div-mining.jpg", [("Migration", "migration.html"), ("Labour agreements", "")], MIG_SUB, "migration-labour-agreements.html") + band(head("Types of agreement") + '''<div class="cards3">
<article class="card">''' + pi("brief") + '''<h3>Company-specific agreements</h3><p>Negotiated between one business and the Australian Government when there is a genuine skill need not covered by standard visas or an industry agreement.</p></article>
<article class="card">''' + pi("users") + '''<h3>Industry labour agreements</h3><p>Pre-set terms for particular industries, such as aged care, meat processing, dairy, fishing and others, so eligible employers can apply on known terms.</p></article>
<article class="card">''' + pi("map") + '''<h3>Designated Area Migration Agreements</h3><p>Region-based agreements that let employers in a designated area access more occupations and concessions.</p></article></div>''') + band(f'''<div class="split"><div><h2>How we help</h2>{ticks(["Check whether an agreement is right for your business", "Gather evidence of the skill need and local recruitment", "Prepare the request and negotiate terms", "Recruit candidates and lodge nominations and visas under the agreement"])}</div>
<div><p class="big">Labour agreements take time and careful evidence. Because we also recruit, we can show the genuine efforts made to hire locally, then fill approved positions with qualified overseas workers.</p></div></div>''' + MIG_DISC, soft=True) + mig_cta()

other = hero("Other visas", "Visas for partners and families, students, visitors, young travellers, business people and returning residents.", "assets/img/path-visa.jpg", [("Migration", "migration.html"), ("Other visas", "")], MIG_SUB, "migration-other-visas.html") + band(head("Visas we help with") + visa_items([
  ("Family", "Partner and family visas", "Partner, parent, child and other family visas for relatives of Australian citizens, permanent residents and eligible New Zealand citizens.", []),
  ("500", "Student visa", "For full-time study at an Australian education provider.", []),
  ("600", "Visitor visa", "For tourism, visiting family or friends, or short business visitor activities.", []),
  ("417 / 462", "Working Holiday and Work and Holiday visas", "For young people from eligible countries to holiday and work in Australia for up to a year, with options to extend.", []),
  ("408", "Temporary Activity visa", "For specific short-term activities such as events, research, sport or entertainment.", []),
  ("858", "National Innovation visa", "A permanent visa for people with an internationally recognised record of exceptional achievement in their field.", []),
  ("Business", "Business visas", "Visas for business owners, investors and entrepreneurs, depending on the programs currently open.", []),
  ("155 / 157", "Resident Return visas", "For permanent residents and former citizens who want to keep or regain the right to travel to and from Australia.", []),
]) + MIG_DISC) + mig_cta()

consulting = hero("Immigration consulting", "Practical advice for businesses and individuals on compliance, complex cases, refusals and long-term migration plans.", "assets/img/news-1.jpg", [("Migration", "migration.html"), ("Immigration consulting", "")], MIG_SUB, "migration-consulting.html") + band(head("How we can help") + '''<div class="cards3">
<article class="card">''' + pi("shield") + '''<h3>Sponsor compliance</h3><p>Reviews of your sponsorship records and processes, help with Department monitoring, and training for HR teams.</p></article>
<article class="card">''' + pi("doc") + '''<h3>Refusals and reviews</h3><p>Advice after a visa refusal or cancellation, and applications for review at the Administrative Review Tribunal where available.</p></article>
<article class="card">''' + pi("map") + '''<h3>Migration strategy</h3><p>Long-term plans for workforce needs, or for individuals mapping a path from temporary to permanent residence.</p></article>
<article class="card">''' + pi("users") + '''<h3>Business workforce planning</h3><p>Matching visa options to your hiring plans, budget and timelines.</p></article>
<article class="card">''' + pi("clock") + '''<h3>Paid consultations</h3><p>A detailed one-on-one session with a registered migration agent about your specific circumstances.</p></article>
<article class="card">''' + pi("chat") + '''<h3>Second opinions</h3><p>A review of an application or advice you have already received before you lodge.</p></article></div>''' + MIG_DISC) + band(f'''<div class="formwrap"><aside><h2>Book a consultation</h2><p>Tell us what you need help with and we'll arrange a time with a registered migration agent. We'll confirm any consultation fee before booking.</p></aside>
<div class="formcard"><form class="form" data-table="enquiries" data-kind="consultation">
{CONTACT_FIELDS}<label>I am<select name="who"><option>An employer</option><option>An individual</option></select></label>
<label class="full">How can we help?<textarea name="message" required></textarea></label>{CONSENT}
<button class="btn pri" type="submit">Request a consultation</button>{status()}</form></div></div>''', soft=True)

assessment = hero("Free visa assessment", "Answer a few questions about yourself and a registered migration agent will review your options for working or living in Australia.", "assets/img/path-visa.jpg", [("Migration", "migration.html"), ("Free visa assessment", "")], MIG_SUB, "visa-assessment.html") + band(f'''<div class="formwrap"><aside><h2>What happens next</h2><p>We review every assessment personally. If there's a visa that could suit you, we'll contact you to talk through it, including timing and costs.</p>
{ticks(["Free, with no obligation", "Reviewed by our migration team", "Usually answered within 3 business days"])}
<p class="notice">This assessment is for Australian visas only. For jobs in Europe, <a href="submit-resume.html">submit your resume</a> and our recruiters will be in touch.</p></aside>
<div class="formcard"><form class="form" data-table="enquiries" data-kind="visa_assessment">
{CONTACT_FIELDS}<label>Country of citizenship<input name="citizenship" required></label>
<label>Where do you live now?<input name="current_country" required></label>
<label>Age<select name="age" required><option value="">Choose</option><option>Under 18</option><option>18–24</option><option>25–32</option><option>33–39</option><option>40–44</option><option>45 or over</option></select></label>
<label>Your occupation<input name="occupation" required placeholder="e.g. Registered nurse"></label>
<label>Years of experience<select name="experience"><option>Less than 1</option><option>1–2</option><option>3–4</option><option>5–7</option><option>8 or more</option></select></label>
<label>Highest qualification<select name="qualification"><option>Secondary school</option><option>Trade certificate</option><option>Diploma</option><option>Bachelor degree</option><option>Master degree</option><option>Doctorate</option></select></label>
<label>English level<select name="english"><option>Not tested yet</option><option>Competent (e.g. IELTS 6 each band)</option><option>Proficient (e.g. IELTS 7 each band)</option><option>Superior (e.g. IELTS 8 each band)</option><option>Passport from an English-speaking country</option></select></label>
<label>Visa you're interested in<select name="visa_interest"><option>Not sure</option><option>Employer sponsored (482, 186, 494)</option><option>Skilled (189, 190, 491)</option><option>Partner or family</option><option>Student</option><option>Visitor</option><option>Other</option></select></label>
<label>Do you have a job offer in Australia?<select name="job_offer"><option>No</option><option>Yes</option><option>In discussion</option></select></label>
<label class="full">Anything else we should know?<textarea name="message" placeholder="Family members, previous visas, refusals, your plans"></textarea></label>{CONSENT}
<button class="btn pri" type="submit">Send my assessment</button>{status()}</form></div></div>''')

# ======================= EMPLOYERS =======================
EMP_SUB = [("employers.html", "Overview"), ("submit-vacancy.html", "Submit a vacancy"), ("executive-search.html", "Executive search"), ("migration-employer-sponsored.html", "Sponsor a worker"), ("employer-faqs.html", "Employer FAQs")]
divs_cards = '<div class="others">' + "".join(f'<a class="oth" href="recruitment-{d["key"]}.html">{hexicon(d)}<span>AWR {d["name"]}</span></a>' for d in DIVS) + '</div>'
employers = hero("Recruitment for employers", "Skilled local and international staff for businesses in Australia, Europe and around the world, with Australian visa sponsorship handled by our own registered migration agents.", "assets/img/path-employers.jpg", [("Employers", "")], EMP_SUB, "employers.html") + band(head("How we can help") + cards([
  ("users", "Permanent recruitment", "Search, screening, interviews and reference checks for permanent roles in eleven industries.", "submit-vacancy.html", "Submit a vacancy"),
  ("globe", "International recruitment", "Access to skilled candidates worldwide when the local market can't supply the people you need.", "submit-vacancy.html", "Hire from overseas"),
  ("brief", "Visa sponsorship", "Sponsorship, nomination and visa applications prepared alongside recruitment.", "migration-employer-sponsored.html", "Sponsor a worker"),
  ("star", "Executive search", "Confidential searches for senior leaders and hard-to-find specialists.", "executive-search.html", "Executive search"),
  ("doc", "Labour agreements", "Support for employers who need workers at scale through a labour agreement or DAMA.", "migration-labour-agreements.html", "Labour agreements"),
  ("phone", "Free employer hotline", "Talk to a consultant about a role, salary levels or sponsorship options at no cost.", "contact.html", "Call us"),
])) + band(head("Our three-step process") + '''<ol class="flow">
<li><span class="n">1</span><h3>Tell us what you need</h3><p>Share the role, skills, location, salary and timing. We'll advise on the market and whether sponsorship could help.</p></li>
<li><span class="n">2</span><h3>We find and screen</h3><p>Our specialists search local and international talent, interview, test and check references, then send you a shortlist.</p></li>
<li><span class="n">3</span><h3>Hire with support</h3><p>We coordinate interviews and offers, and for Australian roles our migration agents manage any visa needed.</p></li></ol>''', soft=True) + band(head("Specialist divisions", "Recruiters who know your industry.") + divs_cards) + band(f'''<div class="two">
<a class="act" href="submit-vacancy.html">{pi("brief")}<div><h3>Ready to hire?</h3><p>Send us your vacancy and a consultant will call you within one business day.</p><b>Submit a vacancy →</b></div></a>
<a class="act" href="employer-faqs.html">{pi("chat")}<div><h3>Questions first?</h3><p>Fees, guarantees, timelines and sponsorship, answered.</p><b>Read employer FAQs →</b></div></a></div>''', soft=True)

vacancy = hero("Submit a vacancy", "Tell us about the role and a specialist consultant will contact you within one business day.", "assets/img/path-employers.jpg", [("Employers", "employers.html"), ("Submit a vacancy", "")], EMP_SUB, "submit-vacancy.html") + band(f'''<div class="formwrap"><aside><h2>What happens next</h2>
<ol class="flow" style="grid-template-columns:minmax(0,1fr)"><li><span class="n">1</span><h3>We call you</h3><p>To understand the role, your team and timing.</p></li><li><span class="n">2</span><h3>We agree terms</h3><p>Our fees and guarantee are confirmed in writing.</p></li><li><span class="n">3</span><h3>We start searching</h3><p>You'll get regular updates and a shortlist.</p></li></ol></aside>
<div class="formcard"><form class="form" data-table="vacancies">
<label>Company name<input name="company" autocomplete="organization" required></label>
<label>Your name<input name="contact_name" autocomplete="name" required></label>
<label>Email<input name="email" type="email" autocomplete="email" required></label>
<label>Phone<input name="phone" type="tel" autocomplete="tel" required></label>
<label>Job title<input name="role" required placeholder="e.g. Heavy diesel fitter"></label>
<label>Industry<select name="division" required><option value="">Choose</option>{DIV_OPTS}<option value="other">Other</option></select></label>
<label>Work location<input name="location" required placeholder="Town or city, country"></label>
<label>Number of positions<input name="positions" type="number" min="1" value="1"></label>
<label>Employment type<select name="work_type"><option>Full time</option><option>Part time</option><option>Contract</option><option>Casual</option></select></label>
<label>Salary range<input name="salary" placeholder="e.g. $90k–$100k"></label>
<label class="full">Open to candidates who need visa sponsorship?<select name="sponsorship"><option>Yes</option><option>No</option><option>Not sure, please advise</option></select></label>
<label class="full">About the role<textarea name="details" placeholder="Main duties, required skills and licences, start date"></textarea></label>{CONSENT}
<button class="btn pri" type="submit">Submit vacancy</button>{status()}</form></div></div>''')

execsearch = hero("Executive search", "Confidential, research-led searches for senior leaders and specialists who rarely apply to advertised roles.", "assets/img/gal-2.jpg", [("Employers", "employers.html"), ("Executive search", "")], EMP_SUB, "executive-search.html") + band(f'''<div class="split"><div><h2>Leaders who move your business forward</h2><p class="big">Senior appointments shape a business for years. Our executive search service maps the market, approaches proven leaders directly and assesses them in depth, while keeping your search confidential.</p>
{ticks(["Market mapping and direct approach", "In-depth interviews and referencing", "Confidential process from start to finish", "Searches across Australia, Europe and beyond", "Visa support for international appointments to Australian roles"])}</div>
<div class="pic"><img src="assets/img/news-1.jpg" alt="Leadership team meeting" loading="lazy"></div></div>''') + band(head("Our search process") + '''<ol class="flow">
<li><span class="n">1</span><h3>Briefing</h3><p>We define the role, the leadership qualities you need and the measures of success.</p></li>
<li><span class="n">2</span><h3>Research</h3><p>We map target organisations and identify people with the right track record.</p></li>
<li><span class="n">3</span><h3>Approach</h3><p>We contact candidates discreetly and present the opportunity.</p></li>
<li><span class="n">4</span><h3>Assessment</h3><p>Structured interviews, referencing and, if you wish, psychometric testing.</p></li>
<li><span class="n">5</span><h3>Shortlist</h3><p>A detailed report on each finalist to support your decision.</p></li>
<li><span class="n">6</span><h3>Offer and onboarding</h3><p>We help negotiate the offer and stay in touch through the first months.</p></li></ol>''', soft=True) + band(f'''<div class="formwrap"><aside><h2>Start a confidential conversation</h2><p>Tell us a little about the appointment. A senior consultant will contact you directly.</p></aside>
<div class="formcard"><form class="form" data-table="enquiries" data-kind="executive_search">
{CONTACT_FIELDS}<label>Company<input name="company" required></label>
<label class="full">Role and location<input name="subject" required placeholder="e.g. General Manager, Operations, Perth"></label>
<label class="full">Anything else?<textarea name="message"></textarea></label>{CONSENT}
<button class="btn pri" type="submit">Send enquiry</button>{status()}</form></div></div>''')

empfaq = hero("Employer FAQs", "Answers to the questions employers ask us most often.", "assets/img/step-3.jpg", [("Employers", "employers.html"), ("Employer FAQs", "")], EMP_SUB, "employer-faqs.html") + band(faq([
  ("How much does recruitment cost?", "Our fees depend on the role, the salary and whether the search is local or international. We always agree fees in writing before we start, and there is no charge to discuss your needs."),
  ("How long does it take to fill a role?", "Local roles are often filled within a few weeks. International hires take longer because of skills assessments, registration and visa processing. We give you an estimated timeline at the start."),
  ("Do you offer a replacement guarantee?", "Yes. If an eligible placement doesn't work out within the agreed guarantee period, we help you find a replacement under the terms of your agreement. Migration fees and government charges are not covered."),
  ("Can you recruit for roles in Europe?", "Yes. We recruit for employers in several European countries. Our migration services cover Australian visas only, so for European roles we work with you and the candidate on the right-to-work steps in that country."),
  ("Can my business sponsor an overseas worker?", "Many Australian businesses can, if they are lawfully operating, the role is genuine and on an eligible occupation list, and they pay the market salary. Our registered migration agents will check your eligibility."),
  ("What does sponsoring a worker cost?", "Costs include government charges such as the sponsorship and nomination fees and the Skilling Australians Fund levy, plus professional fees. We give you a full written estimate before you commit."),
  ("Do you check candidates' qualifications and references?", "Yes. We interview every shortlisted candidate, check references, and verify licences, registrations and qualifications relevant to the role."),
  ("Do you supply temporary or contract staff?", "Yes, for some roles and locations. Tell us what you need when you submit your vacancy and we'll advise."),
]))

# ======================= CANDIDATES =======================
CAN_SUB = [("candidates.html", "Overview"), ("jobs.html", "Search jobs"), ("submit-resume.html", "Submit your resume"), ("job-alerts.html", "Job alerts"), ("jobseeker-faqs.html", "Jobseeker FAQs")]
candidates = hero("Jobs for skilled people", "Roles across Australia, Europe and around the world in eleven industries, with Australian visa support from our own migration agents.", "assets/img/path-jobseekers.jpg", [("Candidates", "")], CAN_SUB, "candidates.html") + band(head("Start here") + cards([
  ("search", "Search jobs", "Browse current roles by industry, location and visa sponsorship.", "jobs.html", "Search jobs"),
  ("upload", "Submit your resume", "Not seeing the right role? Send us your resume and we'll match you as jobs come in.", "submit-resume.html", "Submit resume"),
  ("bell", "Job alerts", "Get an email when new jobs in your industry and location are listed.", "job-alerts.html", "Set up alerts"),
  ("globe", "Visa-sponsored jobs", "Roles where the employer is open to sponsoring an overseas worker.", "jobs.html?visa=1", "View sponsored jobs"),
  ("check", "Free visa assessment", "Find out which Australian visas might suit you.", "visa-assessment.html", "Check my options"),
  ("shield", "Stay safe from scams", "We never ask candidates to pay for a job offer. Learn the warning signs.", "post.html?slug=spot-a-fake-job-offer", "Read the guide"),
])) + band(head("How we help you") + '''<ol class="flow">
<li><span class="n">1</span><h3>Apply or register</h3><p>Apply for a job, or send your resume so we can match you to future roles.</p></li>
<li><span class="n">2</span><h3>We get to know you</h3><p>A consultant talks to you about your skills, goals and where you'd like to work.</p></li>
<li><span class="n">3</span><h3>Interviews</h3><p>We prepare you for interviews and give honest feedback.</p></li>
<li><span class="n">4</span><h3>Offer and visa</h3><p>We help with the offer and, for Australian roles, any visa you need.</p></li>
<li><span class="n">5</span><h3>Moving and starting</h3><p>Practical tips for relocating and settling into your new job.</p></li>
<li><span class="n">6</span><h3>Ongoing support</h3><p>We keep in touch after you start, and help with later visa steps.</p></li></ol>''', soft=True)

jobs = hero("Search jobs", "Current roles in Australia, Europe and around the world. Use the filters to narrow your search.", "assets/img/path-jobseekers.jpg", [("Candidates", "candidates.html"), ("Search jobs", "")], CAN_SUB, "jobs.html") + band(f'''<div id="demoNote"></div>
<form class="jsearch" id="jobFilters" role="search">
<input name="q" placeholder="Job title, skill or keyword" aria-label="Keyword">
<select name="division" aria-label="Industry"><option value="">All industries</option>{DIV_OPTS}</select>
<select name="country" aria-label="Country"><option value="">All countries</option><option>Australia</option><option>Germany</option><option>Ireland</option><option>Netherlands</option><option>United Kingdom</option><option>Other</option></select>
<select name="type" aria-label="Employment type"><option value="">Any type</option><option>Full time</option><option>Part time</option><option>Contract</option><option>Casual</option></select>
<label class="vs"><input type="checkbox" name="visa" value="1"> Visa sponsorship</label>
</form>
<div class="jcount"><span id="jobCount" aria-live="polite">Loading jobs…</span><a href="job-alerts.html" style="color:var(--cobalt);font-weight:600">Get alerts for new jobs →</a></div>
<div class="jlist" id="jobList"></div>''')

job = '''<header class="phero band">
  <img class="phero-bg" src="assets/img/path-jobseekers.jpg" alt="">
  <div class="wrap">
    <p class="crumb"><a href="index.html">Home</a> / <a href="candidates.html">Candidates</a> / <a href="jobs.html">Search jobs</a> / <span id="jobCrumb">Job</span></p>
    <h1 id="jobTitle">Loading…</h1>
    <p class="lead" id="jobLead"></p>
  </div>
</header>''' + band(f'''<div id="demoNote"></div><div class="jobd"><div><div class="prose" id="jobBody"></div></div>
<aside class="sticky" style="display:grid;gap:18px"><div class="facts" id="jobFacts"></div>
<div class="formcard" id="apply"><h2>Apply for this job</h2><p>Attach your resume and we'll be in touch if your experience matches.</p>
<form class="form" data-table="applications" style="grid-template-columns:minmax(0,1fr)">
<input type="hidden" name="job_id"><input type="hidden" name="job_title"><input type="hidden" name="division">
{CONTACT_FIELDS}<label>Where do you live now?<input name="location" required></label>
<label>Your work rights<select name="visa_status" required><option value="">Choose</option><option>Australian or NZ citizen</option><option>Australian permanent resident</option><option>Hold a visa with work rights</option><option>EU citizen or right to work in the EU</option><option>Would need visa sponsorship</option></select></label>
<label>Resume <small>PDF or Word, up to 5 MB</small><input name="resume" type="file" accept=".pdf,.doc,.docx" required></label>
<label>Message <small>optional</small><textarea name="message" style="min-height:90px"></textarea></label>{CONSENT}
<button class="btn pri" type="submit">Submit application</button>{status()}</form></div></aside></div>''')

resume = hero("Submit your resume", "Not seeing the right role? Send your resume and our consultants will match you to suitable jobs as they come in.", "assets/img/path-jobseekers.jpg", [("Candidates", "candidates.html"), ("Submit your resume", "")], CAN_SUB, "submit-resume.html") + band(f'''<div class="formwrap"><aside><h2>Why register with us?</h2>{ticks(["Hear about roles before they're advertised", "Specialist consultants in eleven industries", "Opportunities in Australia, Europe and worldwide", "Australian visa guidance from registered migration agents", "Free for candidates, always"])}
<p class="notice"><b>We never charge candidates</b> for a job offer. If anyone asks you to pay, please <a href="contact.html">contact us</a>.</p></aside>
<div class="formcard"><form class="form" data-table="applications">
{CONTACT_FIELDS}<label>Where do you live now?<input name="location" required></label>
<label>Industry<select name="division" required><option value="">Choose</option>{DIV_OPTS}<option value="other">Other</option></select></label>
<label>Job title you're looking for<input name="job_title" required placeholder="e.g. Registered nurse"></label>
<label>Preferred location<select name="preferred_location"><option>Anywhere in Australia</option><option>A specific Australian city or region</option><option>Europe</option><option>Australia or Europe</option></select></label>
<label>Your work rights<select name="visa_status" required><option value="">Choose</option><option>Australian or NZ citizen</option><option>Australian permanent resident</option><option>Hold a visa with work rights</option><option>EU citizen or right to work in the EU</option><option>Would need visa sponsorship</option></select></label>
<label class="full">Resume <small>PDF or Word, up to 5 MB</small><input name="resume" type="file" accept=".pdf,.doc,.docx" required></label>
<label class="full">Message <small>optional</small><textarea name="message"></textarea></label>{CONSENT}
<button class="btn pri" type="submit">Submit resume</button>{status()}</form></div></div>''')

alerts = hero("Job alerts", "Get an email when new jobs that match your industry and location are listed.", "assets/img/path-jobseekers.jpg", [("Candidates", "candidates.html"), ("Job alerts", "")], CAN_SUB, "job-alerts.html") + band(f'''<div class="formwrap"><aside><h2>Never miss a role</h2><p>Choose the industries and places you're interested in. You can unsubscribe at any time by replying to any alert.</p></aside>
<div class="formcard"><form class="form" data-table="subscribers">
<label>Name<input name="name" autocomplete="name"></label><label>Email<input name="email" type="email" autocomplete="email" required></label>
<fieldset class="full"><legend>Industries</legend><div class="checks">{"".join(f'<label><input type="checkbox" name="divisions" value="{d["key"]}"> {d["name"]}</label>' for d in DIVS)}</div></fieldset>
<fieldset class="full"><legend>Locations</legend><div class="checks">{"".join(f'<label><input type="checkbox" name="locations" value="{l}"> {l}</label>' for l in ["NSW", "VIC", "QLD", "WA", "SA", "TAS", "ACT", "NT", "Europe"])}</div></fieldset>
<label class="consent full"><input type="checkbox" name="_consent" required> <span>I agree to receive job alert emails and to the <a href="privacy.html" target="_blank">privacy policy</a>.</span></label>
<button class="btn pri" type="submit">Create alert</button>{status()}</form></div></div>''')

canfaq = hero("Jobseeker FAQs", "Answers to common questions from candidates.", "assets/img/step-3.jpg", [("Candidates", "candidates.html"), ("Jobseeker FAQs", "")], CAN_SUB, "jobseeker-faqs.html") + band(faq([
  ("Do I have to pay to use your service?", "No. Our recruitment service is free for candidates. We never ask candidates to pay for a job offer. If you use our migration services, any professional fees are agreed in a written contract before work begins."),
  ("Can you sponsor me for a visa?", "We don't sponsor workers ourselves. The employer is the sponsor. Many of our clients are open to sponsoring the right person, and our registered migration agents prepare the visa application. Look for jobs marked 'Visa sponsorship'."),
  ("I applied for a job. What happens now?", "A consultant reviews every application. If your experience matches, we'll contact you to talk about the role. Because we receive many applications, we can't always reply to everyone."),
  ("Do you help with jobs in Europe?", "Yes, we recruit for employers in several European countries. For those roles, the employer and our recruiters help with the right-to-work steps in that country. Our visa services cover Australia only."),
  ("Will my qualifications be recognised in Australia?", "Many occupations need a skills assessment or registration, for example with AHPRA for nurses or a trade assessment for tradespeople. We can explain the steps for your occupation."),
  ("How do I know a job offer is genuine?", "Genuine offers follow an interview process and never require you to pay. If you're unsure about a message that claims to be from us, contact us using the details on this website. Read our <a href='post.html?slug=spot-a-fake-job-offer'>scam guide</a>."),
  ("Can I update my resume?", "Yes. Simply submit your resume again using the same email address and we'll update your details."),
]))

# ======================= RESOURCES =======================
RES_SUB = [("news.html", "News and guides"), ("post.html?slug=spot-a-fake-job-offer", "Scam alert"), ("employer-faqs.html", "Employer FAQs"), ("jobseeker-faqs.html", "Jobseeker FAQs")]
news = hero("News and guides", "Migration updates, hiring advice and practical guides for employers and candidates.", "assets/img/news-2.jpg", [("Resources", "")], RES_SUB, "news.html") + band('''<div class="filters" id="postFilters" style="margin-bottom:24px"><button class="on" data-c="">All</button><button data-c="Employers">Employers</button><button data-c="Candidates">Candidates</button><button data-c="Migration">Migration</button><button data-c="News">News</button></div>
<div class="posts" id="postList"></div>''')
post = '''<header class="phero band"><img class="phero-bg" src="assets/img/news-2.jpg" alt=""><div class="wrap">
<p class="crumb"><a href="index.html">Home</a> / <a href="news.html">News and guides</a> / <span id="postCrumb">Article</span></p>
<h1 id="postTitle">Loading…</h1><p class="lead" id="postLead"></p></div></header>''' + band('<article class="ahero" id="postBody"></article>')

# ======================= CONTACT =======================
OFFICES = [("Sydney", "Head office", "Address to be confirmed", "New South Wales, Australia"), ("Adelaide", "Regional office", "Address to be confirmed", "South Australia"), ("Perth", "Regional office", "Address to be confirmed", "Western Australia")]
contact = hero("Contact us", "Talk to our recruitment and migration team. We're based in Australia and recruit for employers across Australia, Europe and around the world.", "assets/img/gal-2.jpg", [("Contact", "")]) + band('''<div class="cards3">
<article class="card">''' + pi("phone") + '''<h3>Call us</h3><p>Inside Australia <a href="tel:1300555555" style="color:var(--cobalt);font-weight:600">1300 555 555</a><br>Outside Australia <a href="tel:+61255501234" style="color:var(--cobalt);font-weight:600">+61 2 5550 1234</a></p><p>Free employer hotline, Monday to Friday, 9am to 5pm (Sydney time).</p></article>
<article class="card">''' + pi("chat") + '''<h3>Email us</h3><p><a href="mailto:hello@aussieworldwiderecruitment.com" style="color:var(--cobalt);font-weight:600">hello@aussieworldwiderecruitment.com</a></p><p>Or use the chat button at the bottom of any page.</p></article>
<article class="card">''' + pi("brief") + '''<h3>Hiring?</h3><p>The quickest way to start is to send us the role details.</p><a class="go" href="submit-vacancy.html">Submit a vacancy →</a></article></div>''') + band(f'''<div class="formwrap"><aside><h2>Send us a message</h2><p>We reply to most enquiries within one business day.</p>
<p class="notice">Office addresses and phone numbers shown here are placeholders until the client confirms them.</p></aside>
<div class="formcard"><form class="form" data-table="enquiries" data-kind="contact">
{CONTACT_FIELDS}<label>I am<select name="who"><option>An employer</option><option>A jobseeker</option><option>A visa applicant</option><option>Other</option></select></label>
<label class="full">Subject<input name="subject" required></label>
<label class="full">Message<textarea name="message" required></textarea></label>{CONSENT}
<button class="btn pri" type="submit">Send message</button>{status()}</form></div></div>''', soft=True) + band(head("Our offices") + '<div class="cards3">' + "".join(f'<article class="office"><h3>{c}<span class="tag">{t}</span></h3><p>{a}<br>{s}</p></article>' for c, t, a, s in OFFICES) + '</div>')

# ======================= LEGAL =======================
def legal(title, body):
    return hero(title, "Aussie Worldwide Recruitment", "assets/img/step-3.jpg", [(title, "")]) + band(f'<div class="prose"><p class="draft"><b>Draft template.</b> This page is a starting point written for the website build. It must be reviewed and approved by the business and a qualified lawyer before the site goes live.</p>{body}</div>')
privacy = legal("Privacy policy", '''<p>Last updated: December 2026</p>
<h2>About this policy</h2><p>Aussie Worldwide Recruitment ("we", "us") is committed to protecting your personal information in line with the Privacy Act 1988 (Cth) and the Australian Privacy Principles. Where we handle personal information of people in the European Union or United Kingdom, we also aim to meet the requirements of the GDPR and UK GDPR.</p>
<h2>What we collect</h2><ul><li>Contact details such as your name, email address, phone number and location.</li><li>Career information such as your resume, work history, qualifications, licences and work rights.</li><li>Visa-related information you choose to give us, such as citizenship, age, English level and family details.</li><li>Employer information such as company details and vacancy requirements.</li><li>Technical information such as the pages you visit, collected through standard website logs.</li></ul>
<h2>How we use it</h2><ul><li>To match candidates with jobs and to recruit for our clients.</li><li>To provide migration advice and prepare visa applications, if you engage us.</li><li>To respond to enquiries and send job alerts you have asked for.</li><li>To meet our legal and professional obligations.</li></ul>
<h2>Who we share it with</h2><p>With your permission we share your details with prospective employers. We may also share information with referees, skills assessing authorities, the Department of Home Affairs, and service providers who help us run our business, such as our secure database and email providers. Some of these providers may store data outside Australia.</p>
<h2>Keeping it safe</h2><p>We store information securely and limit access to staff who need it. Resumes are kept in private storage that only authorised staff can open.</p>
<h2>Your choices</h2><p>You can ask to see or correct the personal information we hold about you, or ask us to delete it, by contacting us. You can unsubscribe from job alerts at any time.</p>
<h2>Contact and complaints</h2><p>Contact our privacy officer at hello@aussieworldwiderecruitment.com. If you're not satisfied with our response, you can contact the Office of the Australian Information Commissioner (oaic.gov.au).</p>''')
terms = legal("Terms and conditions", '''<p>Last updated: December 2026</p>
<h2>Using this website</h2><p>By using this website you agree to these terms. The content is general information only and is not legal or migration advice for your circumstances.</p>
<h2>Job listings</h2><p>We take care to make sure job listings are accurate, but details are provided by employers and can change. A listing is not an offer of employment.</p>
<h2>Your submissions</h2><p>When you submit a resume, vacancy or enquiry, you confirm that the information is accurate and that you have the right to share it. We handle it according to our privacy policy.</p>
<h2>Recruitment and migration services</h2><p>Our recruitment services for employers, and any migration services, are provided under separate written agreements that set out fees and responsibilities.</p>
<h2>Intellectual property</h2><p>The content and branding on this website belong to Aussie Worldwide Recruitment or its licensors and may not be copied without permission.</p>
<h2>Liability</h2><p>To the extent allowed by law, we are not liable for any loss arising from reliance on general information on this website.</p>
<h2>Governing law</h2><p>These terms are governed by the laws of New South Wales, Australia.</p>''')
disclaimer = legal("Disclaimer", '''<p>The information on this website is general in nature and does not take into account your personal circumstances. It is not migration, legal or financial advice.</p>
<p>Australian migration law and policy change frequently. Before acting on any information, speak with a registered migration agent or lawyer about your situation.</p>
<p>Testimonials, team profiles and job listings marked as samples are illustrations used while the website is being built, and do not describe real people or real vacancies.</p>
<p>Links to other websites are provided for convenience. We are not responsible for their content.</p>''')
conduct = legal("Code of conduct and consumer guide", '''<p>Our registered migration agents are bound by the Code of Conduct for registered migration agents, which sets the standards of professional behaviour expected of them.</p>
<h2>What the Code requires</h2><ul><li>Acting lawfully, honestly and in the best interests of clients.</li><li>Being competent and keeping knowledge of migration law up to date.</li><li>Giving clients a written agreement covering services and fees before starting work.</li><li>Keeping client information confidential.</li><li>Having a complaints process.</li></ul>
<h2>Consumer guide</h2><p>The Office of the Migration Agents Registration Authority (OMARA) publishes a Consumer Guide that explains what you can expect from a registered migration agent. You can read it, and check an agent's registration, at mara.gov.au.</p>
<h2>Our registration</h2><p>Registered migration agent numbers (MARN) for our agents will be listed here.</p>
<h2>Complaints</h2><p>If you have a concern about our service, please contact us first so we can try to resolve it. You can also make a complaint to OMARA.</p>''')

SECTIONS = {
 "Migration": MIG_SUB,
 "Employers": EMP_SUB[:3] + [EMP_SUB[4]],
 "Candidates": CAN_SUB,
 "Resources": [("news.html", "News and guides"), ("post.html?slug=spot-a-fake-job-offer", "Scam alert"), ("contact.html", "Contact us")],
}

PAGES2 = [
 ("migration.html", "Australian migration services", "Registered migration agents helping employers sponsor skilled staff, and skilled people and families move to Australia.", "Migration", migration),
 ("migration-employer-sponsored.html", "Employer sponsored visas (482, 186, 494)", "Skills in Demand 482, Employer Nomination Scheme 186, regional 494 and short-term work visas.", "Migration", employer_sponsored),
 ("migration-skilled.html", "Skilled visas (189, 190, 491, 485)", "Points-tested skilled visas for professionals, and the Temporary Graduate visa.", "Migration", skilled),
 ("migration-regional.html", "Regional visas (494, 491, 191)", "Regional visas and Designated Area Migration Agreements.", "Migration", regional),
 ("migration-labour-agreements.html", "Labour agreements", "Company-specific, industry and Designated Area Migration Agreements.", "Migration", labour),
 ("migration-other-visas.html", "Other visas", "Partner and family, student, visitor, working holiday, business and resident return visas.", "Migration", other),
 ("migration-consulting.html", "Immigration consulting", "Sponsor compliance, refusals and reviews, and migration strategy.", "Migration", consulting),
 ("visa-assessment.html", "Free visa assessment", "Find out which Australian visas might suit you.", "Migration", assessment),
 ("employers.html", "Recruitment for employers", "Skilled local and international staff for businesses in Australia, Europe and around the world.", "Employers", employers),
 ("submit-vacancy.html", "Submit a vacancy", "Tell us about your vacancy and a consultant will contact you.", "Employers", vacancy),
 ("executive-search.html", "Executive search", "Confidential searches for senior leaders and specialists.", "Employers", execsearch),
 ("employer-faqs.html", "Employer FAQs", "Answers to common questions from employers.", "Employers", empfaq),
 ("candidates.html", "Jobs for skilled people", "Jobs in Australia, Europe and around the world across eleven industries.", "Candidates", candidates),
 ("jobs.html", "Search jobs", "Search current jobs in Australia, Europe and around the world.", "Candidates", jobs),
 ("job.html", "Job details", "Job details and application.", "Candidates", job),
 ("submit-resume.html", "Submit your resume", "Register your resume with our recruitment team.", "Candidates", resume),
 ("job-alerts.html", "Job alerts", "Get emails about new jobs.", "Candidates", alerts),
 ("jobseeker-faqs.html", "Jobseeker FAQs", "Answers to common questions from candidates.", "Candidates", canfaq),
 ("news.html", "News and guides", "Migration updates, hiring advice and guides.", "Resources", news),
 ("post.html", "Article", "News and guides.", "Resources", post),
 ("contact.html", "Contact us", "Contact our recruitment and migration team.", "Contact", contact),
 ("privacy.html", "Privacy policy", "How we handle personal information.", "", privacy),
 ("terms.html", "Terms and conditions", "Terms of use for this website.", "", terms),
 ("disclaimer.html", "Disclaimer", "Website disclaimer.", "", disclaimer),
 ("code-of-conduct.html", "Code of conduct and consumer guide", "Code of conduct for registered migration agents.", "", conduct),
]
