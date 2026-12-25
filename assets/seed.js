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
return { jobs, posts };
})();
