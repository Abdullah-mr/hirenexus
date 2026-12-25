"""The eleven recruitment divisions: menu entries, icons and page content."""

# key, short name (shown after the brand), colour, icon path (24x24, white), page title, hero subtitle
HEX = '<svg class="hex" viewBox="0 0 28 28" aria-hidden="true"><path d="M14 1.5l11 6.25v12.5L14 26.5 3 20.25V7.75z" fill="{c}"/><g transform="translate(7 7) scale(.583)" fill="none" stroke="#fff" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round">{d}</g></svg>'

DIVS = [
 dict(key="migration", name="Migration", color="#006fff", icon='<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/>',
  h1="Skilled migration and employer-sponsored visas", sub="Migration advice for employers, skilled professionals, individuals and families, from registered migration agents who work alongside our recruiters.",
  img="div-migration", img2="rx-migration", cta="Book a migration consultation",
  roles=["Employer sponsorship (482, 186, 494)", "Labour agreements", "Skilled independent and state nominated visas", "Regional visas", "Graduate and student visas", "Partner and family visas", "Visa refusals and reviews", "Business nominations"],
  what="We combine recruitment with migration advice, so employers can fill a role and sponsor the right person through one team.",
  who="Registered migration agents and recruiters with many years of experience helping Australian employers and skilled people from around the world.",
  how="We assess eligibility first, explain your options and costs clearly, then prepare and lodge every application and keep you updated until a decision.",
  partner="Australia faces real skills shortages, and the migration rules that help fill them are complex. Our migration division helps employers sponsor the people they need, and guides skilled professionals and their families through each step of moving to Australia.",
  globe="Our registered migration agents advise on Australian visas only. For candidates heading to European roles, our recruiters help plan the move with the employer.",
  jobs=[("Community support worker", "Sydney, NSW", "$80k–$85k", 1), ("Vehicle spray painter", "Sydney, NSW", "$100k–$120k", 1), ("Psychologist, allied health", "Toowoomba, QLD", "$110k–$130k", 1)]),
 dict(key="engineering", name="Engineering", color="#e5484d", icon='<circle cx="12" cy="12" r="3"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3M4.9 4.9l2.1 2.1M17 17l2.1 2.1M4.9 19.1L7 17M17 7l2.1-2.1"/>',
  h1="Engineering talent for projects, operations and growth", sub="Qualified engineers and technical specialists for employers in Australia, and increasingly across Europe.",
  img="div-engineering", img2="rx-engineering", cta="Find engineering talent",
  roles=["Civil and structural engineers", "Mechanical engineers", "Electrical engineers", "Project and site engineers", "Mining and resources engineers", "Renewable energy engineers", "Drafters and designers", "Maintenance planners"],
  what="Specialist engineering and technical recruitment, with migration advice built in when the best candidate is overseas.",
  who="Recruiters who know engineering disciplines, registrations and project cycles, working side by side with registered migration agents.",
  how="We learn your project, technical requirements and team culture, then search, assess and shortlist engineers who can deliver.",
  partner="Infrastructure, renewable energy, resources and manufacturing projects all need more engineers than the local market can supply. We help employers reach qualified engineers in Australia and abroad, and help engineering professionals build rewarding careers in Australia, Europe and around the world.",
  globe="Alongside Australian projects, we recruit engineers for European employers in manufacturing, energy and infrastructure.",
  jobs=[("Electrical engineer, renewables", "Brisbane, QLD", "$120k–$140k", 1), ("Mechanical design engineer", "Adelaide, SA", "$105k–$125k", 0), ("Project engineer, infrastructure", "Munich, Germany", "€60k–€72k", 2)]),
 dict(key="automotive", name="Automotive", color="#f76b15", icon='<path d="M14.7 6.3a4 4 0 0 0-5.4 5.4L3 18l3 3 6.3-6.3a4 4 0 0 0 5.4-5.4l-2.5 2.5-2.5-.5-.5-2.5z"/>',
  h1="Automotive recruitment specialists", sub="Experienced technicians and trades for workshops, dealerships and collision repair businesses.",
  img="div-automotive", img2="rx-automotive", cta="Find automotive staff",
  roles=["Light vehicle technicians", "Heavy diesel mechanics", "Panel beaters", "Vehicle spray painters", "Auto electricians", "ADAS calibration technicians", "Automotive glaziers", "Estimators and service advisers"],
  what="Recruitment for the automotive and collision repair industry, including sponsored overseas tradespeople where local supply is short.",
  who="Recruiters who understand trade qualifications, licences and workshop pay rates, supported by in-house migration agents.",
  how="We confirm the trade skills and tickets you need, test and reference-check candidates, and present tradespeople ready to start.",
  partner="Qualified automotive tradespeople are in short supply across Australia. We help workshops, dealers and repairers find skilled technicians locally and overseas, and help tradespeople find secure, well-paid work.",
  globe="We also source experienced automotive technicians for workshops and manufacturers in Europe.",
  jobs=[("Heavy vehicle estimator", "Smithfield, NSW", "$95k–$110k", 0), ("Diagnostic light vehicle technician", "Sydney, NSW", "$95k–$100k", 1), ("Panel beater, PDR", "Sydney, NSW", "$100k–$120k", 1)]),
 dict(key="scientific", name="Science", color="#e2a400", icon='<path d="M9 3h6M10 3v6L4.5 19a1.5 1.5 0 0 0 1.3 2h12.4a1.5 1.5 0 0 0 1.3-2L14 9V3"/><path d="M7 15h10"/>',
  h1="Specialist scientific recruitment", sub="Qualified scientific, laboratory, quality and research professionals for science and technology employers.",
  img="div-scientific", img2="rx-scientific", cta="Find scientific talent",
  roles=["Laboratory technicians", "Chemists", "Microbiologists", "QA and QC specialists", "Research scientists", "Medical scientists", "Environmental scientists", "Food technologists"],
  what="Recruitment for science, biotechnology, pharmaceutical and laboratory employers, combined with migration support for overseas talent.",
  who="Recruiters who understand scientific qualifications and accreditation, working alongside registered migration agents.",
  how="We take time to understand your work and culture, then find, assess and retain scientists who fit for the long term.",
  partner="Scientific employers often can't find specialist staff locally. We help laboratories and research organisations reach qualified people worldwide, and help scientists move into roles that match their expertise.",
  globe="We also recruit laboratory and quality professionals for pharmaceutical and research employers in Europe.",
  jobs=[("Laboratory technician", "Adelaide, SA", "$70k–$82k", 0), ("QA specialist, pharmaceuticals", "Melbourne, VIC", "$90k–$105k", 1), ("Microbiologist", "Leiden, Netherlands", "€45k–€55k", 2)]),
 dict(key="agriculture", name="Agri", color="#2f9e44", icon='<path d="M5 21c0-9 6-15 15-16-1 9-7 15-15 16z"/><path d="M5 21l8-8"/>',
  h1="Skilled people for agriculture", sub="Experienced farm, livestock, machinery and agribusiness staff for farms and rural businesses.",
  img="div-agriculture", img2="rx-agriculture", cta="Find agricultural staff",
  roles=["Farm managers and hands", "Livestock workers", "Machinery operators", "Agricultural diesel mechanics", "Veterinarians", "Horticulture workers", "Irrigation technicians", "Agronomists"],
  what="Agricultural recruitment for farms and agribusinesses, including sponsored overseas workers for hard-to-fill rural roles.",
  who="Recruiters who know rural and regional work, backed by migration agents familiar with regional visa options.",
  how="We understand the work, the season and the location, then find people with the right skills who are happy to live and work regionally.",
  partner="Farms and rural businesses find it especially hard to attract skilled workers. We help them reach experienced people in Australia and overseas, and help farm professionals find roles that suit their skills.",
  globe="We can also source experienced farm and machinery workers for agricultural employers in Europe.",
  jobs=[("Agricultural diesel mechanic", "Regional NSW", "$80k–$95k", 1), ("Veterinarian, mixed practice", "Toowoomba, QLD", "$100k–$170k", 1), ("Farm machinery operator", "Griffith, NSW", "$65k–$75k", 1)]),
 dict(key="trades", name="Trades", color="#4c3fd6", icon='<path d="M4 15a8 8 0 0 1 16 0"/><path d="M2 15h20v3H2zM10 7V4h4v3"/>',
  h1="Skilled tradespeople for industry", sub="Qualified trades and technical workers for construction, manufacturing, maintenance and industrial operations.",
  img="div-trades", img2="rx-trades", cta="Find skilled tradespeople",
  roles=["Welders and metal fabricators", "Electricians", "Roofers and tilers", "Cabinet makers", "Stonemasons", "HVAC technicians", "Mechanical fitters", "Plant operators"],
  what="Trade and blue collar recruitment for employers who need qualified, reliable people on site.",
  who="Recruiters who check trade qualifications, licences and tickets, supported by migration agents for sponsored trades.",
  how="We confirm the skills and certifications you need, assess each candidate's practical experience and present people ready to work.",
  partner="Skilled trades are among the hardest roles to fill. We help builders, manufacturers and industrial businesses find qualified tradespeople locally and overseas, and help trades workers find steady work.",
  globe="We also place qualified tradespeople with construction and manufacturing employers in Europe.",
  jobs=[("Electrical field service technician", "Sydney, NSW", "$90k–$120k", 1), ("Qualified cabinet maker", "Brisbane, QLD", "$80k–$90k", 0), ("Welder, shipbuilding", "Rotterdam, Netherlands", "€38k–€46k", 2)]),
 dict(key="healthcare", name="Health", color="#d6409f", icon='<path d="M9 3h6v6h6v6h-6v6H9v-6H3V9h6z"/>',
  h1="Healthcare professionals for hospitals and care providers", sub="Qualified nurses, doctors, allied health and specialist healthcare staff.",
  img="div-healthcare", img2="rx-healthcare", cta="Find healthcare staff",
  roles=["Registered nurses", "General practitioners", "Psychologists", "Physiotherapists", "Medical imaging staff", "Midwives", "Occupational therapists", "Pharmacists"],
  what="Healthcare recruitment for hospitals, clinics, aged care and disability providers, with migration support for overseas-trained professionals.",
  who="Recruiters who understand registration requirements, working with migration agents who handle health-sector visas.",
  how="We check registrations and experience carefully, match people to the right setting and support them through to their first day.",
  partner="Healthcare providers face ongoing staff shortages, especially outside the major cities. We help them reach qualified professionals in Australia and overseas, and help health workers find roles where they're needed most.",
  globe="We also recruit nurses and allied health professionals for healthcare employers in Europe.",
  jobs=[("General practitioner", "Highfields, QLD", "$300k–$500k", 1), ("Registered nurse, aged care", "Toowoomba, QLD", "$85k–$100k", 1), ("Registered nurse, acute care", "Dublin, Ireland", "€40k–€50k", 2)]),
 dict(key="it", name="Tech", color="#8e4ec6", icon='<path d="M8 8l-5 4 5 4M16 8l5 4-5 4M14 5l-4 14"/>',
  h1="Technology talent for business", sub="Skilled professionals across software, cloud, cyber security, data and IT infrastructure.",
  img="div-it", img2="rx-it", cta="Find technology talent",
  roles=["Software developers", "Cloud engineers", "Cyber security specialists", "Network engineers", "Data analysts and engineers", "DevOps engineers", "IT support and service desk", "Business analysts"],
  what="IT recruitment for businesses that need specialist technical skills, including sponsorship for overseas talent.",
  who="Recruiters who follow the tech market closely, with migration agents who understand the skilled visa pathways for IT roles.",
  how="We assess technical skills properly, focus on business impact rather than keywords, and help new hires settle in, whether they're local or from overseas.",
  partner="Demand for technology skills keeps outpacing supply. We help businesses reach skilled IT professionals in Australia and around the world, and support those professionals and their families through relocation.",
  globe="We also recruit developers and cloud and security engineers for technology employers in Europe.",
  jobs=[("Network and cyber security engineer", "Gladstone, QLD", "$92k–$98k", 1), ("Cloud engineer, AWS", "Sydney, NSW", "$130k–$150k", 0), ("Senior backend developer", "Berlin, Germany", "€65k–€80k", 2)]), dict(key="mining", name="Mining", color="#8b5a2b", icon='<path d="M3 21l9-9"/><path d="M14.5 3.5c3 .5 5.5 3 6 6-2.5-1.5-5-2-7.5-1.5"/><path d="M14.5 3.5c-.5 2.5 0 5 1.5 7.5-3-.5-5.5-3-6-6"/>',
  h1="Mining and resources recruitment", sub="Skilled operators, trades and technical staff for mine sites, quarries and processing plants, on FIFO, DIDO and residential rosters.",
  img="div-mining", img2="rx-mining", cta="Find mining staff",
  roles=["Haul truck and dozer operators", "Excavator and loader operators", "Heavy diesel fitters", "Shotfirers and drillers", "Mining engineers", "Geologists and surveyors", "Maintenance electricians", "Site supervisors"],
  what="Recruitment for mines, quarries and resource companies, including sponsored overseas workers for skilled roles that are hard to fill.",
  who="Recruiters who understand site tickets, safety requirements and rosters, supported by in-house migration agents.",
  how="We check licences, tickets and site experience carefully, then present candidates who are ready for the roster and the location.",
  partner="Mining and resources projects across Australia need a steady supply of skilled operators and tradespeople, often in remote locations. We help operators and contractors find qualified people locally and overseas, and help workers find secure roles on site.",
  globe="We can also source experienced mining trades and operators for resource employers in Europe.",
  jobs=[("Heavy diesel fitter, FIFO", "Pilbara, WA", "$130k–$150k", 1), ("Dump truck operator", "Bowen Basin, QLD", "$110k–$125k", 0), ("Mine surveyor", "Kalgoorlie, WA", "$120k–$140k", 1)]),
 dict(key="hospitality", name="Hospitality", color="#0d9488", icon='<path d="M3 18h18"/><path d="M5 18a7 7 0 0 1 14 0"/><path d="M12 8V6M10 6h4"/>',
  h1="Hospitality staff for hotels, restaurants and venues", sub="Chefs, cooks, front-of-house and hotel staff for restaurants, hotels, resorts, clubs and catering businesses.",
  img="div-hospitality", img2="rx-hospitality", cta="Find hospitality staff",
  roles=["Chefs and sous chefs", "Cooks and kitchen hands", "Restaurant and cafe managers", "Baristas and waitstaff", "Hotel front office staff", "Housekeeping supervisors", "Bar and venue staff", "Event and catering staff"],
  what="Hospitality recruitment for busy kitchens, hotels and venues, including sponsored chefs and cooks from overseas.",
  who="Recruiters who know commercial kitchens and hotel operations, backed by migration agents who handle hospitality visas.",
  how="We understand your venue, menu and service style, check skills and references, and find people who fit your team and your busy periods.",
  partner="Hotels, restaurants and venues across Australia, especially in regional and tourist areas, struggle to find skilled staff. We help them reach experienced chefs and hospitality workers in Australia and overseas, and help those workers find good roles.",
  globe="We also recruit chefs and hotel staff for hospitality employers in Europe.",
  jobs=[("Head chef", "Byron Bay, NSW", "$85k–$95k", 1), ("Cook, commercial kitchen", "Darwin, NT", "$70k–$76k", 1), ("Hotel front office supervisor", "Melbourne, VIC", "$65k–$72k", 0)]),
 dict(key="care", name="Care", color="#c2255c", icon='<path d="M12 20s-6.5-4-8.5-8A4.5 4.5 0 0 1 12 7.5 4.5 4.5 0 0 1 20.5 12c-2 4-8.5 8-8.5 8z"/><path d="M8.5 12.5h7"/>',
  h1="Personal care and disability support staff", sub="Caring, qualified support workers for disability, aged care and home care providers.",
  img="div-care", img2="rx-care", cta="Find care workers",
  roles=["Disability support workers", "Aged care workers", "Personal care assistants", "Home care workers", "Support coordinators", "Community support workers", "Team leaders and house supervisors", "Allied health assistants"],
  what="Recruitment for disability, aged care and home care providers, including NDIS-registered services, with sponsorship for overseas carers where eligible.",
  who="Recruiters who understand the screening and qualifications care work requires, working with migration agents who know care sector visas.",
  how="We check qualifications, screening clearances and references, and look for people with the patience and care the role needs.",
  partner="Demand for disability and aged care support keeps growing faster than the workforce. We help providers find caring, qualified support workers in Australia and overseas, and help carers build stable careers.",
  globe="We also recruit care and support workers for providers in Europe.",
  jobs=[("Disability support worker", "Auburn, NSW", "$65k–$72k", 1), ("Aged care worker", "Toowoomba, QLD", "$62k–$68k", 1), ("Support coordinator, NDIS", "Perth, WA", "$80k–$90k", 0)]),
]

def hexicon(d):
    return HEX.format(c=d["color"], d=d["icon"])

def menu_item(d, current=""):
    cur = ' aria-current="page"' if current == f'recruitment-{d["key"]}.html' else ''
    return f'<a href="recruitment-{d["key"]}.html"{cur} class="dicon">{hexicon(d)}<span>AWR {d["name"]}</span></a>'

def page(d):
    tags = {0: '', 1: ' <span class="tag s">Visa sponsorship</span>', 2: ' <span class="tag eu">Europe</span>'}
    jobs = "".join(f'<div class="job{" vs" if f == 1 else ""}"><b>{t}</b><span class="pay">{p}</span><span class="meta">{l}</span><span><span class="tag">{d["name"]}</span>{tags[f]}</span></div>' for t, l, p, f in d["jobs"])
    others = "".join(f'<a class="oth" href="recruitment-{o["key"]}.html">{hexicon(o)}<span>AWR {o["name"]}</span></a>' for o in DIVS if o["key"] != d["key"])
    return f'''<header class="phero band dhero">
  <img class="phero-bg" src="assets/img/{d["img"]}.jpg" alt="">
  <div class="wrap">
    <p class="crumb"><a href="index.html">Home</a> / <span>Recruitment</span> / <span>AWR {d["name"]}</span></p>
    <p class="dname">{hexicon(d)}<span>AWR {d["name"]}</span></p>
    <h1>{d["h1"]}</h1>
    <p class="lead">{d["sub"]}</p>
    <div class="ctas" style="margin-top:28px"><a class="btn pri" href="submit-vacancy.html">{d["cta"]}</a><a class="btn ghost" href="#jobs" style="color:#fff">Browse jobs</a></div>
  </div>
</header>
<section class="band soft">
  <div class="wrap">
    <div class="head"><h2>Roles we recruit</h2><p>A selection of the positions our {d["name"].lower()} specialists fill most often.</p></div>
    <ul class="chips" style="--dc:{d["color"]}">{"".join(f"<li>{r}</li>" for r in d["roles"])}</ul>
  </div>
</section>
<section class="band">
  <div class="wrap">
    <div class="head"><h2>About AWR {d["name"]}</h2><p>A specialist division of <span data-brand>Aussie Worldwide Recruitment</span>, the Australian recruitment and skilled migration agency.</p></div>
    <div class="trio">
      <article><h3>What we do</h3><p>{d["what"]}</p></article>
      <article><h3>Who we are</h3><p>{d["who"]}</p></article>
      <article><h3>How we work</h3><p>{d["how"]}</p></article>
    </div>
  </div>
</section>
<section class="band soft">
  <div class="wrap split">
    <div class="pic"><img src="assets/img/{d["img2"]}.jpg" alt="{d["name"]} professionals at work" loading="lazy"></div>
    <div><p class="kick">Australia first, recruiting worldwide</p><h2>Your partner for {d["name"].lower()} staffing in Australia and beyond</h2>
      <p class="big">{d["partner"]}</p>
      <ul class="ticks"><li><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12l5 5 9-10"/></svg><span>Australian employers: local and international candidates, with visa sponsorship handled in-house</span></li>
      <li><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12l5 5 9-10"/></svg><span>{d["globe"]}</span></li></ul></div>
  </div>
</section>
<section class="band" id="jobs">
  <div class="wrap">
    <div class="head"><h2>Latest {d["name"].lower()} jobs</h2><a class="btn ghost" href="jobs.html?division={d["key"]}">View all jobs</a></div>
    <div class="jlist" data-division="{d["key"]}"><div class="empty">Loading jobs…</div></div>
  </div>
</section>
<section class="band soft">
  <div class="wrap">
    <div class="head"><h2>Our other divisions</h2><p>Specialist recruiters across eleven industries.</p></div>
    <div class="others">{others}</div>
  </div>
</section>'''
