"""Professional job list, looser criteria (Oct 2026). File N.pdf = job #N in the list.
Reuses the template (build_ai_resume.py) and verified blocks from claude resumes."""
import sys
from pipeline.config import output_dir
from pipeline.variants import remote_tech as C
B = C.B
BATCH = "remote_ops"
S, WALMART, GTM_SYS = C.S, C.WALMART, C.GTM_SYS
EXP_SUPPORT, EXP_OPS, EXP_GTM = C.EXP_SUPPORT, C.EXP_OPS, C.EXP_GTM

EXP_SERVICE = {
    "vs": [("Customer Communication", "Handled every customer conversation myself by phone and "
            "email - answering questions, explaining charges and next steps in plain terms, and "
            "following up until each issue was closed."),
           ("Accuracy", "Kept 3,000+ records, notes and replies organized and reconciled "
            "across sources so nothing was missed or double-counted.")],
    "web": EXP_SUPPORT["web"],
    "gd": [("Customer Experience", "In-home consultations on a CRM-driven lead flow - "
            "discovery, clear explanations and same-day follow-up.")],
}
EXP_DATA = {
    "vs": [("Data Accuracy", "Reconciled 3,000+ business records across multiple sources, "
            "catching duplicates, missing fields and mismatches before anything went out."),
           ("Process Ownership", "Ran tools, vendors and recurring operations solo and documented "
            "every process in a running playbook.")],
    "web": EXP_SUPPORT["web"],
    "gd": [("Detail &amp; Follow-Through", "Commission-based role with strict lead-resulting "
            "rules - every lead logged and resulted within hours.")],
}
EXP_EA = {
    "vs": [("Running the Day", "Managed my own calendar, inbox, vendors, deadlines and client "
            "follow-ups with no support staff, keeping every commitment on track."),
           ("AI Power User", "Use Claude, ChatGPT and Claude Code daily to draft, research, "
            "summarize and automate - and built AI tools that run parts of my business.")],
    "web": [("Client-Facing", "Sold and delivered two custom websites, handling every client "
             "call, email and revision personally.")],
    "gd": [("Professional Presence", "Met homeowners in person for consultations, representing "
            "the company and following up the same day.")],
}

JOBS = {
 1: dict(  # Handshake - Support Specialist, Contract ($25/hr, remote)
    summary="Patient, technical problem solver who likes digging into a complex product. I built "
    "and supported my own production systems - data pipelines, email infrastructure and 800+ "
    "deployed sites - tracing failures through logs and explaining fixes in plain terms, and I "
    "talk with business owners by phone and email every day. I have used Handshake myself and "
    "want to help students, career centers and employers get unblocked fast.",
    systems=[S["pipeline"], S["email_support"], S["demo"], S["docs"]], exp=EXP_SUPPORT,
    post_exp=[WALMART],
    skills=[("Support", "email and phone tickets, technical troubleshooting and reproduction, "
             "building and troubleshooting reports, workflow questions, tailored personal "
             "responses, escalation to product and engineering."),
            ("Technical", "Google Sheets and Excel reporting, REST APIs, JSON, Python, HTML/CSS, "
             "JavaScript, Claude Code."),
            ("Other", "available 40 hours per week, Monday-Friday business hours; remote-ready.")]),
 2: dict(  # Aircall - Number Operations Specialist (remote)
    summary="Detail-oriented operator who likes making multi-step processes run cleanly. I have "
    "managed DNS records, email authentication and vendor accounts for my own systems, tracked "
    "thousands of records without losing one, and explained technical steps to non-technical "
    "customers. I learn new tools fast and keep every request moving.",
    systems=[S["email_support"], S["pipeline"], S["docs"]], systems_title="PROJECTS",
    exp=EXP_DATA, post_exp=[WALMART],
    skills=[("Operations", "multi-step request tracking, accuracy and compliance checks, vendor "
             "and carrier coordination, documentation, managing many tasks at once."),
            ("Tools", "Zendesk, Jira and CRM tools (quick to learn), Google Sheets and Excel, "
             "DNS, SMTP, APIs, Python."),
            ("Other", "clear written and verbal communication; eager to learn telecom; "
             "remote-ready.")]),
 3: dict(  # Entrata - Utility Billing Specialist ($17-27/hr, remote, M-F 8-5)
    summary="Calm, accurate communicator who is comfortable explaining charges. I run my own "
    "small business where I take client payments and handle every customer question myself "
    "by phone and email, and I keep thousands of records organized and reconciled. Finance "
    "coursework and a quiet, dedicated home workspace.",
    systems=[S["pipeline"], S["docs"]], systems_title="PROJECTS",
    exp=EXP_SERVICE, post_exp=[WALMART],
    skills=[("Billing &amp; Service", "resident and customer billing questions by phone and "
             "email, reviewing billing for accuracy, resolving discrepancies, coordinating with "
             "internal teams, clear documentation."),
            ("Tools", "Excel and Google Sheets, CRM and ticketing tools (quick to learn), strong "
             "computer and typing skills."),
            ("Other", "finance coursework (Texas A&amp;M); available Monday-Friday 8-5; quiet, "
             "dedicated home workspace.")]),
 4: dict(  # Oscar Health - Member & Provider Care Specialist ($22/hr, remote)
    summary="Empathetic, organized communicator with a strong interest in healthcare. I handle "
    "every customer call, message and follow-up for my own small business, manage a full "
    "caseload of open conversations, and explain complicated things in plain language. "
    "Pre-health coursework and quick to learn new systems.",
    systems=[S["pipeline"], S["docs"]], systems_title="PROJECTS",
    exp=EXP_SERVICE, post_exp=[WALMART],
    skills=[("Member Care", "inbound and outbound calls, secure messages and email, caseload and "
             "queue management, investigating and resolving issues, clear and empathetic "
             "communication."),
            ("Tools", "dashboards and CRM tools (quick to learn), Google Sheets and Excel, strong "
             "computer skills."),
            ("Other", "pre-health coursework (biology, chemistry, physics); remote-ready, Georgia "
             "resident.")]),
 5: dict(  # Oscar Health - Contract Load Representative ($19/hr, remote, GA)
    summary="Detail-first operator who is good with documents and data. I have reconciled "
    "thousands of records across sources, caught duplicates and missing information before they "
    "caused problems, and documented every process I run. I escalate clearly and keep work "
    "moving across teams.",
    systems=[S["pipeline"], S["docs"]], systems_title="PROJECTS",
    exp=EXP_DATA, post_exp=[WALMART],
    skills=[("Operations", "reviewing documents for completeness and accuracy, data entry and "
             "configuration, catching duplicates and discrepancies, escalation, cross-team "
             "coordination."),
            ("Tools", "Excel and Google Sheets, internal systems (quick to learn), Python."),
            ("Other", "pre-health coursework; remote-ready, Georgia resident.")]),
 6: dict(  # Mercury - Customer Support Specialist, Risk (remote)
    summary="Clear, steady communicator who handles sensitive conversations well. I run my own "
    "business where I handle every customer email and call myself, follow processes carefully "
    "and document everything, and I have finance coursework behind me. I like being the person "
    "who explains a hard decision kindly and accurately.",
    systems=[S["pipeline"], S["email_support"], S["docs"]], systems_title="PROJECTS",
    exp=EXP_SERVICE, post_exp=[WALMART],
    skills=[("Support", "inbound email support, sensitive and complex customer situations, "
             "following risk and compliance procedures, clear handoffs to internal teams, "
             "accurate documentation."),
            ("Tools", "ticketing and CRM tools (quick to learn), Google Sheets and Excel, Claude "
             "and other AI tools."),
            ("Other", "finance coursework (Texas A&amp;M); interest in fintech and banking; "
             "remote-ready.")]),
 7: dict(  # Aircall - Billing Specialist (remote)
    summary="Customer-facing operator who is comfortable with billing and numbers. I take "
    "client payments, handle every customer question for my own small business, built the "
    "systems that run it, and explain billing clearly to non-technical people. Finance "
    "coursework and quick to learn new SaaS tools.",
    systems=[S["pipeline"], S["email_support"], S["docs"]], systems_title="PROJECTS",
    exp=EXP_SERVICE, post_exp=[WALMART],
    skills=[("Billing &amp; Support", "invoicing, subscriptions and payment questions, account "
             "balances, ticket handling, explaining billing concepts, working with receivables "
             "teams."),
            ("Tools", "ticketing and support tools (quick to learn), Excel and Google Sheets, "
             "Claude and other AI tools."),
            ("Other", "finance coursework (Texas A&amp;M); comfortable in a remote, international "
             "team.")]),
 8: dict(  # Tekmetric - Sales Operations Analyst (remote)
    summary="Sales-minded operator who builds the systems behind a pipeline. I built my own "
    "outbound engine - list building, enrichment, sequencing and tracking - ran it with a CRM, "
    "and closed deals on the phone, so I know what reps need from sales operations. Organized, "
    "process-driven and fast with data.",
    systems=GTM_SYS[:3], systems_title="SALES SYSTEMS",
    exp=EXP_OPS, post_exp=[WALMART],
    skills=[("Sales Operations", "CRM hygiene and defined processes, pipeline and activity "
             "reporting, lead routing, list building and enrichment, territory and ICP work."),
            ("Tools", "Salesforce (quick to learn), CRM tools, Excel and Google Sheets, Python, "
             "Serper and Apify, Claude API."),
            ("Other", "strong organization and time management; happy to travel for "
             "offsites.")]),
 9: dict(  # Gusto - Retirement Implementation Specialist (Atlanta hybrid)
    summary="Organized, finance-minded operator who keeps many moving pieces on track. I manage "
    "my own book of clients and projects from first call to delivery, reconcile data carefully, "
    "and explain next steps clearly to business owners. Finance coursework, daily AI user, and "
    "happy to work from the Atlanta office.",
    systems=[S["pipeline"], S["docs"]], systems_title="PROJECTS",
    exp=EXP_DATA, post_exp=[WALMART],
    skills=[("Implementation", "managing a book of onboarding projects, gathering documents from "
             "business owners, data reconciliation, deadline tracking, clear customer "
             "updates."),
            ("Tools", "Excel and Google Sheets, CRM and project tools, Claude and other AI "
             "tools."),
            ("Other", "finance coursework (Texas A&amp;M); interest in retirement and 401(k) "
             "plans; available hybrid in Atlanta.")]),
 10: dict(  # Gusto - Sales Onboarding Advocate ($23/hr, Atlanta hybrid)
    summary="High-volume communicator who likes helping small business owners. I have run cold "
    "outbound and closed deals by phone, handled every customer myself, and I use AI every day "
    "for writing, research and prep. I want to help new Gusto customers get set up and find "
    "what else they need.",
    systems=[GTM_SYS[1], S["docs"]], systems_title="PROJECTS",
    exp=EXP_GTM, post_exp=[WALMART],
    skills=[("Sales &amp; Onboarding", "high-volume phone and email, onboarding new customers, "
             "cross-selling and upselling, hitting KPIs, objection handling, CRM tracking."),
            ("AI", "daily use of Claude and ChatGPT for writing, research, call prep and "
             "summaries; built AI tools that score leads and review copy."),
            ("Other", "small-business mindset from running my own; available hybrid in "
             "Atlanta.")]),
 11: dict(  # HZ AI - Personal Assistant to the President (Athens, in person) - stretch
    summary="Organized, discreet self-starter who keeps a busy schedule running. I run my own "
    "business - calendar, inbox, vendors, deadlines and client follow-ups - with no support "
    "staff, and I use AI tools every day to work faster. Based in Athens and available to "
    "travel.",
    systems=[S["docs"], S["verify"]], systems_title="PROJECTS",
    exp=EXP_EA, post_exp=[WALMART],
    skills=[("Executive Support", "calendar and inbox management, travel booking, meeting prep "
             "and follow-ups, deadline and renewal tracking, professional correspondence, "
             "discretion."),
            ("Tools", "Google Workspace, Claude, ChatGPT and Claude Code, spreadsheets and "
             "presentations."),
            ("Other", "based in Athens; valid driver's license and reliable vehicle; available to "
             "travel.")]),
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
