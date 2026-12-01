"""Handshake 'top applicant' jobs (Nov 2026). File N.pdf = job #N in JOBS.
Template from professional resumes/build_ai_resume.py; bullet blocks from
claude resumes/build_claude_resumes.py (all claims verified against his code)."""
import sys
from pipeline.config import output_dir
from pipeline.resume import technical as B
from pipeline.variants import remote_tech as C
BATCH = "handshake_nov"

S = C.S
CV = B.VARIANTS["Vihaan_Sheth_Professional_Convoso.pdf"]
CR = B.VARIANTS["Vihaan_Sheth_Professional_Criteria.pdf"]

TUTOR = ("Texas A&amp;M University (Peer Tutoring)", "College Station, TX", "Peer Tutor",
         "2023 - 2025",
         [("Explaining the Why", "Walked classmates through calculus, chemistry, biology and "
           "physics problems step by step, found where their reasoning broke down, and explained "
           "the fix in plain terms.")])
WALMART = C.WALMART

# category -> (systems_title, systems, exp, skills, post_exp)
CAT = {
    "sales": ("PROSPECTING &amp; PIPELINE", CR["systems"], CV["exp"], CR["skills_lines"], None),
    "ops": ("TOOLS &amp; PROCESSES I BUILT", [S["pipeline"], S["demo"], S["docs"], S["verify"]],
            C.EXP_OPS,
            [("Operations", "process documentation, data entry and accuracy checks, scheduling and "
              "follow-up, vendor and client communication, tracking work in spreadsheets and CRMs."),
             ("Tools", "Excel and Google Sheets, Google Workspace, Microsoft Office, CRM tracking, "
              "Python and AI tools (Claude) to automate repetitive work.")],
            [WALMART]),
    "data": ("DATA PROJECTS", [S["pipeline"], S["demo"], S["verify"], S["docs"]], C.EXP_OPS,
             [("Data", "Python (pandas, requests, BeautifulSoup, openpyxl), Excel and Google Sheets, "
               "data cleaning, deduplication and fuzzy matching, cross-source reconciliation, funnel "
               "reporting, REST APIs."),
              ("Other", "finance coursework at Texas A&amp;M; clear written summaries of results; "
               "Claude and AI tools for analysis.")],
             None),
    "ai": ("AI &amp; CODING PROJECTS", [S["verify"], S["agents"], S["pipeline"], S["docs"]],
           C.EXP_AI,
           [("AI Evaluation", "comparing and ranking LLM responses, fact-checking, spotting "
             "hallucinations and instruction-following errors, rubric-based scoring, prompt writing, "
             "clear written rationales."),
            ("Technical", "Python, JavaScript, HTML/CSS, REST APIs; Claude API and Claude Code, "
             "Gemini, Groq; university coursework in calculus, chemistry, biology, physics and "
             "finance.")],
           [TUTOR]),
    "support": ("TECHNICAL PROJECTS", C.SUPPORT_SYS, C.EXP_SUPPORT,
                [("Support", "troubleshooting, explaining technical issues in plain language, "
                  "documenting fixes, ticket-style follow-up, phone, email and in-person service."),
                 ("Technical", "macOS and Windows, Google Workspace, Microsoft Office, DNS and email "
                  "setup (SPF/DKIM/DMARC), Python, HTML/CSS, basic networking; quick to learn "
                  "ticketing tools.")],
                [WALMART]),
}


def job(cat, summary, skills=None, systems=None, exp=None):
    title, sysd, expd, sk, post = CAT[cat]
    return dict(summary=summary, systems_title=title, systems=systems or sysd,
                exp=exp or expd, skills=skills or sk, post_exp=post)


JOBS = {
 1: job("sales",  # Onclusive - Business Development Representative (US Market), remote, $66K
    "Self-starting outbound seller who builds pipeline from zero and takes rejection in stride. In "
    "2026 I started my own business with no leads, brand or budget, built every target list myself, "
    "and ran cold calls, cold email and follow-up cadences to book discovery calls and close paying "
    "clients. I track conversion between every stage, test messaging against real reply data, and "
    "keep my pipeline clean - ready to book qualified meetings for a PR and media intelligence team."),
 2: job("sales",  # Swiftly - Business Development Representative (transit data), remote, 0-3 yrs
    "Self-motivated learner who builds pipeline from zero. In 2026 I started my own business with "
    "no leads, brand or budget, researched and built every target list myself, and ran cold calls, "
    "cold email and follow-up cadences to book discovery calls and close paying clients. I like "
    "data-driven products that make public systems work better - eager to learn the transit space "
    "and open doors with agencies for Swiftly's team."),
 3: job("sales",  # Site Ascend - Demand Generation Representative, Outbound Sales, remote
    "Phone-first outbound seller who opens conversations with people who weren't expecting the call "
    "and keeps moving after a no. In 2026 I started my own business with no leads or brand, researched "
    "decision-makers myself, made 200+ cold calls, and turned conversations into booked discovery "
    "calls and paying clients. I track every touch and outcome, follow up until people show up, and "
    "want to set executive meetings and fill events for Site Ascend's clients."),
 4: job("support",  # TheGuarantors - Customer Success Analyst (renters/landlords/brokers), remote
    "Customer-focused problem solver who explains things clearly and keeps every case moving. I run "
    "my own small business where I handle every client conversation by phone, email and in person, "
    "work through issues until they're resolved, and track every request and follow-up so nothing "
    "slips. I also helped my family's property management business with tenant questions and "
    "paperwork, so I know the renter and landlord side - and I'm strong with numbers and spreadsheets.",
    systems=[S["pipeline"], S["email_support"], S["docs"], S["verify"]],
    exp=dict(C.EXP_SUPPORT, vs=[C.EXP_SUPPORT["vs"][1], C.EXP_SUPPORT["vs"][0]])),
 5: job("sales",  # ProcessUnity - Business Development Representative (third-party risk SaaS), remote
    "Growth-minded outbound seller who builds pipeline from scratch and follows up fast. In 2026 I "
    "started my own business with no leads or brand, researched accounts and decision-makers myself, "
    "and ran cold calls, cold email and follow-up cadences that booked discovery calls and closed "
    "paying clients. I work inbound replies quickly, keep the CRM clean, and want to open doors with "
    "risk and compliance leaders for ProcessUnity's sales team."),
 6: job("ai",  # Welocalize - English AI Maps Trainer, remote US, part-time
    "Detail-oriented evaluator who uses Google Maps and AI tools every day. I built a data pipeline "
    "that pulled and checked 3,000+ business listings from Google Maps data - names, addresses, "
    "categories and duplicates - so I notice when a map result is wrong, cluttered or poorly framed. "
    "I write clear, rubric-based judgments, follow detailed guidelines, and work carefully on my own "
    "schedule."),
 7: job("ai",  # Sovi.AI - Research for AI & Algorithms Intern (paid, remote), students welcome
    "Student and hands-on AI builder curious about how people learn with AI. I'm finishing an "
    "associate's in business online, took calculus, chemistry, biology, physics and finance at Texas "
    "A&M, and tutored classmates in all four sciences - so I know where students get stuck. I build "
    "Python and LLM tools almost daily and like turning messy user feedback into clear patterns a "
    "product team can act on."),
 8: job("data",  # Verb AI - Part-Time Fraud Analyst ($25/hr, 15 hrs/wk, students welcome)
    "Detail-obsessed student who is careful with sensitive data and good at spotting what doesn't add "
    "up. I built a pipeline that checked 3,000+ business records across sources - catching fake "
    "names, mismatched emails and duplicate entries before they caused problems - and a bot filter "
    "that separated real visitors from fake traffic. I took finance coursework at Texas A&M and want "
    "real responsibility on a small, fast-moving fraud team.",
    skills=[("Fraud &amp; Review", "pattern spotting, anomaly and duplicate detection, cross-checking "
             "records against sources, bot vs. human traffic signals, clear written case notes, "
             "confidentiality with sensitive data."),
            ("Tools", "Excel and Google Sheets, Python (pandas), Claude and AI tools for "
             "review; finance coursework at Texas A&amp;M.")]),
 9: job("data",  # Fortress Information Security - FastLane Associate, Data Quality Analyst (0-1 yr)
    "Early-career data quality analyst who has already built and cleaned real datasets. I wrote a "
    "Python pipeline that pulled 3,000+ business records from multiple sources, then deduplicated, "
    "validated and reconciled them with fuzzy matching and ground-truth checks, and documented every "
    "step so the process could scale. Curious about cybersecurity and supply-chain risk, and happy "
    "doing careful, repeatable data work."),
 10: job("ops",  # Independence Pet Group - Payroll Support Specialist (0-2 yrs payroll/admin/CS)
    "Accurate, organized and calm with numbers and people. I took finance coursework at Texas A&M and "
    "I'm finishing an associate's in business administration, I handled cash and payments accurately "
    "at Walmart, and I run my own small business where I track every invoice, payment and record "
    "myself. I answer questions clearly by phone and email and keep sensitive information "
    "confidential - a good fit for payroll support.",
    skills=[("Payroll &amp; Admin", "data entry and accuracy checks, reconciling records, answering "
             "employee questions by phone and email, documentation, confidentiality, deadlines."),
            ("Tools", "Excel and Google Sheets (lookups, filters, pivot tables), Microsoft Office, "
             "Google Workspace; quick to learn payroll systems like ADP or Paylocity.")]),
 11: job("sales",  # Tribute Technology - Business Development Representative (no sales exp needed)
    "Tenacious, empathetic outbound seller who learns fast. In 2026 I started my own business with no "
    "leads or brand, built every target list myself, and ran cold calls, cold email and in-person "
    "visits that booked discovery calls and closed paying clients. I'm used to calling owners of "
    "small local businesses, handling rejection, and following up until it turns into a meeting - "
    "ready to help funeral homes see what Tribute can do for families."),
 12: job("ops",  # Consumer Direct - Payroll Coordinator (0-1 yr payroll), remote
    "Detail-oriented and dependable with numbers and deadlines. I took finance coursework at Texas A&M, "
    "I'm finishing an associate's in business administration, and I run my own small business where I "
    "track every invoice, payment and record myself. At Walmart I handled cash and card payments "
    "accurately at a busy register. I keep information confidential and work carefully through "
    "repetitive data work without losing accuracy.",
    skills=[("Payroll &amp; Admin", "data entry and accuracy checks, timesheet and record "
             "reconciliation, answering questions by phone and email, documentation, confidentiality."),
            ("Tools", "Excel and Google Sheets, Microsoft Office, Google Workspace; quick to learn "
             "payroll and HR systems.")]),
 13: job("data",  # Agard Group - Remote Data Quality Associate, Entry Level (contract)
    "Careful, independent worker who likes clean data. I built a pipeline that collected 3,000+ "
    "business records, then reviewed, corrected and deduplicated them against project rules so every "
    "row was accurate and consistently formatted. I follow detailed guidelines, check my own work "
    "before submitting, and stay focused on repetitive review tasks."),
 14: job("sales",  # 1-800Accountant - Entry-Level Sales (part-time, $20/hr)
    "Coachable, curious seller who likes two-way conversations with small-business owners. I run my "
    "own small business, so I've talked with 1,500+ owners about their goals, made 200+ cold calls, "
    "and closed paying clients - and I took finance and business coursework, so I understand why "
    "owners need help with books and taxes. Ready to learn the playbook and handle sensitive "
    "information carefully."),
 15: job("ops",  # Morgan 6 - Administrative Intern (enrolled business admin students)
    "Organized business administration student who keeps work moving. I'm finishing an associate's in "
    "business administration online and took finance coursework at Texas A&M. I run my own small "
    "business, so I manage my own calendar, documents, spreadsheets and follow-ups, and I write "
    "clear, professional emails. Looking for hands-on admin experience in government contracting."),
 16: job("ai",  # Handshake AI - Everyday Tasks Video Contributor ($15/hr, flexible)
    "Reliable, detail-oriented contributor who follows written guidelines closely. I build AI tools "
    "almost every day, so I understand why clean, well-framed training data matters, and I'm "
    "comfortable filming and uploading short task videos exactly as instructed on my own schedule."),
 17: job("support",  # Penn Mutual - Support Technician I (0-2 yrs IT support or customer service)
    "Patient troubleshooter with customer-service experience and a technical streak. I set up and "
    "debug my own systems - email domains (SPF/DKIM/DMARC), hosting, scripts and laptops - and I "
    "explain fixes to non-technical people in plain language. At Walmart and in my own business I "
    "handled customers by phone, email and in person, and I document every fix so it doesn't happen "
    "twice."),
 18: job("ai",  # First Light Studios - Growth & AI Intern (part-time, remote)
    "College student who already uses AI to get real work done. I'm finishing an associate's in "
    "business online, and I run my own small business where I built Python and AI tools - Claude, "
    "Gemini and automated workflows - to research markets, find and qualify leads, and run outreach. "
    "I learn new tools fast, like testing what works, and want to help a startup find better ways to "
    "use AI across growth and operations."),
 19: job("sales",  # First Light Studios - Marketing & Content Intern (part-time, remote)
    "Business student who has run marketing and outreach for his own company. I research target "
    "customers, write cold emails and ad scripts, build landing pages, and use AI tools like Claude "
    "to speed up content and research. I'm curious, learn new tools fast, and want hands-on "
    "experience across marketing, content and business development at a growing studio."),
 20: job("sales",  # Arrayscape Gaming - Junior Account Executive, educational gaming events (PT, $20-25/hr)
    "Friendly, driven seller who likes explaining things clearly. I run my own small business, so "
    "I've researched and reached out to hundreds of local organizations, made 200+ cold calls, and "
    "turned conversations into booked calls and paying clients. I also tutored classmates in math "
    "and science, so I can speak to librarians, school staff and parents about how games make "
    "learning stick."),
 21: job("support",  # Reality Based Group - Video Mystery Shopper (contract, per assignment)
    "Observant, dependable and detail-oriented. I spent a summer as a Walmart cashier, so I know what "
    "good and bad customer service looks like from both sides of the counter, and I run my own small "
    "business where I write clear notes on every client interaction. I follow written instructions "
    "closely, can record and upload video evaluations on schedule, and have flexible availability "
    "around Athens, GA."),
 22: job("sales",  # Switchboard (for Yooz, AP automation SaaS) - BDR, 0-2 yrs
    "Coachable, phone-first prospector who builds pipeline from scratch. In 2026 I started my own "
    "business with no leads or brand, researched decision-makers myself, made 200+ cold calls, and "
    "ran cold email and follow-up cadences that booked discovery calls and closed paying clients. I "
    "took finance coursework at Texas A&M, so I can speak to CFOs, controllers and AP leaders about "
    "the cost of manual invoice processing."),
 23: job("sales",  # PasciVite - Event Marketing Associate (contract, students, $200/campaign)
    "Business student who has promoted his own company from scratch. I build target lists, write "
    "outreach and ad copy, and reach people by email, phone and in person, and I use AI tools to "
    "move fast. I'd bring the same hustle to promoting networking, cultural and community events "
    "and filling seats."),
 24: job("sales",  # TRS Healthcare - Remote Healthcare Sales Recruiter ($55K base, Jan cohort)
    "Resilient, people-first seller who is comfortable on the phone and with high activity. I run my "
    "own small business, where I made 200+ cold calls, reached 1,500+ business owners by email, and "
    "kept detailed notes on every conversation and follow-up. I took pre-health classes in biology, "
    "chemistry and physics, so I can talk comfortably with nurses and allied-health travelers about "
    "their careers."),
 25: job("sales",  # Coding and Chargemaster Specialists - SDR (hospitals, healthcare revenue cycle)
    "Persistent, professional outbound caller who books meetings. I run my own small business where "
    "I researched decision-makers, made 200+ cold calls, ran email follow-up cadences and booked "
    "discovery calls that turned into paying clients. I took pre-health science and finance "
    "coursework, so I'm comfortable speaking with hospital CFOs, HIM directors and revenue-cycle "
    "leaders about coding accuracy and revenue integrity."),
 26: job("sales",  # Osmind - Founding BDR (psychiatry software), $70-81K
    "Gritty, creative outbound seller who has built a motion from nothing. In 2026 I started my own "
    "business with no leads or brand, built every list myself, tested offers, channels and messaging "
    "against live reply data, killed what didn't work, and booked calls that closed paying clients. "
    "I took pre-health coursework and care about mental health access, and I'd love to help build "
    "Osmind's outbound playbook with psychiatry practices."),
 27: job("sales",  # Installed View - Growth & Outreach Associate (PT, phone surveys with manufacturing plants)
    "Friendly, organized phone outreach person who is comfortable hearing no. I run my own small "
    "business where I made 200+ cold calls to owners of local businesses, kept the conversation "
    "going, and logged every call, answer and follow-up in a tracking sheet. Flexible during weekday "
    "business hours and interested in how startups grow."),
 28: job("sales",  # MarkLab Inc - Remote Business Development & Healthcare Sales Intern
    "College student with real outbound experience and an interest in healthcare. I'm finishing an "
    "associate's in business online and took pre-health classes in biology, chemistry and physics at "
    "Texas A&M. In my own small business I researched prospects, made 200+ professional cold calls "
    "and booked discovery calls that became paying clients - and I'm eager to learn healthcare "
    "business development."),
 29: job("sales",  # Idea Elan - Online Demo and Sales Specialist (0-1 yr, SaaS for research labs)
    "Tech-savvy, sales-driven communicator who can explain software clearly. I build my own web "
    "apps, AI tools and automations, so I learn new platforms fast, and I run my own business where I "
    "walked owners through websites and tools I built, answered questions live, and closed paying "
    "clients. I took university science coursework, so I'm comfortable demoing to lab and research "
    "customers.",
    systems=[CR["systems"][0], S["demo"], CR["systems"][2], S["verify"]]),
 30: job("sales",  # MentorPRO - Sales Development Representative (entry level, edtech/nonprofit)
    "Curious, reliable outbound seller who follows through. In my own business I built prospect "
    "lists, wrote clear cold emails, made 200+ calls and booked discovery calls that closed paying "
    "clients - and I tutored classmates in math and science, so I care about mentoring and student "
    "success. I learn new software quickly and want to help universities and nonprofits find "
    "MentorPRO."),
 31: job("sales",  # Quorum - Remote BDR (public affairs software), $50-66K
    "Strong communicator and curious researcher who builds pipeline from scratch. In 2026 I started "
    "my own business with no leads or brand, researched organizations and decision-makers myself, "
    "and ran cold calls, cold email and follow-up cadences that booked discovery calls and closed "
    "paying clients. I like learning how organizations make decisions and want to start my tech "
    "sales career at Quorum."),
 32: job("sales",  # Click Theory Capital - SDR (outbound, base + commission)
    "Resilient, coachable outbound caller who builds rapport fast. In my own business I spoke with "
    "1,500+ business owners by email and phone, made 200+ cold calls, handled rejection, and turned "
    "conversations into booked calls and paying clients. I follow a process, track every touch, and "
    "take feedback seriously."),
 33: job("data",  # TricorBraun - Product Data Associate (entry level, $38-48K)
    "Detail-oriented and analytical, with hands-on experience managing product and business data. I "
    "built a Python pipeline that collected, cleaned, deduplicated and validated 3,000+ business "
    "records across sources, and I keep spreadsheets accurate and well organized. I took finance "
    "coursework at Texas A&M and want to start a career in data and business systems."),
 34: job("sales",  # WallStJobs.com - Client Development Associate ($50-60K, remote)
    "Relationship-driven outbound seller with a finance background. I took finance coursework at "
    "Texas A&M and run my own small business, where I researched decision-makers, reached 1,500+ "
    "owners by phone and email, and turned cold conversations into booked calls and paying clients. "
    "I'm organized, follow up relentlessly, and want to grow client relationships for a financial "
    "careers platform."),
 35: job("sales",  # YXS Capital - Marketing & Brand Intern (paid, remote, part-time)
    "Business student who has marketed his own company from scratch. I write outreach, landing-page "
    "and ad copy, research target audiences, and use AI tools like Claude to produce content fast, "
    "and I follow AI, robotics and deep tech closely. Eager to help a venture fund tell its story "
    "and build its brand."),
 36: job("data",  # YXS Capital - Investment Research Intern (paid, remote, part-time)
    "Analytical researcher with finance coursework and hands-on AI experience. I took finance and "
    "science coursework at Texas A&M, and I research markets, companies and competitors for my own "
    "business - pulling data from many sources and turning it into clear, structured conclusions. I "
    "build AI tools daily and follow AI, robotics and defense tech closely.",
    skills=[("Research", "market and company research, competitive analysis, synthesizing many "
             "sources into clear memos, financial statement basics, attention to detail."),
            ("Tools", "Excel and Google Sheets, Python (pandas), Claude and other AI research tools; "
             "finance, calculus, chemistry and physics coursework at Texas A&amp;M.")]),
 37: job("sales",  # Newflow Partners - BD Analyst, M&A deal origination (cold calling owners)
    "Phone-first prospector who is comfortable calling business owners cold. In my own business I "
    "researched local companies, made 200+ cold calls to owners, handled objections and booked "
    "discovery calls that turned into paying clients. I took finance coursework at Texas A&M and "
    "want to learn how private equity sources and evaluates deals."),
 38: job("sales",  # Fasturtle - BDR, digital marketing agency (PT $18/hr; home services, HVAC, roofing)
    "Outbound seller who already sells digital marketing to home-service businesses. I run my own web "
    "design business, where I built prospect lists of HVAC, roofing and other home-service companies, "
    "cold called 200+ owners, sent personalized demo sites, and closed two website builds. I know "
    "these owners' pain points and how to get them on a call."),
}

def build_all(only=None):
    """Render every job in JOBS (or just the numbers in `only`). Returns the file paths.

    The output folder is set here rather than at import time: the template module is
    shared between batches, so an import-time setting would be overwritten by whichever
    batch was imported last.
    """
    B.OUTDIR = output_dir(BATCH)
    paths = []
    for n, v in JOBS.items():
        if only and n not in only:
            continue
        B.build(f"{n}.pdf", v["summary"], v["systems"], v["skills"], v["systems_title"],
                v["exp"], None, v["post_exp"])
        paths.append(B.OUTDIR + f"{n}.pdf")
    return paths


if __name__ == "__main__":
    build_all({int(a) for a in sys.argv[1:]} or None)
