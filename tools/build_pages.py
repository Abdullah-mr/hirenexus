"""Builds the shared nav/footer into every page and writes the About pages.
Run from the repo root:  python3 tools/build_pages.py
Edit NAV, FOOTER or the page content below, then re-run."""
import re, pathlib
from divisions import DIVS, menu_item, page as div_page
from site_pages import PAGES2
from more_pages import PAGES3, NAV as SECTIONS
PAGES2 = PAGES2 + PAGES3
ROOT = pathlib.Path(__file__).resolve().parent.parent

HEAD = '''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="icon" href="assets/brand/logo-mark.svg" type="image/svg+xml">
<link rel="icon" href="assets/brand/icon-32.png" sizes="32x32">
<link rel="apple-touch-icon" href="assets/brand/icon-180.png">
<meta name="theme-color" content="#152956">
<link rel="stylesheet" href="assets/site.css">
</head>
<body>
'''

MARK = '<svg viewBox="0 0 64 64" aria-hidden="true" width="42" height="42"><circle cx="32" cy="32" r="30" fill="{bg}"/><g fill="none" stroke="#fff" stroke-width="2.6" stroke-linecap="round"><circle cx="30" cy="33" r="17"/><ellipse cx="30" cy="33" rx="7.5" ry="17"/><path d="M13.5 28h33M13.5 38h33"/></g><path d="M11.5 45c9 10 28 10 37.5-3 4-5 6-11 6-17" fill="none" stroke="{bg}" stroke-width="9" stroke-linecap="round"/><path d="M11.5 45c9 10 28 10 37.5-3 4-5 6-11 6-17" fill="none" stroke="#006fff" stroke-width="4.5" stroke-linecap="round"/><path d="M55 9.5l2.2 4.6 5 .7-3.6 3.5.9 5-4.5-2.4-4.5 2.4.9-5-3.6-3.5 5-.7z" fill="#facc15"/></svg>'
def LOGO_HTML(bg):
    return MARK.format(bg=bg) + '<span class="wm"><b>Aussie Worldwide</b><small>Recruitment</small></span>'

ABOUT = [("about-us.html", "About us"), ("about-capabilities.html", "Our capabilities"), ("about-team.html", "Our team"),
         ("about-mission.html", "Our mission and values"), ("about-testimonials.html", "Client testimonials")]

CARET = '<svg viewBox="0 0 12 12" width="12" height="12" aria-hidden="true"><path d="M2 4l4 4 4-4" fill="none" stroke="currentColor" stroke-width="2"/></svg>'
SECTION_OF = {fn: sec for fn, _, _, sec, _ in PAGES2}

def dd(label, items, current, on, wide=False):
    sub = "".join(f'<a href="{u}"{" aria-current=\"page\"" if u == current else ""}>{t}</a>' for u, t in items)
    return f'<div class="dd"><button type="button"{' class="on"' if on else ''} aria-expanded="false">{label} {CARET}</button><div class="dd-menu{" wide" if wide else ""}">{sub}</div></div>'

def nav(h, current=""):
    sec = SECTION_OF.get(current, "")
    rsub = "".join(menu_item(d, current) for d in DIVS)
    rdd = f'<div class="dd"><button type="button"{' class="on"' if current.startswith("recruitment") else ''} aria-expanded="false">Recruitment {CARET}</button><div class="dd-menu wide">{rsub}</div></div>'
    return f'''<nav id="nav">
  <div class="nav">
    <a class="logo" href="index.html#top" aria-label="Aussie Worldwide Recruitment home">{LOGO_HTML("#152956")}</a>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="navLinks" aria-label="Menu"><span></span><span></span><span></span></button>
    <div class="links" id="navLinks">
      {dd("About us", ABOUT, current, current.startswith("about"))}{rdd}{dd("Migration", SECTIONS["Migration"], current, sec == "Migration")}{dd("Employers", SECTIONS["Employers"], current, sec == "Employers")}{dd("Candidates", SECTIONS["Candidates"], current, sec == "Candidates")}{dd("Resources", SECTIONS["Resources"], current, sec == "Resources")}<a href="contact.html"{' class="on" aria-current="page"' if current == "contact.html" else ''}>Contact</a>
      <a class="btn pri m-only" href="submit-vacancy.html">Submit a vacancy</a>
    </div>
    <a class="btn pri d-only" href="submit-vacancy.html">Submit a vacancy</a>
  </div>
</nav>'''

def footer(h):
    return f'''<footer class="band">
  <div class="wrap">
    <div class="fgrid">
      <div><a class="logo" href="{h or 'index.html'}#top">{LOGO_HTML("#1a408e")}</a>
        <p style="font-size:15px">Australian-based recruitment and skilled migration, placing skilled people with employers across Australia, Europe and around the world.</p>
        <p style="font-size:15px;margin-top:12px">Inside Australia 1300 555 555<br>Outside Australia +61 2 5550 1234<br>hello@aussieworldwiderecruitment.com</p></div>
      <div><h4>About us</h4><ul>{"".join(f'<li><a href="{u}">{t}</a></li>' for u, t in ABOUT)}</ul></div>
      <div><h4>Employers</h4><ul><li><a href="submit-vacancy.html">Submit a vacancy</a></li><li><a href="employers.html">Recruitment services</a></li><li><a href="visa-employer-sponsorship.html">Sponsor a worker</a></li><li><a href="hire.html">Hire by job type</a></li><li><a href="employer-hotline.html">Free employer hotline</a></li><li><a href="global.html">Global recruitment</a></li><li><a href="employer-faqs.html">Employer FAQs</a></li></ul></div>
      <div><h4>Candidates</h4><ul><li><a href="jobs.html">Search jobs</a></li><li><a href="submit-resume.html">Submit resume</a></li><li><a href="job-alerts.html">Job alerts</a></li><li><a href="jobs-by-city.html">Jobs by city</a></li><li><a href="jobseeker-faqs.html">Jobseeker FAQs</a></li><li><a href="careers.html">Careers at AWR</a></li></ul></div>
      <div><h4>Migration</h4><ul><li><a href="visas.html">Visa library</a></li><li><a href="visa-assessment.html">Free visa assessment</a></li><li><a href="points-calculator.html">Points calculator</a></li><li><a href="eligibility-checker.html">Eligibility checker</a></li><li><a href="resources.html">Guides</a></li><li><a href="scam-alert.html">Scam alert</a></li></ul></div>
    </div>
    <p class="offices"><a href="contact.html">Offices in Sydney (head office), Adelaide and Perth</a> · <a href="migration.html">Migration services</a> · <a href="news.html">News</a> · Facebook · LinkedIn · Instagram · YouTube · TikTok</p>
    <div class="scam"><b style="color:#fff">Scam alert.</b> We never ask candidates to pay for a job offer. If someone contacts you claiming to be from <span data-brand>Aussie Worldwide Recruitment</span> and asks for money, call us before you reply.</div>
    <div class="legal"><span>© 2026 <span data-brand>Aussie Worldwide Recruitment</span>. Registered migration agent number (MARN) to be added.</span><span><a href="terms.html">Terms</a> · <a href="privacy.html">Privacy</a> · <a href="disclaimer.html">Disclaimer</a> · <a href="code-of-conduct.html">Code of conduct</a> · <a href="sitemap.html">Sitemap</a> · <a href="admin.html">Staff login</a></span></div>
  </div>
</footer>'''

COMMON_JS = '''<script src="assets/config.js"></script>
<script src="assets/seed.js"></script>
<script src="assets/data.js"></script>
<script src="assets/pages.js"></script>
<script src="assets/site.js"></script>
<script src="assets/forms.js" defer></script>
<script src="assets/chat.js" defer></script>'''

def page_hero(title, lead, img, crumb):
    return f'''<header class="phero band">
  <img class="phero-bg" src="{img}" alt="">
  <div class="wrap">
    <p class="crumb"><a href="index.html">Home</a> / <span>About us</span> / <span>{crumb}</span></p>
    <h1>{title}</h1>
    <p class="lead">{lead}</p>
  </div>
</header>'''

def cta():
    return '''<section class="band cta">
  <div class="wrap">
    <div><h2>Talk to our team</h2><p style="margin-top:14px;font-size:18px">Tell us about the role you need to fill or the visa you're considering, and the right specialist will be in touch.</p></div>
    <div class="ctas"><a class="btn pri" href="submit-vacancy.html">Submit a vacancy</a><a class="btn ghost" href="visa-assessment.html">Free visa assessment</a></div>
  </div>
</section>'''

def ico(d):
    return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{d}</svg>'
CHECK = ico('<path d="M5 12l5 5 9-10"/>')

# ---------- Our capabilities ----------
steps = [
  ("Employer consultation", "We start by understanding the role, the skills it needs, your timing and how you prefer to recruit."),
  ("Sourcing and screening", "Our recruiters search local and international talent, then interview and shortlist people who genuinely fit."),
  ("Interviews and selection", "We organise interviews, check references and help you put together the job offer."),
  ("Visa and relocation", "For Australian roles, our registered migration agents prepare the sponsorship, nomination and visa application. For roles elsewhere, we help the employer and candidate plan the relocation."),
  ("Starting work", "We keep employer and candidate in step so the new starter arrives prepared and settles in quickly."),
  ("Ongoing support", "After placement we stay in touch, and give migration guidance as visas progress or renew."),
]
why = ["Recruiters who specialise in key industries", "Based in Australia, recruiting for Australia, Europe and the world", "Access to talent networks around the world",
       "Registered migration agents on our own team", "Recruitment, sponsorship and visas handled together",
       "Clear processes and an agreed replacement guarantee"]
cap = f'''{page_hero("How we work and what we guarantee", "Recruitment and migration specialists working as one team, so employers in Australia, Europe and around the world can hire skilled people from anywhere with a single point of contact.", "assets/img/step-1.jpg", "Our capabilities")}
<section class="band">
  <div class="wrap split">
    <div><h2>Recruitment and migration, under one roof</h2>
      <p class="big">Based in Australia, we help employers across Australia, Europe and around the world find skilled professionals locally and internationally. Australia is our home market: there, our specialist recruiters and in-house registered migration agents work side by side, so hiring, employer sponsorship and visa processing feel like one simple process. For European employers, the same recruiters source, screen and shortlist talent from our global network.</p></div>
    <div class="pic"><img src="assets/img/path-employers.jpg" alt="Employer and candidate shaking hands" loading="lazy"></div>
  </div>
</section>
<section class="band soft">
  <div class="wrap">
    <div class="head"><h2>How we work</h2><p>Six stages take you from first conversation to a settled new team member.</p></div>
    <ol class="flow">{"".join(f'<li><span class="n">{i+1}</span><h3>{t}</h3><p>{d}</p></li>' for i, (t, d) in enumerate(steps))}</ol>
  </div>
</section>
<section class="band">
  <div class="wrap two">
    <article class="panel"><i class="pi">{ico('<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>')}</i><h2>Recruitment and visa timelines</h2>
      <p>How long recruitment takes depends on the occupation, how many candidates are available and where the role is based. Hiring from overseas can add steps such as skills assessments, professional registration, work permits and visa processing, which vary by country.</p>
      <p>At your first consultation we give you an estimated timeline, and we keep you updated at every stage.</p></article>
    <article class="panel navy"><i class="pi">{ico('<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M9 12l2 2 4-4"/>')}</i><h2>Our replacement guarantee</h2>
      <p>We stand behind every placement. If an eligible placement doesn't work out within the agreed guarantee period, we will help you find a suitable replacement under the terms of your recruitment agreement.</p>
      <p>The guarantee period, eligibility and conditions are agreed before we start. Migration fees and government charges are not part of the replacement arrangement.</p></article>
  </div>
</section>
<section class="band soft">
  <div class="wrap split">
    <div class="pic"><img src="assets/img/gal-2.jpg" alt="Recruitment team in a planning session" loading="lazy"></div>
    <div><h2>Why employers choose us</h2><ul class="ticks">{"".join(f'<li>{CHECK}<span>{w}</span></li>' for w in why)}</ul></div>
  </div>
</section>
<section class="band">
  <div class="wrap two">
    <a class="act" href="submit-vacancy.html"><i class="pi">{ico('<circle cx="9" cy="8" r="3"/><path d="M3 20a6 6 0 0 1 12 0M16 11a3 3 0 1 0 0-6M21 20a6 6 0 0 0-4-5.6"/>')}</i><div><h3>Looking to hire?</h3><p>Tell us what roles you need filled.</p><b>Submit your vacancy →</b></div></a>
    <a class="act" href="contact.html"><i class="pi">{ico('<path d="M4 6h16v12H4z"/><path d="M4 7l8 6 8-6"/>')}</i><div><h3>Need migration advice?</h3><p>Talk to us about employer sponsorship and visa options.</p><b>Ask about sponsorship →</b></div></a>
  </div>
</section>'''

# ---------- Our team ----------
groups = [
 ("Leadership", "assets/img/gal-2.jpg", [
   ("Managing Director", "Registered migration agent", "Founded the business and leads both the migration practice and company strategy, drawing on many years of experience advising employers on skilled visas."),
   ("Principal", "Operations, marketing and finance", "Runs the day-to-day business, sets its direction and builds the teams behind every placement."),
   ("Recruitment Manager", "Engineering and technical", "Leads our recruiters, with long experience placing engineers across mining, construction, manufacturing, infrastructure and energy."),
 ]),
 ("Registered migration agents", "assets/img/step-3.jpg", [
   ("Registered Migration Agent", "Employer-sponsored and skilled visas", "Advises employers and applicants on sponsorship, nominations and independent skilled visas, including complex cases."),
   ("Registered Migration Agent", "Permanent residence pathways", "Guides clients from temporary visas through to permanent residence, step by step."),
   ("Registered Migration Agent", "Regional and state nominated visas", "Helps applicants understand regional pathways and state nomination requirements."),
   ("Registered Migration Agent", "Family and visitor visas", "Supports families joining loved ones and visitors coming to Australia."),
 ]),
 ("Recruitment consultants", "assets/img/path-jobseekers.jpg", [
   ("Recruitment Consultant", "Healthcare", "Places nurses, allied health professionals and medical staff with hospitals and care providers."),
   ("Recruitment Consultant", "Trades and construction", "Sources qualified tradespeople and site crews for builders and manufacturers."),
   ("Recruitment Consultant", "International recruitment", "Finds and screens skilled candidates worldwide for employers in Australia, Europe and beyond."),
   ("Recruitment Consultant", "Executive search", "Handles senior and specialist appointments with discretion."),
 ]),
]
def card(r, s, b):
    ini = "".join(w[0] for w in r.split()[:2]).upper()
    return f'<article class="person"><div class="av" aria-hidden="true">{ini}</div><div><h3>{r}</h3><p class="role">{s}</p><p>{b}</p></div></article>'
team = f'''{page_hero("Meet the people behind every placement", "Recruiters and registered migration agents who work together on every role, from the first brief to the visa grant.", "assets/img/gal-2.jpg", "Our team")}
<section class="band">
  <div class="wrap">
    <p class="sample">Sample profiles. Names, photos and migration agent registration numbers (MARN) will be added once the client supplies them.</p>
    {"".join(f'<div class="tgroup"><div class="tg-head"><img src="{img}" alt="" loading="lazy"><h2>{g}</h2></div><div class="people">{"".join(card(*m) for m in ms)}</div></div>' for g, img, ms in groups)}
  </div>
</section>'''

# ---------- Mission & values ----------
values = [
  ("Commitment", "We give dependable, personal support through every stage of a recruitment or migration process that can often feel complicated.", '<path d="M12 21s-7-4.5-9-9a5 5 0 0 1 9-3 5 5 0 0 1 9 3c-2 4.5-9 9-9 9z"/>'),
  ("Integrity", "We are open and honest in everything we do, and we build lasting relationships of trust with clients and candidates alike.", '<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/>'),
  ("Professionalism", "We hold our migration advice and recruitment work to the highest standard, and keep up to date with every change to Australian visa rules.", '<circle cx="12" cy="8" r="5"/><path d="M8.5 12.5L7 21l5-3 5 3-1.5-8.5"/>'),
]
mission = f'''{page_hero("Our mission and values", "What we're here to do, and the principles behind how we do it.", "assets/img/banner-migrate.jpg", "Our mission and values")}
<section class="band">
  <div class="wrap split">
    <div><p class="kick">Our mission</p><h2>Connecting skilled people with the employers who need them</h2>
      <p class="big">As skilled migration and recruitment specialists, we offer one joined-up service covering immigration, recruitment and help settling in. Our mission is to bring talented people from around the world together with employers facing serious skills shortages, first and foremost in Australia and increasingly across Europe, and to set both up for long-term success.</p></div>
    <div class="pic"><img src="assets/img/path-visa.jpg" alt="Traveller arriving at an airport" loading="lazy"></div>
  </div>
</section>
<section class="band soft">
  <div class="wrap">
    <div class="head"><h2>Our core values</h2><p>Three principles guide every decision we make.</p></div>
    <div class="vals">{"".join(f'<article><i class="pi">{ico(d)}</i><h3>{t}</h3><p>{x}</p></article>' for t, x, d in values)}</div>
  </div>
</section>
<section class="band vision">
  <div class="wrap">
    <p class="kick">Our vision</p>
    <h2>To be known as one of Australia's leading migration and international recruitment agencies, and a trusted global recruitment partner, built on strong ethics, close client relationships and a commitment to helping talent thrive wherever their skills are needed.</h2>
  </div>
</section>'''

# ---------- Client testimonials ----------
reviews = [
  ("visa", "482 visa client", "My agent explained every step of the 482 process clearly and answered every question quickly. What I expected to be stressful turned out to be straightforward."),
  ("visa", "Permanent residence client", "Organised, responsive and genuinely caring. My application was handled carefully from start to grant, and the support continued afterwards."),
  ("candidate", "Healthcare professional, Queensland", "The team found me a sponsored role and guided me through the move. Their support made relocating to Australia much easier than I imagined."),
  ("employer", "Engineering employer, NSW", "One team handled the shortlist, interviews and the worker's sponsorship. It saved us a lot of time and kept everything on track."),
  ("visa", "Family visa client", "Patient, professional and always available. They made sure our documents were right the first time, which gave us real peace of mind."),
  ("candidate", "Automotive tradesperson", "They matched our skills to the right employer and worked through tight visa deadlines with us. We can't thank them enough."),
  ("employer", "Manufacturing employer, Germany", "We needed qualified machinists quickly. The team found experienced candidates and kept us informed at every step."),
  ("employer", "Regional agriculture business", "We had struggled to fill seasonal roles for years. The team found reliable workers and handled all the visa paperwork."),
  ("visa", "Skilled independent visa client", "Clear advice on which visa suited me and honest expectations about timing. I'd recommend them to anyone."),
]
labels = {"visa": "Visa clients", "candidate": "Candidates", "employer": "Employers"}
stars = '<span class="stars" aria-label="5 out of 5">★★★★★</span>'
tst = f'''{page_hero("What our clients say", "Employers, candidates and visa applicants share their experience of working with our recruiters and migration agents.", "assets/img/path-employers.jpg", "Client testimonials")}
<section class="band">
  <div class="wrap">
    <p class="sample">Sample reviews showing the layout. They will be replaced with the client's real reviews, for example from Google.</p>
    <div class="filters" role="group" aria-label="Filter reviews"><button type="button" class="on" data-f="all">Show all</button>{"".join(f'<button type="button" data-f="{k}">{v}</button>' for k, v in labels.items())}</div>
    <div class="reviews">{"".join(f'<figure class="rv" data-t="{t}">{stars}<blockquote>{q}</blockquote><figcaption><span class="tag">{labels[t]}</span>{w}</figcaption></figure>' for t, w, q in reviews)}</div>
  </div>
</section>'''


# ---------- About us (overview) ----------
services = [
  ("Recruitment for employers", "We find qualified local and international candidates for employers across specialist industries, first in Australia and also across Europe.", "assets/img/path-employers.jpg", "recruitment-engineering.html", "See our divisions"),
  ("Employer migration services", "Our registered migration agents help Australian businesses with sponsorship, skilled visas, labour agreements and pathways to permanent residence.", "assets/img/banner-sponsor.jpg", "recruitment-migration.html", "Sponsor a worker"),
  ("Migration for individuals and families", "We help people and their families understand their Australian visa options and guide them through each step with registered migration advice.", "assets/img/path-visa.jpg", "visa-assessment.html", "Check my visa options"),
]
more = [("about-capabilities.html", "Our capabilities", "How we work, our timelines and our replacement guarantee.", "assets/img/step-1.jpg"),
        ("about-team.html", "Our team", "The recruiters and registered migration agents behind every placement.", "assets/img/gal-2.jpg"),
        ("about-mission.html", "Our mission and values", "What we're here to do and the principles that guide us.", "assets/img/banner-migrate.jpg"),
        ("about-testimonials.html", "Client testimonials", "What employers, candidates and visa clients say about us.", "assets/img/step-3.jpg")]
aboutus = f'''{page_hero("About <span data-brand>Aussie Worldwide Recruitment</span>", "An Australian-based recruitment and migration agency connecting employers in Australia, Europe and around the world with skilled people.", "assets/img/path-employers.jpg", "Overview")}
<section class="band">
  <div class="wrap split">
    <div><p class="kick">Who we are</p><h2>Recruitment and migration, from one trusted team</h2>
      <p class="big"><span data-brand>Aussie Worldwide Recruitment</span> is a recruitment and migration agency based in Australia. We help employers find skilled local and international talent, support businesses with employer-sponsored migration, and help individuals and families with Australian visas. Australia is our home market, and we also recruit for employers across Europe.</p>
      <div class="ctas" style="margin-top:24px"><a class="btn pri" href="submit-vacancy.html">Hire with us</a><a class="btn ghost" href="contact.html">Contact our team</a></div></div>
    <div class="pic"><img src="assets/img/news-1.jpg" alt="Our team presenting to clients" loading="lazy"></div>
  </div>
</section>
<section class="band soft">
  <div class="wrap">
    <div class="head"><h2>How we help</h2><p>Three services, delivered by recruiters and registered migration agents working side by side.</p></div>
    <div class="svc3">{"".join(f'<article class="svc"><img src="{i}" alt="" loading="lazy"><div><h3>{t}</h3><p>{d}</p><a class="go" href="{u}">{c} →</a></div></article>' for t, d, i, u, c in services)}</div>
  </div>
</section>
<section class="band">
  <div class="wrap">
    <div class="head"><h2>What sets us apart</h2><p>One service that brings recruitment, visas and settling in together.</p></div>
    <div class="trio">
      <article><h3>What we do</h3><p>We combine international recruitment, visa processing and help settling in into a single service, which saves our clients time, money and stress.</p></article>
      <article><h3>Who we are</h3><p>A team of recruiters and migration specialists with many years of experience helping employers and skilled people succeed.</p></article>
      <article><h3>How we work</h3><p>We work closely with every client to make recruitment and visa processing simple, for businesses that need skilled staff and for people who want to build a career in Australia or Europe.</p></article>
    </div>
  </div>
</section>
<section class="band soft">
  <div class="wrap">
    <div class="head"><h2>Learn more about us</h2></div>
    <div class="more4">{"".join(f'<a class="mcard" href="{u}"><img src="{i}" alt="" loading="lazy"><div><h3>{t}</h3><p>{d}</p></div></a>' for u, t, d, i in more)}</div>
  </div>
</section>'''

PAGES = [
  ("about-us.html", "About us | Aussie Worldwide Recruitment", "Aussie Worldwide Recruitment is an Australian-based recruitment and migration agency recruiting for employers in Australia, Europe and around the world.", aboutus),
  ("about-capabilities.html", "Our capabilities | Aussie Worldwide Recruitment", "How we recruit and support skilled workers for employers in Australia, Europe and around the world.", cap),
  ("about-team.html", "Our team | Aussie Worldwide Recruitment", "Meet our recruitment consultants and registered migration agents.", team),
  ("about-mission.html", "Our mission and values | Aussie Worldwide Recruitment", "Our mission, core values and vision.", mission),
  ("about-testimonials.html", "Client testimonials | Aussie Worldwide Recruitment", "What employers, candidates and visa clients say about working with us.", tst),
]

def main():
    idx = (ROOT / "index.html").read_text()
    css = ROOT / "assets" / "site.css"
    m = re.search(r"<style>\n(.*?)</style>\n", idx, re.S)
    if m:  # first run: move the homepage styles into the shared stylesheet
        css.write_text(m.group(1) + (ROOT / "tools" / "extra.css").read_text())
        idx = idx.replace(m.group(0), "")
        idx = re.sub(r'^<title>.*?</title>\n<meta name="claude:viewport-fit-sides" content="cover">\n<link rel="preconnect"[^\n]*\n<link href="https://fonts[^\n]*\n',
                     HEAD.format(title="Aussie Worldwide Recruitment | Recruitment and skilled migration", desc="Australian-based recruitment and skilled migration agency placing skilled professionals with employers across Australia, Europe and around the world."), idx, flags=re.S)
        idx = idx.replace("</script>\n", "</script>\n" + COMMON_JS + "\n</body>\n</html>\n", 1) if idx.rstrip().endswith("</script>") else idx
    idx = re.sub(r"<nav( id=\"nav\")?>.*?</nav>", lambda _: nav(""), idx, flags=re.S)
    idx = re.sub(r"<footer class=\"band\">.*?</footer>", lambda _: footer(""), idx, flags=re.S)
    (ROOT / "index.html").write_text(idx)
    for fn, title, desc, body in PAGES:
        html = HEAD.format(title=title, desc=desc) + nav("index.html", fn) + "\n<main>\n" + body + "\n" + cta() + "\n</main>\n" + footer("index.html") + "\n" + COMMON_JS + "\n</body>\n</html>\n"
        (ROOT / fn).write_text(html)
    for d in DIVS:
        fn = f"recruitment-{d['key']}.html"
        html = HEAD.format(title=f"AWR {d['name']} | {d['h1']}", desc=d["sub"]) + nav("index.html", fn) + "\n<main>\n" + div_page(d) + "\n" + cta() + "\n</main>\n" + footer("index.html") + "\n" + COMMON_JS + "\n</body>\n</html>\n"
        (ROOT / fn).write_text(html)
    for fn, title, desc, sec, body in PAGES2:
        tail = "" if fn in ("job.html", "post.html", "jobs.html", "news.html") else "\n" + cta()
        html = HEAD.format(title=f"{title} | Aussie Worldwide Recruitment", desc=desc) + nav("index.html", fn) + "\n<main>\n" + body + tail + "\n</main>\n" + footer("index.html") + "\n" + COMMON_JS + "\n</body>\n</html>\n"
        (ROOT / fn).write_text(html)
    groups = [("Home", [("index.html", "Home")]), ("About us", ABOUT), ("Recruitment", [(f"recruitment-{d['key']}.html", "AWR " + d["name"]) for d in DIVS])]
    def pick(pred): return [(f, t) for f, t, _, s2, _ in PAGES2 if pred(f, s2)]
    groups += [("Migration", pick(lambda f, s2: s2 == "Migration" and not f.startswith("visa-"))), ("Visa library", pick(lambda f, s2: f.startswith("visa-"))),
               ("Employers", pick(lambda f, s2: s2 == "Employers" and not f.startswith("hire-"))), ("Hire by job type", pick(lambda f, s2: f.startswith("hire-"))),
               ("Candidates", pick(lambda f, s2: s2 == "Candidates")), ("Resources and guides", pick(lambda f, s2: s2 == "Resources")),
               ("Contact and legal", pick(lambda f, s2: s2 in ("Contact", "")))]
    sm = '<header class="phero band"><div class="wrap"><p class="crumb"><a href="index.html">Home</a> / <span>Sitemap</span></p><h1>Sitemap</h1><p class="lead">Every page on this website.</p></div></header><section class="band"><div class="wrap sitemap">'
    sm += "".join(f'<section><h2>{g}</h2><ul>' + "".join(f'<li><a href="{u}">{t}</a></li>' for u, t in items) + '</ul></section>' for g, items in groups) + '</div></section>'
    (ROOT / "sitemap.html").write_text(HEAD.format(title="Sitemap | Aussie Worldwide Recruitment", desc="All pages on the Aussie Worldwide Recruitment website.") + nav("index.html", "sitemap.html") + "\n<main>\n" + sm + "\n</main>\n" + footer("index.html") + "\n" + COMMON_JS + "\n</body>\n</html>\n")
    print("built", len(PAGES) + len(DIVS) + len(PAGES2) + 1, "pages")

if __name__ == "__main__":
    main()
