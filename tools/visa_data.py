"""Visa library content: one entry per visa page (visa-<slug>.html).
Plain-English summaries written for this site. Figures that change every year
(fees, salary thresholds) are deliberately left out; pages point readers to a
free assessment instead. Facts reviewed December 2026."""

GROUPS = [
 ("employer", "Employer sponsored"),
 ("skilled", "Skilled and points-tested"),
 ("regional", "Regional and labour agreements"),
 ("short", "Short-term work and training"),
 ("talent", "Talent and business"),
 ("family", "Partner and family"),
 ("study", "Study and graduates"),
 ("visit", "Visitors and working holidays"),
 ("residence", "Residence, citizenship and reviews"),
]

# Each visa: slug, code, name, group, kind, short, intro, who, features, streams, reqs, steps, pathway, faqs, related
V = []
def visa(**k): V.append(k)

visa(slug="482-skills-in-demand", code="482", name="Skills in Demand visa", group="employer", kind="Temporary, up to 4 years",
 short="Australia's main employer-sponsored work visa, for skilled workers with an approved sponsor.",
 intro="The Skills in Demand (SID) visa lets an approved Australian employer sponsor a skilled worker for up to four years. It replaced the Temporary Skill Shortage visa on 7 December 2024 and kept the same subclass number, 482. Most streams give a clear pathway to permanent residence.",
 who=["Skilled workers with an Australian job offer from an approved sponsor", "Employers who could not find a suitable Australian worker for the role", "Current 482 holders changing employers"],
 features=["Stay for up to four years", "Bring your partner and children, who can work and study", "Change to another approved sponsor; you have 180 days to find a new one if your job ends", "Time with any approved sponsor counts towards permanent residence", "No age limit for the visa itself", "Pathway to the 186 Employer Nomination Scheme after two years"],
 streams=[("Specialist Skills stream", "For highly paid roles in most occupations except trades, machinery operators, drivers and labourers. The salary must meet the Specialist Skills Income Threshold.", "482-specialist-skills"),
          ("Core Skills stream", "For occupations on the Core Skills Occupation List (CSOL), with a salary at or above the Core Skills Income Threshold. Most sponsored workers use this stream.", "482-core-skills"),
          ("Labour Agreement stream", "For workers nominated by an employer that has a labour agreement, such as a DAMA. Terms are set in the agreement.", "482-labour-agreement")],
 reqs=["A nomination from an approved Standard Business Sponsor", "At least one year of relevant work experience", "The skills and qualifications for the occupation, and a skills assessment where required", "English at the level required for the stream", "Health and character requirements", "A salary at or above the market rate and the relevant income threshold"],
 steps=["The employer becomes an approved sponsor (or uses its existing approval)", "The employer completes labour market testing where required", "The employer lodges a nomination for the role", "The worker lodges the visa application", "The Department decides; the worker starts with the sponsor"],
 pathway="After two years with an approved sponsor, many 482 holders can move to permanent residence through the 186 Temporary Residence Transition stream.",
 faqs=[("Is the Skills in Demand visa the same as the old TSS visa?", "It replaced the TSS visa for new applications from 7 December 2024. The subclass number is still 482, but the streams, experience rules and pathway to permanent residence changed."),
       ("How much work experience do I need?", "Generally at least one year of relevant full-time experience (or the part-time equivalent) in the last five years."),
       ("Can my family come with me?", "Yes. You can include your partner and dependent children. Your partner can work and your children can go to school."),
       ("What happens if I lose my job?", "You usually have up to 180 days in a row (and 365 days in total across the visa) to find a new sponsor, apply for another visa or leave Australia.")],
 related=["482-core-skills", "482-specialist-skills", "186-employer-nomination", "employer-sponsorship"])

visa(slug="482-core-skills", code="482", name="Core Skills stream", group="employer", kind="Temporary, up to 4 years",
 short="The Skills in Demand stream used by most sponsored workers, for occupations on the Core Skills Occupation List.",
 intro="The Core Skills stream is the main route for sponsored skilled workers. The occupation must be on the Core Skills Occupation List (CSOL), and the salary must meet the Core Skills Income Threshold and the market rate for the job. It covers a wide range of professions and trades, including registered nurses, engineers, mechanics, chefs and electricians.",
 who=["Workers whose occupation is on the CSOL", "Trades and professional roles paid at or above the Core Skills Income Threshold"],
 features=["Up to four years", "Covers trades and some machinery operator roles", "Pathway to permanent residence through the 186"],
 streams=[], reqs=["Occupation on the Core Skills Occupation List", "Salary at or above the Core Skills Income Threshold (indexed each 1 July) and the annual market salary rate", "At least one year of relevant experience", "Competent English for most applicants (exemptions apply)", "A skills assessment for some occupations and passport holders"],
 steps=[], pathway="Apply for the 186 Temporary Residence Transition stream after two years with your sponsor, if you meet the age, English and other requirements.",
 faqs=[("Where is the Core Skills Occupation List?", "The CSOL is published by the Department of Home Affairs. It lists more than 450 occupations. We check the current list for your role before any application."),
       ("What if my salary is below the threshold?", "The Core Skills stream won't be available. A labour agreement or DAMA, or a different visa, may be an option.")],
 related=["482-skills-in-demand", "482-specialist-skills", "occupation-lists", "186-employer-nomination"])

visa(slug="482-specialist-skills", code="482", name="Specialist Skills stream", group="employer", kind="Temporary, up to 4 years",
 short="A faster Skills in Demand stream for highly paid specialists in most occupations.",
 intro="The Specialist Skills stream is for highly skilled people earning at or above the Specialist Skills Income Threshold. It is open to most occupations, not only those on an occupation list, but it excludes trades workers, machinery operators and drivers, and labourers. The government aims to process these applications quickly.",
 who=["Senior professionals, specialists and executives", "Roles paid above the Specialist Skills Income Threshold"],
 features=["Open to almost any occupation (with the exclusions above)", "Priority processing target", "Up to four years, with a pathway to permanent residence"],
 streams=[], reqs=["Salary at or above the Specialist Skills Income Threshold (indexed each 1 July) and the market rate", "Occupation not in the excluded groups", "At least one year of relevant experience", "English, health and character requirements"], steps=[],
 pathway="As with the other streams, holders may move to the 186 after two years with an approved sponsor.",
 faqs=[("Do I need a skills assessment?", "Usually not for this stream, but the Department can ask for one. We check this for your occupation.")],
 related=["482-skills-in-demand", "482-core-skills", "executive"])

visa(slug="482-labour-agreement", code="482", name="Labour Agreement stream", group="employer", kind="Temporary, up to 4 years",
 short="Sponsorship through an employer's labour agreement or a regional DAMA.",
 intro="When an employer has a labour agreement with the Australian Government, it can sponsor workers in the occupations and on the terms the agreement allows. These agreements can include occupations that are not on standard lists, and concessions on age, English or salary.",
 who=["Workers nominated under a company, industry, project or Designated Area Migration Agreement"],
 features=["Access to occupations not on standard lists", "Possible concessions on age, English and salary", "Pathway to permanent residence where the agreement allows"],
 streams=[], reqs=["Nomination by an employer with a current labour agreement", "Skills, experience and English set by the agreement"], steps=[],
 pathway="Many agreements include a pathway to the 186 Labour Agreement stream.",
 faqs=[("How do I find an employer with a labour agreement?", "Agreements are private to each employer. Our recruiters work with employers in sectors such as aged care, agriculture, meat processing and regional industries that commonly use them.")],
 related=["labour-agreements", "dama", "482-skills-in-demand"])

visa(slug="186-employer-nomination", code="186", name="Employer Nomination Scheme", group="employer", kind="Permanent",
 short="Permanent residence for skilled workers nominated by an Australian employer.",
 intro="The Employer Nomination Scheme (ENS) visa gives permanent residence to skilled workers nominated by an Australian employer. It works in two stages: the employer nominates the position, then the worker applies for the visa.",
 who=["482 holders who have worked for their sponsor for two years", "Skilled workers with a positive skills assessment and at least three years of experience", "Workers sponsored under a labour agreement"],
 features=["Permanent residence from the day of grant", "Live, work and study anywhere in Australia", "Access to Medicare", "Sponsor eligible family members, and apply for citizenship once eligible"],
 streams=[("Temporary Residence Transition stream", "For 482 (and older 457) holders who have worked for their sponsoring employer for at least two years. A skills assessment is usually not needed.", ""),
          ("Direct Entry stream", "For people who have not worked for the sponsor on a 482, or who are applying from overseas. Needs a positive skills assessment, at least three years of relevant experience and an occupation on the relevant list.", ""),
          ("Labour Agreement stream", "For workers nominated under a labour agreement. Age, skills and English are set by the agreement.", "")],
 reqs=["A nomination from an Australian employer for a genuine full-time position", "Under 45 at the time of application, unless an exemption applies", "Competent English, unless exempt", "Health and character requirements", "A salary at or above the market rate and the income threshold"],
 steps=["The employer lodges the 186 nomination", "The worker lodges the visa application (often at the same time)", "The Department decides both applications"],
 pathway="186 holders can usually apply for Australian citizenship after meeting the residence requirement.",
 faqs=[("Does my employer have to keep employing me after the grant?", "The visa is permanent and doesn't have ongoing sponsor conditions, but the position must be genuine and both parties should intend for it to continue for at least two years."),
       ("Are there exemptions to the age limit?", "Yes, for example for some highly paid workers, certain medical practitioners and some regional situations. We check exemptions individually.")],
 related=["482-skills-in-demand", "employer-sponsorship", "citizenship"])

visa(slug="employer-sponsorship", code="Guide", name="How employer sponsorship works", group="employer", kind="Guide for employers",
 short="Becoming a sponsor, nominating a role, labour market testing, the training levy and your obligations.",
 intro="Sponsoring an overseas worker involves three linked applications: sponsorship approval for your business, a nomination for the position, and the worker's visa. Our recruiters and migration team handle all three alongside the search for the right person.",
 who=["Australian businesses that can't find suitable local staff", "Businesses that have found an overseas candidate already"],
 features=["Standard Business Sponsorship is generally approved for five years", "One approval lets you sponsor more than one worker", "We prepare all three applications and the supporting evidence"],
 streams=[("Labour market testing", "Before nominating, most employers must advertise the role in Australia in line with the Department's rules and keep evidence of the results.", ""),
          ("Skilling Australia Fund levy", "Employers pay a training levy for each nomination. The amount depends on your business turnover and the length of the visa.", ""),
          ("Market salary", "You must pay at least what an Australian would earn in the same role and location, and at least the relevant income threshold.", ""),
          ("Sponsor obligations", "Keep records, pay the nominated salary, tell the Department about certain changes within the time allowed, cooperate with monitoring, and never recover sponsorship costs from the worker.", "")],
 reqs=["A lawfully operating business (in Australia, or overseas in limited cases)", "No adverse information that would prevent approval", "A genuine need for the position"],
 steps=["Free call to discuss the role and visa options", "Recruitment and labour market testing", "Sponsorship application", "Nomination", "Visa application", "Ongoing compliance support"],
 pathway="Many employers go on to nominate their sponsored staff for permanent residence through the 186.",
 faqs=[("Can the worker pay the sponsorship costs?", "No. It is unlawful to ask a worker to pay or repay certain sponsorship costs, including the Skilling Australia Fund levy."),
       ("How long does it take?", "It depends on the visa stream, the occupation and current processing times. We give you a realistic timeline after reviewing your situation.")],
 related=["482-skills-in-demand", "186-employer-nomination", "494-employer-sponsored-regional", "labour-agreements"])

visa(slug="494-employer-sponsored-regional", code="494", name="Skilled Employer Sponsored Regional (Provisional)", group="regional", kind="Provisional, 5 years",
 short="A five-year regional work visa, sponsored by a regional employer, with a path to permanent residence.",
 intro="The 494 visa lets employers in designated regional areas sponsor skilled workers for up to five years. Holders must live and work in regional Australia, and after three years can apply for permanent residence through the 191 visa. Regional Australia generally means everywhere except the metropolitan areas of Sydney, Melbourne and Brisbane.",
 who=["Skilled workers with a job offer from an employer in a designated regional area"],
 features=["Five-year visa", "Extra occupations available compared with city-based visas", "Access to Medicare", "Pathway to the 191 after three years"],
 streams=[("Employer Sponsored stream", "The employer nominates an eligible occupation and shows the position is genuine and needed for at least five years.", ""),
          ("Labour Agreement stream", "For workers nominated by an employer with a labour agreement.", "")],
 reqs=["Under 45, unless exempt", "A positive skills assessment", "At least three years of relevant full-time experience", "Competent English", "Health and character requirements"],
 steps=["Employer nomination", "Visa application", "Live and work in regional Australia for three years", "Apply for the 191"],
 pathway="Apply for the Permanent Residence (Skilled Regional) visa, subclass 191, after holding the 494 for three years and meeting the income and regional living conditions.",
 faqs=[("Which areas count as regional?", "The Department publishes regional postcodes in categories. Most of Australia, including Perth, Adelaide, the Gold Coast and Canberra, falls in a regional category.")],
 related=["191-skilled-regional", "491-skilled-work-regional", "regional-areas", "dama"])

visa(slug="189-skilled-independent", code="189", name="Skilled Independent visa", group="skilled", kind="Permanent",
 short="Permanent residence for invited skilled workers without a sponsor.",
 intro="The 189 is a points-tested permanent visa for skilled workers who are not sponsored by an employer, state or family member. You lodge an Expression of Interest (EOI) in SkillSelect and must be invited before you can apply.",
 who=["Skilled workers in an occupation on the Medium and Long-term Strategic Skills List", "People with high points scores"],
 features=["Permanent residence", "Live and work anywhere in Australia", "Include your family", "No employer or state nomination needed"],
 streams=[("Points-tested stream", "The main stream for skilled workers.", ""), ("New Zealand stream", "For eligible New Zealand citizens living in Australia.", "")],
 reqs=["An invitation through SkillSelect", "Under 45 at invitation", "An occupation on the relevant list and a positive skills assessment", "At least competent English", "A score at or above the pass mark (currently 65), although invitations often go to higher scores", "Health and character requirements"],
 steps=["Skills assessment and English test", "Lodge an EOI in SkillSelect", "Receive an invitation", "Lodge the visa within 60 days"],
 pathway="As a permanent resident you can later apply for citizenship.",
 faqs=[("How many points do I need?", "The pass mark is 65, but invitation rounds are competitive and often go to people with higher scores. Try our points calculator for an estimate.")],
 related=["points-calculator", "190-skilled-nominated", "skillselect", "skills-assessment"])

visa(slug="190-skilled-nominated", code="190", name="Skilled Nominated visa", group="skilled", kind="Permanent",
 short="Permanent residence for skilled workers nominated by an Australian state or territory.",
 intro="The 190 is a points-tested permanent visa for skilled workers nominated by a state or territory government. Each state and territory has its own occupation lists, criteria and application windows, and many expect you to live and work there after arrival.",
 who=["Skilled workers whose occupation is in demand in a particular state or territory"],
 features=["Permanent residence", "Five extra points for state nomination", "Include your family"],
 streams=[], reqs=["State or territory nomination and an invitation", "Under 45 at invitation", "Occupation on the relevant list, and a positive skills assessment", "At least competent English", "At least 65 points including the nomination points"],
 steps=["Skills assessment and English test", "EOI in SkillSelect and a state application where required", "Nomination and invitation", "Visa application"],
 pathway="Citizenship once the residence requirement is met.",
 faqs=[("Do I have to live in the nominating state?", "Most states require a commitment to live and work there, usually for at least two years. It is important to honour that commitment.")],
 related=["state-nomination", "189-skilled-independent", "points-calculator"])

visa(slug="491-skilled-work-regional", code="491", name="Skilled Work Regional (Provisional) visa", group="skilled", kind="Provisional, 5 years",
 short="A five-year regional visa for skilled workers nominated by a state, or sponsored by a relative in a regional area.",
 intro="The 491 is a points-tested provisional visa for skilled workers who will live and work in regional Australia. You need a nomination from a state or territory, or sponsorship from an eligible relative living in a designated regional area. After three years you may apply for the 191 permanent visa.",
 who=["Skilled workers willing to live in regional Australia"],
 features=["Five-year visa", "15 extra points for nomination or family sponsorship", "More occupations available than the 189 or 190", "Pathway to permanent residence"],
 streams=[], reqs=["State nomination or eligible family sponsorship", "Under 45 at invitation", "Occupation on the relevant list and a positive skills assessment", "At least competent English", "At least 65 points"],
 steps=["Skills assessment and English test", "EOI and nomination", "Invitation and visa application", "Three years living and working regionally", "Apply for the 191"],
 pathway="Apply for the 191 after holding the 491 for three years and meeting the regional living, working and income conditions.",
 faqs=[("Can I move between regional areas?", "Yes, you can live and work in any designated regional area, but should also meet any commitment made to the nominating state.")],
 related=["191-skilled-regional", "state-nomination", "regional-areas", "points-calculator"])

visa(slug="191-skilled-regional", code="191", name="Permanent Residence (Skilled Regional) visa", group="regional", kind="Permanent",
 short="Permanent residence for 494 and 491 holders who have lived and worked in regional Australia.",
 intro="The 191 is the permanent residence step for people who held a 494 or 491 visa and complied with its conditions. There is no new nomination or points test.",
 who=["494 and 491 visa holders"],
 features=["Permanent residence", "No points test, skills assessment or age limit at this stage", "Include eligible family members"],
 streams=[], reqs=["Held a 494 or 491 for at least three years", "Complied with the visa conditions, including living and working in a designated regional area", "Met the taxable income requirement for at least three years", "Health and character requirements"],
 steps=["Gather your tax records and evidence of regional living", "Lodge the 191 application"],
 pathway="Citizenship once you meet the residence requirement.", faqs=[], related=["494-employer-sponsored-regional", "491-skilled-work-regional"])

visa(slug="485-temporary-graduate", code="485", name="Temporary Graduate visa", group="study", kind="Temporary",
 short="Work rights in Australia for international students who recently graduated.",
 intro="The 485 lets recent international graduates of Australian institutions stay and work to gain experience. How long you can stay depends on your qualification and, for some holders, on studying and living in regional Australia.",
 who=["International students who recently completed eligible study in Australia", "Graduates who held a student visa in the last six months"],
 features=["Work full time for any employer", "Include family members", "Gain Australian work experience, which can earn points for skilled visas"],
 streams=[("Post-Vocational Education Work stream", "For graduates of eligible vocational qualifications (diploma, trade or associate degree) linked to an occupation on the relevant list.", ""),
          ("Post-Higher Education Work stream", "For graduates of eligible bachelor, master or doctoral degrees.", ""),
          ("Second Post-Higher Education Work stream", "An extra period for holders who lived and studied in regional Australia.", "")],
 reqs=["Generally aged 35 or under (some exceptions apply)", "Completed at least two years of study in Australia (the Australian study requirement)", "English at the required level", "Health insurance, health and character requirements"],
 steps=["Finish your course", "Book your English test and get police checks", "Lodge within six months of completion"],
 pathway="Many graduates go on to a Skills in Demand visa with an employer, or a skilled visa such as the 189, 190 or 491.",
 faqs=[("Can I apply from outside Australia?", "In most cases you must apply in Australia, but some exceptions exist. Check before you leave.")],
 related=["500-student", "482-skills-in-demand", "points-calculator"])

visa(slug="400-short-stay-specialist", code="400", name="Temporary Work (Short Stay Specialist)", group="short", kind="Temporary, usually up to 3 months",
 short="For short-term, highly specialised, non-ongoing work in Australia.",
 intro="The 400 is for people with specialist skills, knowledge or experience who need to come to Australia for short, non-ongoing work, such as installing equipment, fixing machinery or advising on a project. It is usually granted for up to three months, and up to six months in some cases.",
 who=["Specialists invited or supported by an Australian organisation", "Technicians, consultants and experts on short projects"],
 features=["Fast processing compared with longer visas", "No English test or training levy", "Family members can come but can't work"],
 streams=[], reqs=["Specialist skills that can't readily be found in Australia", "Short-term, non-ongoing work", "Enough money to support your stay", "Health and character requirements"], steps=[],
 pathway="The 400 is not a pathway visa. For longer roles, the 482 is usually more suitable.",
 faqs=[("Can I use the 400 for a permanent role?", "No. The work must be short-term and non-ongoing.")],
 related=["407-training", "408-temporary-activity", "482-skills-in-demand"])

visa(slug="407-training", code="407", name="Training visa", group="short", kind="Temporary, up to 2 years",
 short="For workplace-based training or professional development with an approved sponsor.",
 intro="The 407 allows people to come to Australia for occupational training to improve their skills, meet registration requirements, or take part in a professional development program. A sponsor, often an employer or government agency, must nominate the training.",
 who=["Overseas workers needing structured workplace training", "Professionals completing registration requirements", "Participants in professional development programs"],
 features=["Stay for up to two years", "Include family members"],
 streams=[], reqs=["A sponsor and an approved nomination", "A structured training plan (for most types)", "Functional English for most applicants", "Health insurance, health and character requirements"], steps=[],
 pathway="The 407 is for training, not ongoing work. Training rules changed in March 2026, so we check the current requirements for each plan.",
 faqs=[], related=["400-short-stay-specialist", "482-skills-in-demand"])

visa(slug="408-temporary-activity", code="408", name="Temporary Activity visa", group="short", kind="Temporary",
 short="For specific short-term activities such as events, sport, research, entertainment or religious work.",
 intro="The 408 covers a range of specific temporary activities, including taking part in events, entertainment, sport, research, religious work, special programs and government-endorsed events. A Workplace Justice stream also lets workers who have experienced workplace exploitation stay while their claims are dealt with.",
 who=["Performers, athletes, researchers, religious workers and event participants", "Workers pursuing a workplace exploitation claim (Workplace Justice stream)"],
 features=["Length of stay depends on the activity", "Some streams allow family members"],
 streams=[], reqs=["Sponsorship or support for the activity, depending on the stream", "Health insurance, health and character requirements"], steps=[],
 pathway="Not a pathway visa in itself.", faqs=[], related=["400-short-stay-specialist", "600-visitor"])

visa(slug="858-national-innovation", code="858", name="National Innovation visa", group="talent", kind="Permanent",
 short="Permanent residence for people with an internationally recognised record of exceptional achievement.",
 intro="The National Innovation visa (NIV) replaced the Global Talent visa on 7 December 2024. It is a permanent visa for exceptionally talented professionals, researchers, entrepreneurs, investors and athletes who will contribute to Australia's prosperity. It is invitation-only and very competitive.",
 who=["Leaders in their field with international recognition", "Founders and investors with significant achievements", "Elite athletes and creatives"],
 features=["Permanent residence straight away", "No age limit", "No employer sponsorship needed", "Include your family"],
 streams=[], reqs=["An Expression of Interest and an invitation", "An internationally recognised record of exceptional and outstanding achievement", "Still prominent in your field", "Likely to be an asset to Australia and able to establish yourself", "A nominator with a national reputation in the same field (Australian citizen, permanent resident, eligible New Zealander or Australian organisation)"], steps=[],
 pathway="Citizenship after meeting the residence requirement.",
 faqs=[("Do I need a high salary?", "There is no set salary requirement, but evidence such as high earnings, awards, publications, patents or business success helps show exceptional achievement.")],
 related=["business-visas", "189-skilled-independent"])

visa(slug="business-visas", code="188 / 888", name="Business and investor visas", group="talent", kind="Provisional and permanent",
 short="Options for business owners, investors and entrepreneurs, including transition for current holders.",
 intro="The Business Innovation and Investment Program (subclass 188) closed to new applications in 2024. People who already hold a 188 can still apply for permanent residence through the 888 when they meet its requirements. For new applicants with strong business or investment backgrounds, the National Innovation visa is now the main option.",
 who=["Current 188 holders moving to the 888", "Business owners and investors exploring the National Innovation visa"],
 features=["888 is a permanent visa", "State or territory nomination is required for most 888 streams"],
 streams=[], reqs=["For the 888: meet the business, investment or entrepreneur requirements of your 188 stream, and hold state nomination"], steps=[],
 pathway="888 holders can later apply for citizenship.", faqs=[], related=["858-national-innovation"])

visa(slug="partner-820-801", code="820 / 801", name="Partner visa (in Australia)", group="family", kind="Temporary then permanent",
 short="For partners of Australian citizens, permanent residents and eligible New Zealanders who apply in Australia.",
 intro="The onshore partner visa has two stages that you apply for together. You first receive the temporary 820 visa, then the permanent 801 is usually assessed about two years after you lodged. Married and de facto couples, including same-sex couples, can apply.",
 who=["Married or de facto partners in Australia", "Couples in a genuine and continuing relationship"],
 features=["Work and study while you wait", "Medicare access", "Permanent residence at the second stage"],
 streams=[], reqs=["A sponsoring partner who is an Australian citizen, permanent resident or eligible New Zealand citizen", "A genuine and continuing relationship, shown through financial, household, social and commitment evidence", "Usually 12 months of de facto relationship, unless registered or another exception applies", "Health and character requirements"],
 steps=["Gather relationship evidence", "Lodge the combined 820/801 application", "Receive the 820 (and a bridging visa while waiting)", "Provide updated evidence for the 801 stage"],
 pathway="The 801 gives permanent residence, and then a path to citizenship.",
 faqs=[("What if the relationship ends?", "In some situations, such as family violence or the death of the sponsor, you may still be able to get the permanent visa. Get advice early.")],
 related=["partner-309-100", "prospective-marriage-300", "family-visas"])

visa(slug="partner-309-100", code="309 / 100", name="Partner visa (outside Australia)", group="family", kind="Temporary then permanent",
 short="For partners of Australians who apply from outside Australia.",
 intro="The offshore partner visa works like the onshore version but you apply from outside Australia. The provisional 309 lets you travel to and live in Australia, and the permanent 100 is usually assessed about two years after you lodged.",
 who=["Married or de facto partners living outside Australia"],
 features=["Travel to Australia once the 309 is granted", "Work and study rights", "Permanent residence at the second stage"],
 streams=[], reqs=["An eligible sponsoring partner", "A genuine and continuing relationship", "Be outside Australia when you apply and when the 309 is decided", "Health and character requirements"], steps=[],
 pathway="Permanent residence through the 100, then citizenship.", faqs=[], related=["partner-820-801", "prospective-marriage-300"])

visa(slug="prospective-marriage-300", code="300", name="Prospective Marriage visa", group="family", kind="Temporary, 9 to 15 months",
 short="For people engaged to an Australian who want to come to Australia to marry.",
 intro="The 300 visa lets you come to Australia to marry your Australian fiancé(e). After the wedding you apply for the onshore partner visa.",
 who=["Engaged couples where one partner is an Australian citizen, permanent resident or eligible New Zealander"],
 features=["Travel to Australia, work and study", "Marry within the visa period"],
 streams=[], reqs=["Be outside Australia when you apply", "Have met your partner in person as adults", "Intend to marry within the visa period", "Health and character requirements"], steps=[],
 pathway="After marrying, apply for the 820/801 partner visa.", faqs=[], related=["partner-820-801"])

visa(slug="family-visas", code="Family", name="Parent, child and other family visas", group="family", kind="Temporary and permanent",
 short="Visas for parents, children and other relatives of Australian citizens and permanent residents.",
 intro="Australia offers several family visas. Parent visas come in contributory (faster, higher cost) and non-contributory (low cost, very long queues) options, plus the temporary Sponsored Parent visa. Child visas let children join a parent in Australia.",
 who=["Parents of settled Australian citizens or permanent residents", "Dependent and adopted children", "Some other relatives in limited situations"],
 features=["Permanent and temporary options", "Contributory parent visas have much shorter queues"],
 streams=[("Parent visas (103, 143, 173, 804, 864, 884)", "Most need the balance of family test: at least half of your children live in Australia permanently.", ""),
          ("Sponsored Parent (Temporary) visa (870)", "Lets parents visit for three or five years at a time, up to ten years in total.", ""),
          ("Child visas (101, 802, 445)", "For dependent children of Australian citizens, permanent residents and eligible New Zealanders.", "")],
 reqs=["An eligible sponsor", "Health and character requirements", "Assurance of support for some parent visas"], steps=[],
 pathway="Permanent family visas lead to citizenship.", faqs=[], related=["partner-820-801", "600-visitor"])

visa(slug="500-student", code="500", name="Student visa", group="study", kind="Temporary, length of course",
 short="For full-time study at an Australian school, college or university.",
 intro="The 500 lets you study full time in a registered course in Australia. You can work limited hours during study periods and unlimited hours during scheduled breaks, and bring eligible family members.",
 who=["International students accepted into a registered course"],
 features=["Stay for the length of your course", "Work up to 48 hours a fortnight during study periods", "Bring family members"],
 streams=[], reqs=["A Confirmation of Enrolment (CoE)", "Meet the Genuine Student requirement", "Enough money for fees, travel and living costs", "English at the required level", "Overseas Student Health Cover", "Health and character requirements"], steps=[],
 pathway="After graduating, many students apply for the 485 Temporary Graduate visa.",
 faqs=[("Can you help me find a course?", "We focus on employment and skilled migration. We can explain how a course might fit a longer-term visa plan."),
       ("Can you help me find a job while studying?", "Our job board is open to everyone with the right to work in Australia.")],
 related=["485-temporary-graduate", "600-visitor"])

visa(slug="600-visitor", code="600", name="Visitor visa", group="visit", kind="Temporary, up to 3, 6 or 12 months",
 short="For holidays, visiting family and friends, or business visitor activities.",
 intro="The 600 visitor visa lets you come to Australia for tourism, to see family or friends, or for business visitor activities such as meetings and conferences. You cannot work. Some passport holders can use the ETA (601) or eVisitor (651) instead.",
 who=["Tourists", "Family visitors", "Business visitors attending meetings or conferences"],
 features=["Single or multiple entry", "Stay for up to 3, 6 or 12 months per visit"],
 streams=[("Tourist stream", "For holidays and visiting family or friends.", ""), ("Business Visitor stream", "For short business visits; no work allowed.", ""), ("Sponsored Family stream", "For visitors sponsored by a family member in Australia.", ""), ("Frequent Traveller stream", "For eligible passport holders, valid for up to ten years.", "")],
 reqs=["A genuine intention to visit temporarily", "Enough money for your stay", "Health and character requirements"], steps=[],
 pathway="The visitor visa is not a work visa. From 2026, new rules limit applying for some other visas while in Australia on a visitor visa, so plan ahead.",
 faqs=[("Can I look for a job on a visitor visa?", "You can attend interviews, but you can't work. Talk to us about the right work visa before you travel.")],
 related=["working-holiday", "partner-309-100"])

visa(slug="working-holiday", code="417 / 462", name="Working Holiday and Work and Holiday visas", group="visit", kind="Temporary, 12 months (extendable)",
 short="For young people from eligible countries to holiday and work in Australia.",
 intro="These visas let young adults from partner countries holiday in Australia and work to fund their trip. The 417 and 462 cover different countries. Doing specified work, such as farm work in regional areas, can allow a second and third year.",
 who=["People aged 18 to 30 (18 to 35 for some countries) from eligible countries"],
 features=["Stay up to 12 months, with possible second and third years", "Work in most jobs, generally up to six months with each employer", "Study for up to four months"],
 streams=[], reqs=["Passport from an eligible country", "Age requirement", "No dependent children with you", "Enough money to support yourself", "For the 462: education and English requirements, and in some cases government support"], steps=[],
 pathway="Some working holiday makers are later sponsored by an employer on a 482 or 494.",
 faqs=[("Can your job board help me find work?", "Yes. Our jobs are open to anyone with the right to work in Australia, including working holiday visa holders, where the role allows.")],
 related=["600-visitor", "482-skills-in-demand"])

visa(slug="pacific-engagement", code="192", name="Pacific Engagement visa", group="talent", kind="Permanent",
 short="A ballot-based permanent visa for citizens of participating Pacific countries and Timor-Leste.",
 intro="The Pacific Engagement visa gives up to 3,000 places each year to citizens of participating Pacific countries and Timor-Leste. People register for a ballot, and those selected can apply if they have a formal job offer in Australia.",
 who=["Citizens of participating Pacific countries and Timor-Leste aged 18 to 45"],
 features=["Permanent residence", "Include your partner and dependent children"],
 streams=[], reqs=["Selected in the ballot", "A formal offer of ongoing work in Australia", "Basic English", "Health and character requirements"], steps=[],
 pathway="Citizenship once eligible. Our recruiters may help selected applicants find a job offer.", faqs=[], related=["482-skills-in-demand"])

visa(slug="resident-return", code="155 / 157", name="Resident Return visas", group="residence", kind="Travel facility",
 short="For permanent residents who want to keep the right to re-enter Australia.",
 intro="A permanent visa's travel facility usually lasts five years. After that, permanent residents who travel need a Resident Return visa to come back as a permanent resident. Former permanent residents and some former citizens can also apply.",
 who=["Permanent residents whose travel facility has expired or is about to", "Former permanent residents with ties to Australia"],
 features=["155: travel for up to five years", "157: travel for up to three months, for people with substantial ties but less time in Australia"],
 streams=[], reqs=["Two years in Australia as a permanent resident in the last five years, or substantial ties to Australia", "Character requirements"], steps=[],
 pathway="Consider citizenship once eligible, since citizens don't need travel facilities.", faqs=[], related=["citizenship"])

visa(slug="citizenship", code="Citizenship", name="Australian citizenship", group="residence", kind="Citizenship",
 short="Becoming an Australian citizen by conferral.",
 intro="Most permanent residents can apply for citizenship once they meet the residence requirement. Citizenship gives you the right to vote, an Australian passport, and freedom from visa travel limits.",
 who=["Permanent residents who meet the residence requirement"],
 features=["Australian passport", "Vote in elections", "Unlimited travel to and from Australia"],
 streams=[], reqs=["Four years of lawful residence in Australia, including the last 12 months as a permanent resident", "No more than one year away in total over those four years, and no more than 90 days in the last year", "Pass the citizenship test (for most applicants aged 18 to 59)", "Good character"], steps=["Check your residence dates", "Apply online", "Sit the citizenship test", "Attend a citizenship ceremony"],
 pathway="", faqs=[], related=["resident-return"])

visa(slug="refusals-and-appeals", code="Reviews", name="Visa refusals, cancellations and appeals", group="residence", kind="Review and appeal",
 short="What to do after a refusal or cancellation, including review at the Administrative Review Tribunal.",
 intro="A visa refusal or cancellation is stressful, and strict deadlines apply. Many decisions can be reviewed by the Administrative Review Tribunal (ART), which replaced the Administrative Appeals Tribunal on 14 October 2024. Get advice as soon as you receive a decision.",
 who=["People whose visa application was refused", "People who received a notice of intention to cancel, or a cancellation", "Sponsors whose sponsorship or nomination was refused"],
 features=["Review of the decision on its merits at the ART, where available", "Possible judicial review or ministerial intervention in limited cases"],
 streams=[], reqs=["Apply within the strict time limit shown in your decision letter", "Pay the review application fee where required"], steps=["Read your decision letter and note the deadline", "Contact us straight away", "We assess the reasons and your options", "We prepare submissions and evidence"],
 pathway="", faqs=[("How long do I have to apply for review?", "It depends on the decision and whether you are in Australia. Some deadlines are as short as seven days, so act immediately.")],
 related=["consulting"])

visa(slug="labour-agreements", code="Agreements", name="Labour agreements", group="regional", kind="Guide for employers",
 short="Company, industry, project and regional agreements for employers who need more than standard visas allow.",
 intro="A labour agreement is a formal arrangement between an employer and the Australian Government. It lets the employer sponsor workers in occupations, or on terms, that standard visas don't allow. Agreements usually last five years.",
 who=["Employers with ongoing skills shortages not met by standard visas", "Employers in industries with an industry labour agreement"],
 features=["Access to more occupations", "Possible concessions on age, English and salary", "Workers can use the 482, 494 and 186"],
 streams=[("Company-specific agreements", "Negotiated for one business when no other agreement fits.", ""),
          ("Industry labour agreements", "Set terms for sectors such as aged care, meat processing, dairy, fishing, pork, restaurants, horticulture and others.", ""),
          ("Project agreements", "For large infrastructure or resources projects.", ""),
          ("Designated Area Migration Agreements (DAMA)", "Agreements for specific regions, accessed through a local representative body.", "dama")],
 reqs=["Evidence of labour market testing and genuine efforts to hire Australians", "Commitment to training Australians", "Market salary and conditions"], steps=[],
 pathway="", faqs=[], related=["dama", "482-labour-agreement", "employer-sponsorship"])

visa(slug="dama", code="DAMA", name="Designated Area Migration Agreements", group="regional", kind="Guide for employers",
 short="Region-based labour agreements that give local employers more occupations and concessions.",
 intro="A DAMA is a labour agreement between the Australian Government and a regional representative body. Employers in the region can apply for an agreement under the DAMA to sponsor workers in a wider range of occupations, sometimes including semi-skilled roles, with possible concessions on age, English and salary. DAMAs operate in parts of South Australia, the Northern Territory, Western Australia, Queensland, New South Wales and Victoria.",
 who=["Businesses in a DAMA region that can't fill roles locally"],
 features=["Larger occupation lists, including some semi-skilled roles", "Concessions that vary by occupation", "Pathways to permanent residence through the 186 or 191"],
 streams=[], reqs=["A business operating in the designated area", "Endorsement from the region's designated representative", "Labour market testing and market salary"],
 steps=["Check the occupation is on the DAMA list", "Get endorsement from the designated area representative", "Apply for the labour agreement", "Nominate workers and lodge visas"],
 pathway="", faqs=[], related=["labour-agreements", "regional-areas", "494-employer-sponsored-regional"])

VISA_BY_SLUG = {v["slug"]: v for v in V}
