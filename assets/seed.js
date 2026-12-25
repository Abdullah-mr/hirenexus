/* Sample content shown in demo mode (before the database is connected),
   and loaded into the database once as starter content. All jobs are samples. */
window.AWR_SEED = (() => {
const J = (id, title, division, location, country, work_type, salary, visa, summary, duties, needs, day) => ({
  id: "sample-" + id, ref: "AWR-" + (1000 + id), title, division, location, country, work_type, salary, visa_sponsorship: visa,
  summary, description: "About the role\n" + summary + "\n\nWhat you'll do\n" + duties.map(d => "- " + d).join("\n") + "\n\nWhat you'll need\n" + needs.map(d => "- " + d).join("\n") + "\n\nThis is a sample listing used to demonstrate the website.",
  status: "published", created_at: "2026-12-" + String(day).padStart(2, "0") + "T09:00:00Z"
});
const jobs = [
  J(1, "Heavy diesel fitter", "mining", "Pilbara, WA", "Australia", "Full time", "$135k–$155k + FIFO allowance", true,
    "A major contractor needs experienced heavy diesel fitters to maintain haul trucks and earthmoving fleet on a 2 weeks on, 1 week off FIFO roster.",
    ["Service, diagnose and repair mobile plant", "Complete planned maintenance and breakdown work", "Keep accurate service records"], ["Trade certificate in heavy diesel or equivalent", "3+ years on mining fleet", "Strong safety record"], 22),
  J(2, "Registered nurse, aged care", "healthcare", "Toowoomba, QLD", "Australia", "Full time", "$85k–$98k", true,
    "A respected not-for-profit aged care provider is looking for registered nurses to lead care teams across day and evening shifts.",
    ["Plan and deliver resident care", "Lead and support care staff", "Work with GPs and allied health"], ["AHPRA registration, or eligibility to register", "Aged care or acute experience", "Warm, clear communication"], 21),
  J(3, "Disability support worker", "care", "Adelaide, SA", "Australia", "Part time", "$34–$38 per hour", false,
    "Support people living with disability to build skills, join community activities and live independently.",
    ["Provide personal care and daily living support", "Help with community access and appointments", "Write clear shift notes"], ["Certificate III or IV in Individual Support (or similar)", "NDIS Worker Screening Check", "Driver's licence"], 20),
  J(4, "Chef de partie", "hospitality", "Gold Coast, QLD", "Australia", "Full time", "$70k–$76k", true,
    "A busy beachfront hotel restaurant needs a chef de partie to run a section across breakfast, lunch and dinner service.",
    ["Run your section to a high standard", "Prepare and portion to recipe", "Train junior kitchen staff"], ["Certificate IV in Commercial Cookery or equivalent", "2+ years in a quality kitchen", "Flexible with rosters"], 19),
  J(5, "Civil engineer, roads", "engineering", "Brisbane, QLD", "Australia", "Full time", "$120k–$140k", true,
    "Join a growing consultancy designing road and drainage upgrades for state and local government clients.",
    ["Design road, drainage and earthworks packages", "Prepare reports and specifications", "Liaise with clients and authorities"], ["Degree in civil engineering", "5+ years in road design", "Experience with 12d or Civil 3D"], 18),
  J(6, "Light vehicle technician", "automotive", "Sydney, NSW", "Australia", "Full time", "$80k–$95k", true,
    "A prestige dealership is growing its service team and needs qualified technicians for servicing, diagnostics and repairs.",
    ["Service and repair late-model vehicles", "Diagnose electrical and mechanical faults", "Complete warranty work to manufacturer standards"], ["Automotive trade qualification", "3+ years post-trade", "Diagnostic software experience"], 17),
  J(7, "Electrician", "trades", "Perth, WA", "Australia", "Full time", "$45–$52 per hour", false,
    "Commercial electrical contractor needs licensed electricians for fit-out and maintenance projects across Perth.",
    ["Install and test commercial electrical systems", "Read drawings and follow specifications", "Fault-find and maintain installations"], ["WA electrical licence", "Commercial experience", "White card"], 16),
  J(8, "Farm hand, broadacre", "agriculture", "Wagga Wagga, NSW", "Australia", "Full time", "$62k–$70k + housing", true,
    "Family-owned broadacre farm needs an all-rounder for seeding, harvest and general farm work.",
    ["Operate tractors and harvest machinery", "Maintain fences, sheds and equipment", "Help with livestock when needed"], ["Farm machinery experience", "Mechanical skills", "Happy to work long seasonal hours"], 15),
  J(9, "Software engineer, back end", "it", "Melbourne, VIC", "Australia", "Full time", "$140k–$165k", true,
    "A fintech scale-up wants an experienced back-end engineer to build secure, high-volume payment services.",
    ["Design and build APIs and services", "Improve reliability and performance", "Review code and mentor others"], ["5+ years building production services", "Strong Java, Go or Node.js", "Cloud experience (AWS or GCP)"], 14),
  J(10, "Laboratory technician", "scientific", "Adelaide, SA", "Australia", "Contract", "$38–$44 per hour", false,
    "Food testing laboratory needs a technician for a 12-month contract covering microbiology and chemistry testing.",
    ["Prepare and test samples", "Record results accurately", "Maintain lab equipment and stock"], ["Degree or diploma in science", "Lab experience", "Attention to detail"], 13),
  J(11, "Welder, structural steel", "trades", "Rotterdam, Netherlands", "Netherlands", "Full time", "€3,200–€3,800 per month", false,
    "A shipbuilding and steel fabrication company in the Netherlands is hiring experienced structural welders.",
    ["Weld structural steel to drawings", "Work with MIG, MAG and TIG processes", "Check work for quality"], ["Recognised welding qualification", "3+ years' experience", "Right to work in the EU, or eligibility through the employer"], 12),
  J(12, "Project engineer, renewables", "engineering", "Munich, Germany", "Germany", "Full time", "€62k–€74k", false,
    "A renewable energy developer is hiring a project engineer for solar and battery projects across southern Germany.",
    ["Coordinate design, procurement and construction", "Track budgets and schedules", "Work with contractors and grid operators"], ["Engineering degree", "3+ years in energy projects", "English required, German an advantage"], 11),
  J(13, "Care assistant", "care", "Dublin, Ireland", "Ireland", "Full time", "€30k–€34k", false,
    "Home care provider seeks caring, reliable care assistants to support older people in their own homes.",
    ["Help with personal care and daily routines", "Provide companionship", "Record visits and report changes"], ["Care qualification (QQI Level 5 or similar) or willingness to train", "Good English", "Right to work in Ireland, or eligibility through the employer"], 10),
  J(14, "Mechanical engineer, maintenance", "mining", "Mackay, QLD", "Australia", "Full time", "$150k–$170k", true,
    "Coal processing operation seeks a maintenance engineer to improve plant reliability.",
    ["Lead maintenance strategies and root cause analysis", "Plan shutdowns", "Manage contractors"], ["Mechanical engineering degree", "Mining or processing plant experience", "Reliability engineering skills"], 9)
];
const posts = [
  { id: "sample-p1", slug: "spot-a-fake-job-offer", title: "Scam alert: how to spot a fake job offer", category: "Candidates", image_url: "assets/img/news-2.jpg", status: "published", published_at: "2026-12-18T09:00:00Z",
    excerpt: "Fake recruiters often ask for money or personal documents. Here are the warning signs, and what to do if you're unsure.",
    body: "Job scams are becoming more common, and they often target people hoping to work overseas. Scammers may copy the name and logo of a real recruitment agency to look genuine.\n\nWarning signs\n- You are asked to pay for a job offer, a 'placement fee' or 'visa processing' before anything is confirmed.\n- The offer arrives without an interview, or after a very short chat online.\n- Messages come from a personal email address or a messaging app only.\n- You are pushed to decide or pay quickly.\n- The salary looks far higher than normal for the role.\n\nWhat we will never do\nWe never ask candidates to pay for a job offer. Australian visa application charges are paid to the Department of Home Affairs, and any migration agent fees are set out in a written agreement before work starts.\n\nIf you're unsure\nDon't send money or documents. Contact us using the phone number or email on this website and we will tell you whether the message is genuine." },
  { id: "sample-p2", slug: "employer-guide-482-visa", title: "An employer's plain guide to the Skills in Demand (482) visa", category: "Employers", image_url: "assets/img/banner-sponsor.jpg", status: "published", published_at: "2026-12-10T09:00:00Z",
    excerpt: "Thinking of sponsoring a skilled worker from overseas? Here's how the three steps of sponsorship, nomination and visa fit together.",
    body: "The Skills in Demand visa (subclass 482) lets Australian employers sponsor skilled workers from overseas when they can't find a suitable person locally. It replaced the Temporary Skill Shortage visa in December 2024.\n\nThe three steps\n- Sponsorship: your business applies to become an approved sponsor.\n- Nomination: you nominate the role, showing it is genuine, that you have tested the local labour market where required, and that you will pay the market salary.\n- Visa: the worker applies for the visa, showing their skills, experience, English and health and character.\n\nThe streams\nThe visa has a Specialist Skills stream for highly paid roles, a Core Skills stream for occupations on the Core Skills Occupation List, and a Labour Agreement stream for employers with a labour agreement.\n\nYour obligations\nApproved sponsors must meet ongoing obligations, such as paying the agreed salary, keeping records and telling the Department about certain changes.\n\nRules, salary thresholds and occupation lists change regularly. Talk to a registered migration agent before you start, so your application is based on the current requirements." },
  { id: "sample-p3", slug: "first-month-in-australia-checklist", title: "Starting work in Australia: your first-month checklist", category: "Candidates", image_url: "assets/img/news-3.jpg", status: "published", published_at: "2026-12-02T09:00:00Z",
    excerpt: "From a tax file number to Medicare, here's what to sort out in your first few weeks after arriving for a new job.",
    body: "Arriving in Australia for a new job is exciting, and a little planning makes the first weeks much easier.\n\nIn your first week\n- Apply for a tax file number (TFN) online through the Australian Taxation Office.\n- Open an Australian bank account. Many banks let you start before you arrive.\n- Get a local mobile SIM.\n- Check whether you can enrol in Medicare. This depends on your visa and country.\n\nBefore your first pay day\n- Give your employer your TFN, bank details and superannuation fund.\n- Read your employment contract and visa conditions carefully.\n\nSettling in\n- Find out how public transport works in your city.\n- Look up local community groups for people from your home country.\n- Keep copies of your visa grant and important documents.\n\nIf you were placed by us, your consultant will check in during your first weeks. Just ask if you need help." }
];
posts.push(...[{"id": "sample-n1", "slug": "skills-in-demand-visa-two-years-on", "title": "The Skills in Demand visa two years on: what employers should know", "category": "Employers", "image_url": "assets/img/banner-sponsor.jpg", "status": "published", "published_at": "2026-12-22T09:00:00Z", "excerpt": "The 482 Skills in Demand visa has now been running for two years. Here's a refresher on the three streams and the changes that matter most to employers.", "body": "The Skills in Demand (SID) visa replaced the Temporary Skill Shortage visa on 7 December 2024. It kept the subclass number 482, but changed how sponsorship works in several important ways.

Three streams
- Specialist Skills: for highly paid roles in most occupations, excluding trades, machinery operators, drivers and labourers.
- Core Skills: for occupations on the Core Skills Occupation List, with a salary at or above the Core Skills Income Threshold.
- Labour Agreement: for employers who have a labour agreement, including regional DAMAs.

What changed for workers
Sponsored workers now need only one year of relevant experience, can change sponsors more easily, and have up to 180 days to find a new sponsor if their job ends. Time with any approved sponsor counts towards permanent residence, which can make roles easier to fill.

What it means for you
The salary thresholds are indexed every 1 July, so a salary that qualified last year may not qualify now. Check the current threshold and the market rate for the role before you advertise, and plan your labour market testing early.

If you're thinking about sponsoring someone in 2027, talk to us. We can find the right candidate and handle the sponsorship together."}, {"id": "sample-n2", "slug": "labour-market-testing-explained", "title": "Labour market testing explained in plain English", "category": "Employers", "image_url": "assets/img/path-employers.jpg", "status": "published", "published_at": "2026-12-19T09:00:00Z", "excerpt": "Before most sponsored nominations, employers must show they tried to hire locally. Here's what labour market testing involves.", "body": "Labour market testing (LMT) is how an employer shows the Department of Home Affairs that it genuinely tried to find a suitable Australian worker before sponsoring someone from overseas.

What it usually involves
- Advertising the role in Australia, in the ways and for the time the rules require.
- Including key details in the ads, such as the job title, skills needed and salary range.
- Keeping copies of the ads and a record of the applications received and the outcome.

Timing matters
Ads must be recent when you lodge the nomination. If too much time passes, you may need to advertise again, which delays the process.

Exemptions
Some situations don't need LMT, for example where an international trade obligation applies. Whether an exemption applies depends on the worker's nationality and the role, so check before you skip it.

How we help
Because we're recruiters as well as migration specialists, our job advertising doubles as evidence of genuine local recruitment. If we find a great local candidate, you've filled the role. If not, the evidence is ready for sponsorship."}, {"id": "sample-n3", "slug": "sponsor-obligations-checklist", "title": "Sponsor obligations: a simple checklist for approved sponsors", "category": "Employers", "image_url": "assets/img/step-1.jpg", "status": "published", "published_at": "2026-12-16T09:00:00Z", "excerpt": "Becoming an approved sponsor comes with ongoing responsibilities. Use this checklist to stay on the right side of the rules.", "body": "Approved sponsors must meet obligations for as long as they sponsor workers and for a period afterwards. Breaching them can lead to fines or a bar on sponsoring.

The checklist
- Pay sponsored workers at least the salary in the nomination, and give them the same conditions as Australian staff.
- Make sure the worker only does the occupation they were nominated for.
- Keep records of pay, duties and hours.
- Tell the Department about certain events within the time allowed, such as the worker leaving or the business changing its name or address.
- Cooperate with inspectors and respond to monitoring requests.
- Pay reasonable return travel costs if asked when employment ends.
- Never ask the worker to pay or repay sponsorship costs or the Skilling Australia Fund levy.

Good habits
Keep a simple file for each sponsored worker, and diarise salary reviews against any change in threshold. If your business is restructuring, get advice before you make changes.

We offer compliance check-ups for sponsors. Contact us to arrange one."}, {"id": "sample-n4", "slug": "hiring-overseas-nurses-for-aged-care", "title": "How aged care providers hire overseas nurses and care workers", "category": "Employers", "image_url": "assets/img/rx-care.jpg", "status": "published", "published_at": "2026-12-12T09:00:00Z", "excerpt": "Aged care faces ongoing staff shortages. Here are the main routes providers use to bring in overseas nurses and care workers.", "body": "Many aged care providers can find some staff locally but struggle to fill every shift, especially with registered nurses and in regional areas.

Registered and enrolled nurses
Nurses trained overseas must be registered with the Nursing and Midwifery Board of Australia before they can work as nurses. Registration takes planning, so start early. Once registration is on track, nurses can often be sponsored on the Skills in Demand visa.

Care workers
Personal care workers are often not on standard occupation lists. Providers commonly use the Aged Care Industry Labour Agreement, which allows sponsorship of care workers on agreed terms.

What makes it work
- A realistic timeline that allows for registration and visa processing.
- Good onboarding and support with housing and settling in.
- Clear, fair pay and rosters from day one.

Our Care and Health divisions recruit for providers across Australia, and our migration team handles the agreement and visas."}, {"id": "sample-n5", "slug": "hiring-overseas-motor-mechanics", "title": "Hiring overseas motor mechanics: a practical guide for workshops", "category": "Employers", "image_url": "assets/img/rx-automotive.jpg", "status": "published", "published_at": "2026-12-09T09:00:00Z", "excerpt": "Qualified mechanics are hard to find in many parts of Australia. Here's how dealerships and workshops recruit from overseas.", "body": "Workshops across Australia report long waits to fill mechanic roles, particularly in regional towns.

Check the occupation
Motor mechanic roles are commonly eligible for employer sponsorship. We confirm the current occupation list and the correct occupation code for your role.

Skills assessment
Overseas mechanics usually need a skills assessment, often including a practical or technical interview, to show their trade skills meet Australian standards. Allow time for this in your plan.

Licences and tools
Think about what the role needs on day one, such as an Australian driver licence, air-conditioning handling licences, or specific diagnostic experience. Build these into your job description.

Settling in
Helping a new mechanic find housing and get to know the area makes a big difference to retention.

Our Automotive division recruits mechanics, auto electricians, panel beaters and service staff, and our migration team handles the sponsorship."}, {"id": "sample-n6", "slug": "engineers-for-mining-and-resources", "title": "Sponsoring engineers for mining and resources", "category": "Employers", "image_url": "assets/img/rx-mining.jpg", "status": "published", "published_at": "2026-12-05T09:00:00Z", "excerpt": "Senior engineers are among the hardest roles to fill on mine sites. Here's how sponsorship can help.", "body": "Mining and resources companies compete hard for experienced mining, geotechnical, electrical and mechanical engineers.

Which visa fits
- Specialist Skills stream: for highly paid senior roles, with priority processing.
- Core Skills stream: for occupations on the Core Skills Occupation List.
- 494 regional visa: for regional sites, with a pathway to permanent residence.
- Direct permanent residence through the 186: for experienced engineers with a positive skills assessment.

Skills assessment
Engineers Australia assesses most engineering occupations. Getting the assessment early speeds up everything else.

FIFO and rosters
Be clear in your offer about rosters, accommodation and the base location, since these affect visa conditions and regional eligibility.

Our Engineering and Mining divisions work with operators and contractors around Australia."}, {"id": "sample-n7", "slug": "why-regional-australia", "title": "Why regional Australia could be your best move", "category": "Candidates", "image_url": "assets/img/rx-agriculture.jpg", "status": "published", "published_at": "2026-12-01T09:00:00Z", "excerpt": "Regional visas open more doors than many people expect, and most of Australia counts as regional.", "body": "For migration, regional Australia means everywhere except the metropolitan areas of Sydney, Melbourne and Brisbane. That includes Perth, Adelaide, Canberra, Hobart, Darwin and the Gold Coast.

The advantages
- More occupations are eligible for regional visas.
- Extra points for the 491 visa and for regional study.
- A pathway to permanent residence through the 191 visa.
- Strong demand for skilled workers in health, trades, agriculture, mining and hospitality.
- Often a more relaxed lifestyle and lower housing costs.

The commitment
Regional visas require you to live and work in a regional area. Make sure the town suits you and your family before you commit.

Browse regional jobs on our job board, or ask us about the 494 and 491 visas."}, {"id": "sample-n8", "slug": "dama-explained-for-employers", "title": "DAMAs explained: regional labour agreements for employers", "category": "Employers", "image_url": "assets/img/div-agriculture.jpg", "status": "published", "published_at": "2026-11-27T09:00:00Z", "excerpt": "If your business is in a DAMA region, you may be able to sponsor workers in roles that standard visas don't cover.", "body": "A Designated Area Migration Agreement (DAMA) is a labour agreement between the Australian Government and a regional body. It lets local employers sponsor workers in a wider range of occupations, sometimes with concessions.

What a DAMA can offer
- Access to occupations that aren't on standard lists, including some semi-skilled roles.
- Possible concessions on age, English and salary, depending on the occupation.
- Pathways to permanent residence for many roles.

How it works
- Check that your business is in the DAMA area and the occupation is on its list.
- Apply for endorsement from the region's designated representative.
- Apply for your own labour agreement under the DAMA.
- Nominate workers and lodge their visas.

DAMAs operate in parts of several states and territories. We can tell you whether one covers your business and how long the process is likely to take."}, {"id": "sample-n9", "slug": "boost-your-skilled-visa-points", "title": "Seven ways to boost your skilled visa points", "category": "Migration", "image_url": "assets/img/path-visa.jpg", "status": "published", "published_at": "2026-11-24T09:00:00Z", "excerpt": "Invitations for skilled visas often go to scores well above the pass mark. Here are practical ways to improve yours.", "body": "The pass mark for the 189, 190 and 491 visas is 65, but invitation rounds are competitive. Every extra five points can make a difference.

Ways to add points
- Improve your English. Proficient English adds 10 points and superior adds 20.
- Gain more skilled work experience, in Australia or overseas.
- Apply for state nomination (+5) or regional nomination (+15).
- Complete a Professional Year in Australia if one is available for your occupation.
- Gain accreditation in a community language through NAATI.
- Study in regional Australia.
- Check your partner's points: a skilled partner can add 10.

Claim only what you can prove
You must be able to prove every point you claim at the time you're invited. Incorrect claims can lead to refusal.

Try our points calculator, then book a free assessment to check your plan."}, {"id": "sample-n10", "slug": "australian-style-resume-tips", "title": "How to write an Australian-style resume", "category": "Candidates", "image_url": "assets/img/path-jobseekers.jpg", "status": "published", "published_at": "2026-11-20T09:00:00Z", "excerpt": "Australian employers expect a clear, focused resume. Here's how to adapt yours.", "body": "A strong resume gets you to interview. Australian recruiters usually spend under a minute on a first read, so clarity matters.

The basics
- Keep it to two or three pages.
- Start with a short profile: your occupation, years of experience and what you're looking for.
- List your work history with the most recent first, including dates (month and year).
- Use bullet points for achievements, not just duties.
- Include licences, registrations and qualifications.

What to leave out
Australian resumes don't usually include a photo, date of birth, marital status or religion.

Visa details
Say clearly what your visa or work rights are, or that you'll need sponsorship. Employers appreciate knowing up front.

When you're ready, submit your resume and our recruiters will be in touch about matching roles."}, {"id": "sample-n11", "slug": "which-english-test-to-choose", "title": "IELTS, PTE, TOEFL or OET: which English test should you take?", "category": "Migration", "image_url": "assets/img/news-2.jpg", "status": "published", "published_at": "2026-11-17T09:00:00Z", "excerpt": "Several English tests are accepted for Australian visas. Here's how to choose.", "body": "Most skilled and employer-sponsored visas need proof of English. Several tests are accepted, and the best one depends on you.

The main options
- IELTS: widely available, with a speaking test in person.
- PTE Academic: fully computer-based, with fast results.
- TOEFL iBT: available in many countries.
- OET: designed for health professionals and accepted by health registration boards.
- Cambridge C1 Advanced: accepted for many visas.

How to choose
- Check which tests your visa and your registration body accept.
- Try a practice test in each format.
- Think about the score you need: proficient or superior English earns extra points.

Results are usually valid for three years for visa purposes. Book early, as test dates fill up."}, {"id": "sample-n12", "slug": "skills-assessment-common-mistakes", "title": "Five common skills assessment mistakes and how to avoid them", "category": "Migration", "image_url": "assets/img/news-1.jpg", "status": "published", "published_at": "2026-11-13T09:00:00Z", "excerpt": "A skills assessment is the foundation of most skilled visas. These mistakes cause delays and refusals.", "body": "A skills assessment confirms your qualifications and experience meet Australian standards. Small errors can cost months.

The mistakes
- Choosing the wrong occupation code. Your duties must closely match the occupation description.
- Weak employment references. References should show your duties, hours, dates and salary, on company letterhead.
- Gaps in evidence. Payslips, tax records or contracts help prove the work was paid and genuine.
- Uncertified documents. Follow the assessing authority's rules on copies and translations.
- Leaving it too late. Some authorities take months, and results can expire.

Get it right first time
We review your evidence and help choose the right occupation before you apply."}, {"id": "sample-n13", "slug": "national-innovation-visa-overview", "title": "The National Innovation visa: who is it for?", "category": "Migration", "image_url": "assets/img/gal-6.jpg", "status": "published", "published_at": "2026-11-10T09:00:00Z", "excerpt": "The National Innovation visa offers permanent residence to exceptional talent. Here's who it suits.", "body": "The National Innovation visa (subclass 858) replaced the Global Talent visa in December 2024. It is a permanent visa for people with an internationally recognised record of exceptional achievement.

Who it suits
- Researchers and academics with a significant body of work.
- Founders and entrepreneurs who have built successful businesses.
- Senior professionals recognised as leaders in their field.
- Elite athletes and creatives.

How it works
You lodge an Expression of Interest and need to be invited. You also need a nominator with a national reputation in your field.

Key benefits
- Permanent residence straight away.
- No age limit and no employer sponsorship.

It is very competitive, so strong evidence is essential. Book a consultation to discuss your profile."}, {"id": "sample-n14", "slug": "working-holiday-to-sponsorship", "title": "From working holiday to sponsored job: what to know", "category": "Candidates", "image_url": "assets/img/gal-2.jpg", "status": "published", "published_at": "2026-11-06T09:00:00Z", "excerpt": "Many working holiday makers find an employer who wants them to stay. Here's how that can work.", "body": "Working holiday visas let young people work in Australia for up to a year, with options to extend. Some go on to be sponsored by an employer.

Before you're sponsored
- Your occupation needs to be eligible for sponsorship.
- You generally need at least one year of relevant experience.
- You may need a skills assessment and an English test.
- The employer must become an approved sponsor and meet the salary requirements.

Plan ahead
If an employer wants to sponsor you, start the process early. Your current visa needs to stay valid while applications are processed.

Talk to us if your employer is interested. We can explain the options to both of you."}, {"id": "sample-n15", "slug": "choosing-where-to-live", "title": "Choosing where to live in Australia", "category": "Candidates", "image_url": "assets/img/gal-5.jpg", "status": "published", "published_at": "2026-11-03T09:00:00Z", "excerpt": "Australia is big and varied. Here's how to choose the city or town that suits you.", "body": "Your choice of location affects your job prospects, visa options, costs and lifestyle.

Things to weigh up
- Jobs: where is your occupation in demand?
- Visas: regional areas can offer more visa options.
- Housing: costs vary widely between and within cities.
- Climate: from tropical Darwin to cool Hobart.
- Community: many cities have established communities from around the world.

Visit or research first
Look at local job boards, rental listings and community groups before you commit.

Browse jobs by city on our website to see where demand is strongest for your skills."}, {"id": "sample-n16", "slug": "workers-rights-for-visa-holders", "title": "Know your rights: workplace protections for visa holders", "category": "Candidates", "image_url": "assets/img/step-3.jpg", "status": "published", "published_at": "2026-10-30T09:00:00Z", "excerpt": "Every worker in Australia has the same workplace rights, whatever their visa.", "body": "Australian workplace laws protect everyone, including temporary visa holders.

Your rights include
- At least the minimum pay for your job under the relevant award or agreement.
- A payslip within one working day of being paid.
- Superannuation contributions from your employer.
- A safe workplace.
- The right to raise concerns without being punished.

Red flags
- Being paid in cash with no payslip.
- Being asked to pay back part of your wages.
- Having your passport held by your employer.

Where to get help
The Fair Work Ombudsman gives free advice, including to visa holders. The Workplace Justice visa may help people pursuing exploitation claims to stay in Australia while their case is dealt with."}, {"id": "sample-n17", "slug": "recruiting-skilled-staff-for-europe", "title": "Recruiting skilled staff for employers in Europe", "category": "Employers", "image_url": "assets/img/gal-3.jpg", "status": "published", "published_at": "2026-10-27T09:00:00Z", "excerpt": "European employers face many of the same skills shortages as Australia. Here's how we help.", "body": "Employers across Europe are competing for engineers, health professionals, IT specialists and skilled tradespeople.

How we help European employers
- Search across our international candidate network.
- Screening, interviews and reference checks.
- Shortlists of candidates who are serious about relocating.

What candidates should know
Each European country has its own work permit rules. Your employer and the relevant national authorities or advisers handle the work permit. We focus on finding the right match.

Interested in a European role? Register your resume and tell us which countries interest you."}, {"id": "sample-n18", "slug": "partner-visa-evidence-tips", "title": "Partner visa evidence: what really helps", "category": "Migration", "image_url": "assets/img/news-3.jpg", "status": "published", "published_at": "2026-10-23T09:00:00Z", "excerpt": "A partner visa depends on showing a genuine relationship. Here's the evidence that makes a difference.", "body": "Partner visas are assessed on whether your relationship is genuine and continuing. Evidence is grouped into four areas.

The four areas
- Financial: joint accounts, shared bills, joint assets.
- Household: living together, sharing chores and responsibilities.
- Social: being known as a couple by friends and family; statements from people who know you.
- Commitment: your knowledge of each other, plans for the future, time spent together.

Tips
- Quality beats quantity. Choose clear, dated evidence.
- Explain any time apart, such as work or visa restrictions.
- Keep collecting evidence for the second stage.

A registered migration agent can review your evidence before you lodge."}]);
return { jobs, posts };
})();
