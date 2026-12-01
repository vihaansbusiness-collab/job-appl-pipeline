"""Resumes for the 'claude resumes' job list. File N.pdf = job #N in the list.
Reuses the template/builder from professional resumes/build_ai_resume.py."""
import sys
from pipeline.config import output_dir
from pipeline.resume import technical as B
BATCH = "remote_tech"

# ---------- shared building blocks (all claims verified against his code) ----------
S = {
    "pipeline": ("Lead Data Pipeline", "Python, Serper, Apify, Claude API",
        "Discover, filter, verify, enrich, send and follow-up pipeline, ~15K lines across 50+ "
        "scripts. Pulled 3,000+ businesses from Maps/search APIs and Apify, reconciling records "
        "across sources with custom fuzzy matching and ground-truth checks."),
    "verify": ("AI Verification Layer", "Claude Haiku + Sonnet",
        "LLM checks at pipeline checkpoints (name validity, email-business match, lead scoring, "
        "pre-send copy review), routing fast checks to Haiku and copy review to Sonnet at ~$0.01 "
        "per 60 records."),
    "agents": ("Multi-Agent Simulation Engine", "Gemini, Groq, OpenAI-compatible APIs",
        "A prompt-architect layer writes the brief and rubric, role-played agents play each plan "
        "out step by step, an adjudicator scores results; provider failover around rate limits and "
        "resumable JSON state."),
    "agents_red": ("Multi-Agent Red-Team Simulator", "Gemini, Groq, OpenAI-compatible APIs",
        "A panel of LLM personas debates a plan in rounds while a red-team agent tries to break "
        "every idea and a simulated buyer reacts; swappable model backend with failover and "
        "resumable state."),
    "outreach": ("Outreach Engine", "Python SMTP/IMAP, launchd",
        "Multi-inbox sender with per-inbox caps, jittered rate limits, IMAP bounce scanning, JSON "
        "logs and scheduled follow-ups with reply threading; SPF/DKIM/DMARC on 3 domains. ~1,500 "
        "emails across 50+ metros."),
    "email_support": ("Email Infrastructure", "Python SMTP/IMAP, DNS",
        "Built and debugged a multi-inbox sender: SPF/DKIM/DMARC on 3 domains, per-inbox caps, "
        "IMAP bounce scanning and JSON run logs used to trace and fix delivery failures."),
    "demo": ("Demo-Site Generator + Tracking", "Cloudflare Pages, Workers, KV",
        "Generated and deployed 800+ per-prospect sites via Wrangler; KV visit tracking plus a JS "
        "beacon separating human from bot traffic (ASN, dwell time, user agent) to trigger "
        "same-day calls."),
    "docs": ("Document Automation", "Claude Code, Python, openpyxl",
        "Turns a job description into an ATS-tuned resume and tracks every application - in "
        "daily use."),
    "copy": ("Copy Variant Generator", "Claude Sonnet",
        "Turns a competitor hook into 3 scene-by-scene ad-script variants for testing."),
}
GTM_SYS = [
    ("List Building + Enrichment", "Serper Google Maps, Apify, Python",
     "Pulled 3,000+ businesses across 40+ metros from Maps and search data, then filtered chains, "
     "found and verified emails, and reconciled records across sources with custom fuzzy "
     "matching - ~15K lines across 50+ scripts."),
    ("AI Research + Personalization", "Claude API",
     "Prompted Claude to extract services, contacts and pitch angles from scraped pages, score "
     "each lead and review every email before send - Haiku for fast checks, Sonnet for copy."),
    ("Sending + Deliverability", "Zoho SMTP, Python, launchd",
     "3 authenticated domains (SPF/DKIM/DMARC), round-robin inboxes, per-inbox caps, jittered "
     "sends, IMAP bounce scanning and threaded follow-ups; ~1,500 personalized emails sent."),
    ("Programmatic Pages + Intent Signals", "Cloudflare Pages, KV",
     "Generated 800+ per-prospect pages; tracked real visits behind a bot filter (ASN, dwell "
     "time, user agent) and called engaged viewers within 2 hours."),
]

WALMART = ("Walmart Supercenter", "Murphy, TX", "Cashier", "Summer 2024",
           [("High-Volume Service", "Handled steady lines at peak hours and resolved customer "
             "issues on the spot without escalating.")])
HANDSHAKE_AI = ("Handshake AI", "Remote", "AI Training Contractor", "2026 - Present",
                [("Model Evaluation", "Review and improve AI model outputs on structured "
                  "evaluation tasks, writing clear rationales for each judgment.")])

EXP_SUPPORT = {
    "vs": [("Troubleshooting", "Kept multi-system pipelines running solo - traced failures "
            "through logs and API responses, fixed bounce and delivery issues, and documented "
            "every fix in a running handoff doc."),
           ("Customer-Facing", "Worked directly with business owners by phone, email and in "
            "person, explaining technical offers in plain terms and handling objections live.")],
    "web": [("Shipped for Clients", "Sold and delivered two custom websites - scope, build and "
             "revisions - and supported both clients through launch.")],
    "gd": [("Customer Experience", "In-home consultations on a CRM-driven lead flow - "
            "discovery, clear explanations and same-day follow-up.")],
}
EXP_AI = {
    "vs": [("Production Code", "Built and ran Python systems that operated unattended on "
            "schedules - API integrations, LLM checks and email infrastructure - with logging and "
            "error handling."),
           ("Model Judgment", "Compared Claude Haiku vs Sonnet, Gemini and Groq on cost, quality "
            "and rate limits, and picked the right model per task.")],
    "web": [("Shipped for Clients", "Sold two custom websites by cold call and delivered both to "
             "paying clients.")],
    "gd": [("Communication", "Explain complex products to homeowners in plain language - the "
            "same skill as writing clear evaluation rationales.")],
}
EXP_CONSULT = {
    "vs": [("Discovery to Delivery", "Ran discovery with small-business owners, translated their "
            "goals into technical builds - integrations, personalized sites, automated follow-up - "
            "and shipped them myself."),
           ("Building with AI", "Used Claude Code and LLM APIs to draft, test and ship "
            "integrations fast, validating the output before it ran in production.")],
    "web": [("Client Projects", "Sold two custom websites by cold call and owned scope, build, "
             "revisions and launch for both clients.")],
    "gd": [("Consultative Selling", "In-home discovery and solution design with homeowners on a "
            "CRM-driven lead flow.")],
}
EXP_GTM = {
    "vs": [("Campaigns", "Ran cold outbound to med spas, home-service trades and local SMBs - "
            "wrote the offers, copy and sequences, and booked discovery calls and closed paid "
            "deals from fully cold lists."),
           ("Experiments", "Tested ICP, offer and channel (email, phone, door-to-door) against "
            "live reply and meeting data; killed three campaigns on the numbers and logged every "
            "hypothesis and result in a running playbook.")],
    "web": [("Cold Closing", "200+ cold dials to local trades, handling objections live; closed "
             "two $500 website builds with no warm intros and delivered both.")],
    "gd": [("Closing Side", "Commission-only consultative sales on a CRM-driven lead flow - I "
            "know what reps need from the pipeline GTM builds.")],
}
EXP_OPS = {
    "vs": [("Tracking &amp; Data", "Built click and visit tracking (Cloudflare KV + JS beacon), "
            "reconciled records across data sources, and reported funnel results to decide which "
            "campaigns to kill or scale."),
           ("Process Ownership", "Ran tools, vendors and recurring operations solo on $0 starting "
            "capital, and documented every process in a running playbook.")],
    "web": [("Shipped for Clients", "Sold two custom websites by cold call and delivered both to "
             "paying clients.")],
    "gd": [("Detail &amp; Follow-Through", "Commission-based role with strict lead-resulting "
            "rules - every lead logged and resulted within hours.")],
}
EXP_DELIV = {
    "vs": [("Deliverability", "Set up and maintained SPF/DKIM/DMARC alignment across 3 domains, "
            "managed sending volume and pacing per inbox, and monitored bounces to protect sender "
            "reputation."),
           ("List Hygiene", "Verified and filtered prospect emails before every send, removing "
            "invalid and risky addresses to keep bounce rates down.")],
    "web": EXP_SUPPORT["web"],
    "gd": [("Customer Communication", "Explain technical products to non-technical customers in "
            "plain language, in person and in writing.")],
}

SUPPORT_SYS = [S["pipeline"], S["email_support"], S["demo"], S["verify"]]

# ---------- the 18 jobs (number = file name) ----------
JOBS = {
 1: dict(  # Handshake - AI Red Teamer (LLM Generalist)
    summary="AI-fluent builder who has spent the past year pushing LLMs hard in real systems - "
    "Claude, Gemini, Groq and OpenAI-compatible models - including a multi-agent simulator whose "
    "red-team agent exists to break every idea. I write prompts daily, think adversarially by "
    "default, script against LLM APIs in Python, and already do AI training work on Handshake AI.",
    systems=[S["agents_red"], S["verify"], S["pipeline"], S["copy"]], exp=EXP_AI,
    pre_exp=[HANDSHAKE_AI],
    skills=[("LLMs &amp; Red Teaming", "ChatGPT, Claude, Gemini, Groq and open-source models via "
             "OpenAI-compatible APIs; adversarial and edge-case prompting; prompt and context "
             "engineering; rubric-based LLM evaluation."),
            ("Technical", "Python (requests, pandas, BeautifulSoup), LLM APIs, Claude Code, JSON, "
             "Bash, Cloudflare Workers, HTML/CSS, JavaScript."),
            ("Working Style", "clear written rationales, ethical judgment, self-directed remote "
             "work; available 40 hours a week.")]),
 2: dict(  # Alloy - Technical Support Engineer, Triage & Discovery
    summary="Customer-facing technical problem-solver. I have built and debugged production "
    "integrations end to end - REST APIs, JSON payloads, API keys, SMTP and DNS - so triage means "
    "reading the logs, reproducing the issue and narrowing the root cause before escalating. "
    "Comfortable explaining findings to non-technical people and writing them up so the fix "
    "sticks; available for MST-hours coverage.",
    systems=SUPPORT_SYS, exp=EXP_SUPPORT, post_exp=[WALMART],
    skills=[("Triage &amp; Support", "issue triage and reproduction, root-cause discovery, log and "
             "API-response analysis, clear escalations, knowledge base and client-facing "
             "documentation."),
            ("Technical", "REST APIs, JSON, API keys and authentication, Python scripting, HTML/CSS, "
             "JavaScript, SMTP/DNS and email authentication, Cloudflare, Bash."),
            ("Other", "finance coursework (Texas A&amp;M); fast learner; available for MST "
             "hours.")]),
 3: dict(  # Ashby - Product Support Specialist, Americas
    summary="Detail-obsessed, customer-first problem solver who likes knowing a product inside out. "
    "I have built and supported my own production systems - APIs, data pipelines, email "
    "infrastructure - and I have run a high-volume job search through applicant tracking systems, "
    "so I understand recruiting workflows from the candidate side. I answer fast, explain clearly "
    "and document every fix.",
    systems=[S["docs"], S["pipeline"], S["email_support"], S["demo"]], exp=EXP_SUPPORT,
    post_exp=[WALMART],
    skills=[("Support", "fast, thoughtful written support, troubleshooting and reproduction, deep "
             "product knowledge, customer advocacy, help-center documentation, recruiting and ATS "
             "workflows."),
            ("Technical", "REST APIs, JSON, Python, HTML/CSS, JavaScript, Excel and spreadsheets, "
             "email deliverability, Claude Code."),
            ("Other", "remote-first communication; organized and detail-oriented; quick to learn "
             "new products.")]),
 4: dict(  # Linear - Product Support Specialist (Pacific/Mountain)
    summary="Support-minded builder who speaks both engineer and customer. I work with APIs and "
    "integrations daily - Python pipelines, Cloudflare deployments, event-tracking endpoints and "
    "LLM APIs - so I can set up, break and reproduce integration issues across environments before "
    "handing engineering a clean repro. I care about fast, well-crafted tools, and I'm available "
    "for Pacific/Mountain-hours coverage.",
    systems=[S["pipeline"], S["demo"], S["email_support"], S["docs"]], exp=EXP_SUPPORT,
    post_exp=[WALMART],
    skills=[("Support", "troubleshooting API and integration setups, bug reproduction across "
             "browsers and devices, clear writing for technical and non-technical users, issue "
             "documentation."),
            ("Technical", "REST APIs, JSON, JavaScript, Python, HTML/CSS, Cloudflare Workers, Bash, "
             "Claude Code."),
            ("Other", "available Pacific/Mountain hours; async-first; product-quality minded.")]),
 5: dict(  # Attentive - Support Engineer
    summary="Martech-minded support engineer: I built my own outbound marketing stack - "
    "personalized landing pages in HTML/CSS/JS, email infrastructure with SPF/DKIM/DMARC, "
    "visit-tracking endpoints and API integrations - and debugged all of it in production. I read "
    "API docs and payloads, reproduce issues fast and explain the fix in plain language.",
    systems=[S["demo"], S["email_support"], S["pipeline"], S["verify"]], exp=EXP_SUPPORT,
    post_exp=[WALMART],
    skills=[("Support Engineering", "technical troubleshooting, REST APIs and API documentation, "
             "event tracking, HTML/CSS, JavaScript, Python, clear escalation write-ups."),
            ("Martech", "email marketing infrastructure, deliverability (SPF/DKIM/DMARC), "
             "personalization at scale, campaign and funnel tracking."),
            ("Other", "explains technical concepts to non-technical customers; fast learner.")]),
 6: dict(  # Plaid - Technical Support Engineer
    summary="Customer-facing builder with hands-on REST API, HTML/CSS, JavaScript and Python "
    "experience from running my own production systems for the past year. I debug integrations by "
    "reading requests, responses and logs, then explain what went wrong in plain language. Finance "
    "coursework at Texas A&amp;M and a habit of turning repeat problems into documented fixes and "
    "better processes.",
    systems=SUPPORT_SYS, exp=EXP_SUPPORT, post_exp=[WALMART],
    skills=[("Technical Support", "REST API troubleshooting, request, response and log analysis, "
             "reproducing customer issues, process improvement, written and verbal communication."),
            ("Technical", "REST APIs, JSON, Python, JavaScript, HTML/CSS, Bash, Cloudflare, "
             "spreadsheet reporting."),
            ("Other", "fintech interest with finance coursework; customer-facing across retail, "
             "sales and in-home consultations.")]),
 7: dict(  # DataAnnotation - Software Engineer, AI Model Evaluation
    summary="Python developer who ships production code and reviews AI-written code every day. "
    "Over the past year I built ~15K lines of Python across 50+ scripts that ran unattended - API "
    "integrations, data pipelines, email infrastructure - much of it written with AI coding tools "
    "and checked by hand, so I know where model-generated code breaks. I write clear, specific "
    "explanations of what's wrong and why.",
    systems=[S["pipeline"], S["verify"], S["outreach"], S["demo"]], exp=EXP_AI,
    pre_exp=[HANDSHAKE_AI],
    skills=[("Code Evaluation", "reviewing model-generated code for bugs, edge cases and unsafe "
             "patterns; testing against real tasks; clear written rationales."),
            ("Languages &amp; Tools", "Python (requests, pandas, BeautifulSoup, smtplib/imaplib), "
             "JavaScript, HTML/CSS, Bash, Cloudflare Workers, LLM APIs, Claude Code."),
            ("AI", "Claude, Gemini, Groq / OpenAI-compatible APIs, prompt engineering, LLM "
             "evaluation.")]),
 8: dict(  # Alignerr - Generalist AI Trainer
    summary="Sharp, detail-oriented generalist who already does AI training work and builds with "
    "LLMs daily. I have designed LLM evaluation checks, multi-agent simulations and prompt "
    "pipelines across Claude, Gemini and Groq, and I bring broad range - business and sales, "
    "finance coursework, and peer tutoring in calculus, chemistry, biology and physics - to judging "
    "model outputs accurately.",
    systems=[S["verify"], S["agents"], S["pipeline"], S["copy"]], exp=EXP_AI,
    pre_exp=[HANDSHAKE_AI],
    skills=[("AI Training", "evaluating and ranking model responses, rubric-based judgment, prompt "
             "writing, fact-checking, clear written feedback."),
            ("Domains", "business and sales operations, finance coursework, STEM tutoring "
             "(calculus, chemistry, biology, physics), marketing and copywriting."),
            ("Technical", "Claude, Gemini, Groq / OpenAI-compatible APIs, Python, Claude Code, "
             "spreadsheets.")]),
 9: dict(  # FullStory - Solutions Consultant (Atlanta, hybrid)
    summary="Client-facing technical builder based in Georgia. I have owned the full loop with "
    "small-business clients - discovery, requirements, building the integration, launch - and I "
    "build integrations in Python and JavaScript with agentic AI tools (Claude Code), validating "
    "the output before it ships. Comfortable advising non-technical stakeholders on APIs, event "
    "tracking and clean data.",
    systems=[S["pipeline"], S["demo"], S["verify"], S["docs"]], exp=EXP_CONSULT,
    skills=[("Solutions &amp; Consulting", "requirements gathering, solution design, API "
             "implementation guidance, data cleanliness and management best practices, client "
             "relationship ownership."),
            ("Technical", "Python, JavaScript, REST APIs, JSON, event and visit tracking, "
             "Cloudflare, Claude Code and agentic AI workflows, Bash."),
            ("Other", "Athens, GA based and available for hybrid work in Atlanta; sales "
             "background for stakeholder communication.")]),
 10: dict(  # Canvas Medical - Solutions Consultant
    summary="Curious, fast-iterating builder who bridges business and technical work. I run "
    "customer discovery, translate workflows into solutions and prototype them myself with modern "
    "tools - Python, JavaScript, LLM APIs and Claude Code. Pre-health coursework in biology and "
    "chemistry and a real interest in healthcare technology; I like ambiguity and building from "
    "the ground up.",
    systems=[S["pipeline"], S["verify"], S["demo"], S["docs"]], exp=EXP_CONSULT,
    skills=[("Solutions", "customer discovery, workflow mapping, solution design, rapid "
             "prototyping, communication across operational and technical teams."),
            ("Technical", "Python, JavaScript, REST APIs, JSON, LLM APIs, Claude Code, Cloudflare, "
             "HTML/CSS."),
            ("Domain", "pre-health coursework (BIOL 111, CHEM 117/119, PHYS 211); interest in "
             "healthcare and EMR workflows.")]),
 11: dict(  # Lyra Health - Platform Technical Support Specialist
    summary="Patient, technical troubleshooter who learns systems from the architecture down. I "
    "have supported and debugged my own multi-system production stack - APIs, data pipelines, "
    "email and web infrastructure - and I communicate clearly with technical and non-technical "
    "people alike. Interested in healthcare (pre-health coursework) and in making providers' tools "
    "just work.",
    systems=SUPPORT_SYS, exp=EXP_SUPPORT, post_exp=[WALMART],
    skills=[("Technical Support", "remote troubleshooting of platform and user issues, owning a "
             "queue with strict follow-up deadlines, clear stakeholder communication, "
             "documentation."),
            ("Technical", "REST APIs, JSON, Python, JavaScript, HTML/CSS, Bash, Cloudflare, Mac and "
             "Windows basics."),
            ("Other", "pre-health coursework; calm, empathetic communication from in-home and "
             "retail customer roles.")]),
 12: dict(  # NerdWallet - Marketing Operations Associate (Contract)
    summary="Marketing-ops builder who has built click and conversion tracking from scratch. For "
    "my own outbound campaigns I tracked every touch - landing-page visits through a server-side "
    "beacon, bot filtering, reply and meeting rates - and used cost-per-lead and conversion math to "
    "decide what to scale. Finance coursework at Texas A&amp;M; organized with data and comfortable "
    "where accuracy and compliance matter.",
    systems=[S["demo"], S["pipeline"], S["outreach"], S["docs"]], exp=EXP_OPS,
    skills=[("Marketing Ops", "click and conversion tracking, attribution concepts, cost per lead "
             "and cost per acquisition analysis, campaign reporting, data hygiene, process "
             "documentation."),
            ("Technical", "Excel and spreadsheets, Python (pandas), Cloudflare tracking endpoints, "
             "HTML/CSS, JavaScript, API integrations."),
            ("Other", "finance coursework (Texas A&amp;M); detail- and accuracy-focused; quick to "
             "learn affiliate platforms.")]),
 13: dict(  # Iterable - Email Deliverability Consultant
    summary="Hands-on email deliverability operator. I built and ran my own sending infrastructure "
    "end to end - 3 domains authenticated with SPF, DKIM and DMARC, inbox rotation, per-inbox "
    "volume caps, jittered sending, IMAP bounce scanning and list hygiene - for ~1,500 cold emails. "
    "I explain DNS, SMTP and authentication to non-technical people in plain language.",
    systems=[S["outreach"], S["pipeline"], S["verify"], S["demo"]], exp=EXP_DELIV,
    skills=[("Deliverability", "SPF, DKIM, DMARC, DNS, SMTP, domain and sender reputation, inbox "
             "rotation, volume pacing, bounce handling, list management, spam-complaint and "
             "blocklist awareness, CAN-SPAM basics."),
            ("Tools", "Zoho SMTP, Python smtplib/imaplib, Cloudflare DNS, Excel, Claude API for "
             "copy review."),
            ("Customer-Facing", "explaining technical email issues to non-technical stakeholders; "
             "consultative sales background.")]),
 14: dict(  # Cruva - GTM Engineer
    summary="GTM engineer who treats AI as infrastructure. I built and ran my own outbound engine "
    "end to end - ICP definition, lead sourcing from Maps and search APIs, enrichment and dedupe, AI "
    "personalization, sequencing and deliverability - plus a programmatic page system that "
    "generated 800+ per-prospect sites. I have opinions on what's worth adopting, and I kill what "
    "the data says isn't working.",
    systems=GTM_SYS, systems_title="GTM SYSTEMS", exp=EXP_GTM,
    skills=[("Outbound &amp; GTM", "ICP definition, lead sourcing, enrichment, segmentation, "
             "sequencing, cold copy, experiments, campaign analysis, Instantly (list import, custom "
             "variables)."),
            ("Data &amp; Content", "Serper (Google Maps, search), Apify, web scraping, dedupe and "
             "fuzzy matching, programmatic page generation, Python, Excel."),
            ("AI &amp; Infrastructure", "Claude API and Claude Code, Gemini, prompt engineering, "
             "Cloudflare Pages/Workers/KV, SPF/DKIM/DMARC.")]),
 15: dict(  # FullStory - AI Automation Engineer (Atlanta, hybrid)
    summary="AI automation builder with a finance background, based in Georgia. I design and ship "
    "the glue - custom tools, server-side logic on Cloudflare Workers, API integrations and Python "
    "data pipelines - and put LLMs to work on real business problems, choosing models on cost and "
    "fit. Finance coursework at Texas A&amp;M, and comfortable teaching non-technical teammates to "
    "use AI tools well.",
    systems=[S["pipeline"], S["verify"], S["agents"], S["demo"], S["docs"]], exp=None,
    skills=[("AI / LLM", "Claude API (Haiku, Sonnet), Claude Code and MCP, Gemini, Groq / "
             "OpenAI-compatible APIs, prompt and context engineering, multi-agent design, model "
             "selection on cost and fit."),
            ("Automation &amp; Data", "Python (requests, pandas, openpyxl), REST APIs, data "
             "acquisition and reconciliation, scheduled jobs (launchd), error handling and logging, "
             "Excel."),
            ("Infrastructure", "Cloudflare Pages/Workers/KV, server-side logic, DNS/SSL, Bash, "
             "JavaScript; Athens, GA based, available for hybrid in Atlanta.")]),
 16: dict(  # Nooks - Technical Support Engineer (PST)
    summary="Support engineer who knows the sales floor your users work on. I have run cold calling "
    "and multi-channel outbound myself and built the tooling behind it - API integrations, tracking "
    "endpoints, email infrastructure - so I troubleshoot dialer, CRM and integration issues with "
    "the rep's workflow in mind. Clear writer for help-center articles; available for Pacific "
    "hours.",
    systems=SUPPORT_SYS, exp=EXP_SUPPORT, post_exp=[WALMART],
    skills=[("Support Engineering", "troubleshooting integrations and user setups, log and API "
             "analysis, help-center article writing, escalation write-ups."),
            ("Sales Tech", "cold calling and outbound workflows, how reps use dialers, sequencers "
             "and CRMs, email deliverability."),
            ("Technical", "REST APIs, JSON, Python, JavaScript, HTML/CSS, Bash, Mac basics; "
             "available Pacific hours.")]),
 17: dict(  # Snorkel AI - Operations Associate, Payments
    summary="Detail-driven operations generalist with a finance background and first-hand "
    "experience on both sides of incentive pay. I work on a commission-only plan with advances, "
    "banking and clawbacks, I'm a paid contractor on an AI-training marketplace myself, and I have "
    "reconciled data across systems in Python and spreadsheets. Clear, careful communicator for "
    "sensitive pay questions.",
    systems=[S["pipeline"], S["docs"], S["demo"]], exp=EXP_OPS, pre_exp=[HANDSHAKE_AI],
    skills=[("Payments Ops", "contributor and contractor payment workflows, incentive and "
             "commission structures, payment schedules, reconciliation, dispute handling, careful "
             "communication."),
            ("Tools", "Excel and spreadsheets, Python (pandas) for reconciliation, Google "
             "Workspace, Claude Code."),
            ("Other", "finance coursework (Texas A&amp;M); familiar with 1099 contractor work from "
             "the contributor side.")]),
 18: dict(  # Wealth.com - Technical Support Associate
    summary="Self-directed technical troubleshooter who doesn't wait to be handed the answer. I "
    "read logs and error messages, trace failures across third-party APIs and integrations, and "
    "write bug reports engineers can act on - skills built running my own multi-system production "
    "stack. Finance coursework and comfortable explaining technical issues to non-technical "
    "clients.",
    systems=SUPPORT_SYS, exp=EXP_SUPPORT, post_exp=[WALMART],
    skills=[("Technical Support", "log and error-message analysis, third-party integration "
             "troubleshooting, event handling, bug reports and escalations with engineering, "
             "documentation."),
            ("Technical", "REST APIs, JSON, Python, JavaScript, HTML/CSS, Bash, Cloudflare "
             "Workers."),
            ("Other", "finance coursework (Texas A&amp;M); clear communicator with clients.")]),
 19: dict(  # AuraOne Human Data - GTM / RevOps / Sales Expert (AI output review, contract)
    summary="Sales operator who knows how GTM work actually gets done on a real team - and grades "
    "AI against it. I sell on a commission plan with a CRM-driven lead flow, strict "
    "lead-resulting deadlines, discount-approval rules and escalation paths, and I built and ran my "
    "own outbound operation end to end. I also do AI training work on Handshake AI, writing "
    "rubric-based judgments that name the rule being applied.",
    systems=[GTM_SYS[0], GTM_SYS[2], S["verify"], S["agents_red"]], systems_title="SYSTEMS",
    exp={"vs": EXP_GTM["vs"], "web": EXP_GTM["web"],
         "gd": [("Playbook &amp; Policy", "Work inside a written sales playbook - leads resulted "
                 "in the CRM within hours, discounts above set thresholds routed for manager "
                 "approval, every follow-up logged.")]},
    pre_exp=[HANDSHAKE_AI],
    skills=[("Sales Operations", "CRM lead resulting and hygiene, pipeline tracking, playbook and "
             "policy adherence, discount and approval workflows, escalation judgment, outbound "
             "sequencing, ICP definition."),
            ("AI Evaluation", "rubric-based grading of model outputs, written rationales that name "
             "the workflow or policy applied, spotting when the prompt itself is flawed, "
             "consistency across long batches."),
            ("Tools &amp; Availability", "Claude, Gemini, Groq / OpenAI-compatible APIs, Python, "
             "Excel; reliable async availability of 10+ hours a week.")]),
 20: dict(  # AuraOne Human Data - General Sales / GTM Evaluator (contract)
    summary="AI training contractor with a sales and GTM background. On Handshake AI I evaluate "
    "model outputs on structured tasks and write clear rationales; in my own work I built LLM "
    "checks that scored leads and reviewed outbound copy before it sent, and I have run cold "
    "outbound and closed deals myself - so I catch the sales and GTM errors automated checks "
    "miss.",
    systems=[S["verify"], S["agents_red"], GTM_SYS[1], S["copy"]], systems_title="SYSTEMS",
    exp={"vs": [("Copy Review at Scale", "Built a Claude checkpoint that reviewed every outbound "
                 "email before send and flagged weak or off-target copy."),
                EXP_GTM["vs"][1]],
         "web": EXP_GTM["web"],
         "gd": [("Domain Expertise", "Commission-based consultative sales on a CRM-driven lead "
                 "flow - the real workflows behind sales and GTM prompts.")]},
    pre_exp=[HANDSHAKE_AI],
    skills=[("Evaluation", "model output evaluation, pairwise comparison with written rationale, "
             "rubric-based annotation, flagging hallucinations, instruction-following failures and "
             "ambiguous prompts."),
            ("Sales &amp; GTM Domain", "cold outbound, sequencing, ICP and offer testing, objection "
             "handling, CRM workflows, sales copywriting."),
            ("Technical &amp; Availability", "Claude, Gemini, Groq / OpenAI-compatible APIs, prompt "
             "engineering, Python; reliable async availability of 10+ hours a week.")]),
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
        B.build(f"{n}.pdf", v["summary"], v["systems"], v["skills"],
                v.get("systems_title", "TECHNICAL PROJECTS"), v.get("exp"),
                v.get("pre_exp"), v.get("post_exp"))
        paths.append(B.OUTDIR + f"{n}.pdf")
    return paths


if __name__ == "__main__":
    build_all({int(a) for a in sys.argv[1:]} or None)
