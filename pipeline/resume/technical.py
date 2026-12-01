"""Technical / applied-AI resume track. Same template as the retail and
professional resumes; adds a SELECTED SYSTEMS section (portfolio).
Add a new entry to VARIANTS to tailor for another posting, then rerun."""
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
from reportlab.lib.colors import HexColor
from reportlab.lib.enums import TA_CENTER, TA_RIGHT
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle

from pipeline.config import PROFILE, contact_line, output_dir

OUTDIR = None  # set by whoever renders (build_all or a variants module)
DARK = HexColor("#000000")
styles = getSampleStyleSheet()

name_style = ParagraphStyle("Name", parent=styles["Normal"], fontName="Times-Bold",
    fontSize=19, textColor=DARK, alignment=TA_CENTER, spaceAfter=2, leading=22)
contact_style = ParagraphStyle("Contact", parent=styles["Normal"], fontName="Times-Roman",
    fontSize=10.5, textColor=DARK, alignment=TA_CENTER, spaceAfter=2, leading=13)
section_style = ParagraphStyle("Section", parent=styles["Normal"], fontName="Times-Bold",
    fontSize=10.5, textColor=DARK, spaceBefore=5, spaceAfter=1, leading=12)
org_left = ParagraphStyle("OrgL", parent=styles["Normal"], fontName="Times-Bold",
    fontSize=10, textColor=DARK, leading=12)
loc_right = ParagraphStyle("LocR", parent=styles["Normal"], fontName="Times-Bold",
    fontSize=10, textColor=DARK, leading=12, alignment=TA_RIGHT)
title_left = ParagraphStyle("TitL", parent=styles["Normal"], fontName="Times-Italic",
    fontSize=10, textColor=DARK, leading=12)
date_right = ParagraphStyle("DateR", parent=styles["Normal"], fontName="Times-Italic",
    fontSize=10, textColor=DARK, leading=12, alignment=TA_RIGHT)
body_style = ParagraphStyle("Body", parent=styles["Normal"], fontName="Times-Roman",
    fontSize=10, textColor=DARK, leading=12.4)
bullet_style = ParagraphStyle("Bullet", parent=styles["Normal"], fontName="Times-Roman",
    fontSize=10, textColor=DARK, leading=12.4, leftIndent=18, bulletIndent=7, spaceAfter=1)


DEFAULT_EXP = {
    "vs": [
        ("Problem to Production",
         "Took four bets - three US go-to-market plays and an SME back-office "
         "automation offer for Singapore - from a one-line goal to running systems, "
         "killing each on live data rather than sunk cost."),
        ("Sole Owner",
         "Owned architecture, budgets ($0 starting capital) and upkeep with nobody "
         "reviewing the design; kept decisions and system state in a documented "
         "handoff system across 30+ working sessions."),
    ],
    "web": [
        ("Shipped for Clients",
         "Sold two custom websites to local businesses by cold call and delivered both "
         "- scope, build and revisions - to paying clients."),
    ],
    "gd": [
        ("Business Context",
         "front-line, CRM-driven sales - I see daily the manual follow-up work agents "
         "should absorb."),
    ],
}


def build(out_path, summary, systems, skills_lines,
          systems_title="SELECTED SYSTEMS", exp=None, pre_exp=None, post_exp=None,
          email=None, education=None):
    """pre_exp / post_exp: extra roles as (org, location, title, dates, [(label, text)])
    rendered before VS Digital / after Great Day. Set exp["gd"] to None to leave Great Day off.
    education: optional list of (org, location, title, dates); omit for the default block."""
    exp = {**DEFAULT_EXP, **(exp or {})}
    story = []

    def bullet(label, text):
        story.append(Paragraph(
            f"<bullet>&bull;</bullet><b>{label}:</b> {text}", bullet_style))

    def section(title):
        story.append(Paragraph(title, section_style))
        story.append(HRFlowable(width="100%", thickness=0.7, color=DARK,
                                spaceBefore=0, spaceAfter=3))

    def header_row(left, right, lstyle, rstyle):
        t = Table([[Paragraph(left, lstyle), Paragraph(right, rstyle)]],
                  colWidths=[4.55 * inch, 2.55 * inch])
        t.setStyle(TableStyle([
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0),
            ("TOPPADDING", (0, 0), (-1, -1), 0), ("BOTTOMPADDING", (0, 0), (-1, -1), 1)]))
        story.append(t)

    story.append(Paragraph(PROFILE["name"], name_style))
    story.append(Paragraph(
        contact_line(email), contact_style))
    story.append(Spacer(1, 3))

    section("SUMMARY")
    story.append(Paragraph(summary, body_style))

    section(systems_title)
    for label, stack, text in systems:
        bullet(f"{label}</b> <i>({stack})</i><b>", text)

    def entry(org, loc, title, dates, bullets):
        header_row(org, loc, org_left, loc_right)
        header_row(title, dates, title_left, date_right)
        for label, text in bullets:
            bullet(label, text)
        story.append(Spacer(1, 1))

    section("EXPERIENCE")
    for e in pre_exp or []:
        entry(*e)
    header_row("VS Digital", "Remote", org_left, loc_right)
    header_row("Founder &amp; Operator", "Jan 2026 - Present", title_left, date_right)
    for label, text in exp["vs"]:
        bullet(label, text)
    story.append(Spacer(1, 1))

    header_row("Direct Sales - Website Development", "Independent", org_left, loc_right)
    header_row("Builder &amp; Seller", "2026", title_left, date_right)
    for label, text in exp["web"]:
        bullet(label, text)
    story.append(Spacer(1, 1))

    if exp["gd"]:
        header_row("Great Day Improvements", "Athens, GA", org_left, loc_right)
        header_row("Design Consultant / Sales Representative", "Sep 2026 - Oct 2026",
                   title_left, date_right)
        for label, text in exp["gd"]:
            bullet(label, text)
    if post_exp:
        story.append(Spacer(1, 1))
        for e in post_exp:
            entry(*e)

    section("EDUCATION")
    if education:
        for i, (org, loc, title, dates) in enumerate(education):
            if i:
                story.append(Spacer(1, 2))
            header_row(org, loc, org_left, loc_right)
            header_row(title, dates, title_left, date_right)
    else:
        header_row("Blinn College", "Online", org_left, loc_right)
        header_row("Associate of Arts, Business Administration", "Expected May 2027",
                   title_left, date_right)
        story.append(Spacer(1, 2))
        header_row("Texas A&amp;M University", "College Station, TX", org_left, loc_right)
        header_row("Finance Coursework; peer tutor in calculus, chemistry, biology and physics",
                   "Aug 2023 - Dec 2025", title_left, date_right)

    section("SKILLS")
    for label, text in skills_lines:
        story.append(Paragraph(f"<b>{label}:</b> {text}", body_style))
        story.append(Spacer(1, 2))

    doc = SimpleDocTemplate(
        OUTDIR + out_path, pagesize=letter,
        leftMargin=0.7 * inch, rightMargin=0.7 * inch,
        topMargin=0.42 * inch, bottomMargin=0.38 * inch,
        title=PROFILE["name"] + " - Resume", author=PROFILE["name"])
    doc.build(story)
    print("wrote", out_path)


SYSTEMS_CORE = [
    ("Lead Data Pipeline", "Python, Serper, Apify, Claude API",
     "Discover, filter, verify, enrich, send and follow-up pipeline, ~15K lines across "
     "50+ scripts. Pulled 3,000+ businesses from Maps/search APIs and Apify, reconciling "
     "records across sources with custom fuzzy matching and ground-truth checks."),
    ("AI Verification Layer", "Claude Haiku + Sonnet",
     "LLM checks at pipeline checkpoints (name validity, email-business match, lead "
     "scoring, pre-send copy review), routing fast checks to Haiku and copy review to "
     "Sonnet at ~$0.01 per 60 records."),
    ("Multi-Agent Simulation Engine", "Gemini, Groq, OpenAI-compatible APIs",
     "A prompt-architect layer writes the brief and rubric, role-played agents play "
     "each plan out step by step, an adjudicator scores results; provider failover "
     "around rate limits and resumable JSON state."),
    ("Outreach Engine", "Python SMTP/IMAP, launchd",
     "Multi-inbox sender with per-inbox caps, jittered rate limits, IMAP bounce "
     "scanning, JSON logs and scheduled follow-ups with reply threading; SPF/DKIM/DMARC "
     "on 3 domains. ~1,500 emails across 50+ metros."),
    ("Demo-Site Generator + Tracking", "Cloudflare Pages, Workers, KV",
     "Generated and deployed 800+ per-prospect sites via Wrangler; KV visit tracking "
     "plus a JS beacon separating human from bot traffic (ASN, dwell time, user agent) "
     "to trigger same-day calls."),
    ("Document Automation", "Claude Code, Python, openpyxl",
     "Turns a job description into an ATS-tuned resume and tracks every "
     "application - in daily use."),
]

VARIANTS = {
    "Vihaan_Sheth_Professional_Upstream.pdf": dict(
        summary=(
            "Builder who ships AI automation end to end. Over the past year I have "
            "designed, built with Claude Code and run production systems for my own "
            "ventures - multi-source data pipelines, Claude-powered verification, and "
            "multi-agent simulations across Claude, Gemini and Groq. Best handed a vague "
            "business problem: scope it, choose the model and tooling on cost and fit, "
            "ship it, own it. Currently in front-line sales, so I know first-hand where "
            "the manual work hides."),
        systems=SYSTEMS_CORE,
        skills_lines=[
            ("AI / LLM", "Claude API (Haiku, Sonnet), Claude Code and MCP, Gemini, Groq / "
             "OpenAI-compatible APIs, prompt and context engineering, multi-agent design, "
             "LLM evaluation, model selection on cost, latency and fit."),
            ("Automation &amp; Data", "Python (requests, pandas, BeautifulSoup, openpyxl, "
             "smtplib/imaplib), REST APIs, n8n, Apify, Serper, scheduled jobs (launchd), "
             "error handling and logging, cross-source data extraction and reconciliation."),
            ("Infrastructure", "Cloudflare Pages/Workers/KV, Wrangler, DNS/SSL, SPF/DKIM/DMARC, "
             "Bash, JavaScript, HTML/CSS."),
        ]),

    # GTM engineering track (outbound + AI). Clay deliberately absent until he's used it.
    "Vihaan_Sheth_Professional_BuyerSight.pdf": dict(
        summary=(
            "GTM builder who runs outbound end to end - targeting, list building, "
            "enrichment, AI research and personalization, copy, sending infrastructure "
            "and iteration. In 2026 I built and ran my own outbound engine: scraping Google "
            "Maps and search data through Serper and Apify, personalizing with Claude, "
            "sending from authenticated multi-inbox domains, and killing or scaling "
            "campaigns on reply and meeting data. Now in commission-only sales, so I write "
            "outbound for the person who has to close it."),
        systems_title="OUTBOUND SYSTEMS",
        systems=[
            ("List Building + Enrichment", "Serper Google Maps, Apify, Python",
             "Pulled 3,000+ businesses across 40+ metros from Maps and search data, then "
             "filtered chains, found and verified emails, and reconciled records across "
             "sources with custom fuzzy matching - ~15K lines across 50+ scripts."),
            ("AI Research + Personalization", "Claude API",
             "Prompted Claude to extract services, contacts and pitch angles from scraped "
             "pages, score each lead and review every email before send - Haiku for fast "
             "checks, Sonnet for copy - at ~$0.01 per 60 prospects."),
            ("Sending + Deliverability", "Zoho SMTP, Python, launchd",
             "3 authenticated domains (SPF/DKIM/DMARC), round-robin inboxes, per-inbox "
             "caps, jittered sends, IMAP bounce scanning and threaded day-2/7/14/21 "
             "follow-ups; ~1,500 personalized emails sent."),
            ("Landing Pages + Intent Signals", "Cloudflare Pages, KV",
             "800+ per-prospect demo pages; tracked real visits behind a bot filter (ASN, "
             "dwell time, user agent) and called engaged viewers within 2 hours."),
            ("Copy Variant Generator", "Claude Sonnet",
             "Turns a competitor hook into 3 scene-by-scene ad-script variants for testing."),
        ],
        exp={
            "vs": [
                ("Campaigns",
                 "Ran cold outbound to med spas, home-service trades and local SMBs - "
                 "wrote the offers, copy and sequences, and booked discovery calls and "
                 "closed paid deals from fully cold lists with no brand behind me."),
                ("Experiments",
                 "Tested ICP, offer and channel (email, phone, door-to-door) against live "
                 "reply and meeting data; killed three campaigns on the numbers and logged "
                 "every hypothesis, result and decision in a running playbook."),
            ],
            "web": [
                ("Cold Closing",
                 "200+ cold dials to local trades, handling objections live; closed two "
                 "$500 website builds with no warm intros and delivered both."),
            ],
            "gd": [
                ("Closing Side",
                 "commission-only consultative sales on a CRM-driven lead flow - I know "
                 "what reps need from the meetings GTM books."),
            ],
        },
        skills_lines=[
            ("Outbound &amp; GTM", "cold email copy and sequencing, ICP and offer testing, "
             "list building, multi-channel outreach (email, phone, door-to-door), campaign "
             "analysis, CRM tracking, Instantly (list import, custom variables)."),
            ("Data &amp; Enrichment", "Serper (Google Maps, search), Apify, web scraping "
             "(BeautifulSoup), email finding and verification, dedupe and fuzzy matching, "
             "Python, pandas, Excel."),
            ("AI &amp; Deliverability", "Claude API and Claude Code, Gemini, prompt "
             "engineering for research and personalization; SPF/DKIM/DMARC, inbox "
             "rotation, send caps, bounce handling."),
        ]),
}

# Convoso (Woodland Hills, CA) - SDR, Outbound. Real dates only; outbound proof carries the gap.
VARIANTS["Vihaan_Sheth_Professional_Convoso.pdf"] = dict(
    summary=(
        "Outbound-first seller who builds his own pipeline from zero. In 2026 I started my own "
        "business with no leads, no brand and no budget, built every target list myself, and ran "
        "cold calls, cold email and follow-up cadences to book discovery calls and close paying "
        "clients. I research accounts before I reach out, test messaging against real reply data, "
        "and keep every touch tracked so nothing falls through. Comfortable opening a conversation "
        "with someone who isn't expecting the call."),
    systems_title="OUTBOUND PROSPECTING",
    systems=[
        ("Self-Sourced Target Lists", "Google Maps and search data, Apify, Python",
         "Built and owned lists of 3,000+ businesses across 40+ metros with no assigned queue - "
         "researched each account, found the decision-maker and verified contact details before "
         "the first touch."),
        ("High-Volume Cold Calling", "phone",
         "200+ cold dials to business owners who weren't expecting the call - opened, handled "
         "objections live, and converted conversations into booked discovery calls."),
        ("Multi-Touch Cadences", "email, phone, in person",
         "Ran ~1,500 personalized cold emails with day 2/7/14/21 follow-ups, paired with calls "
         "and door-to-door visits, from 3 authenticated sending domains."),
        ("Messaging Tests", "reply and meeting data",
         "Tested ICP, offer and channel against live results; killed three campaigns on the numbers "
         "and doubled down on what booked meetings, logging every hypothesis and result."),
        ("Account Research with AI", "Claude API",
         "Used AI to pull services, contacts and pitch angles from each prospect's site and score "
         "leads before outreach, so every first touch was specific to the account."),
    ],
    exp={
        "vs": [
            ("Pipeline from Zero",
             "Generated all of my own pipeline - no inbound, referrals or warm intros - across med "
             "spas, home-service trades and local businesses."),
            ("Tracking &amp; Follow-Up",
             "Tracked every lead, touch, reply and next step in a running pipeline sheet so no "
             "follow-up slipped."),
        ],
        "web": [
            ("Cold to Closed",
             "Closed two $500 website builds from fully cold calls, then delivered both to paying "
             "clients."),
        ],
        "gd": [
            ("Consultative Sales",
             "trained in a structured in-home sales process - needs discovery, presentation, "
             "objection handling and asking for the close - on a CRM-driven lead flow"),
        ],
    },
    skills_lines=[
        ("Prospecting", "cold calling, cold email copy and sequencing, door-to-door, account "
         "research, list building, ICP qualification, objection handling, meeting booking and "
         "hand-off, follow-up discipline."),
        ("Tools", "CRM pipeline tracking, Instantly, Google Workspace, Excel; Claude and AI research "
         "tools; Python for list building. Quick to learn Salesforce, Outreach and Gong."),
        ("Other", "professional on video and phone; quiet home setup for calls; open to travel for "
         "company events."),
    ])

# Criteria Corp (remote US) - SDR, ABM + intent data + inbound qualification.
_CV = VARIANTS["Vihaan_Sheth_Professional_Convoso.pdf"]
VARIANTS["Vihaan_Sheth_Professional_Criteria.pdf"] = dict(
    summary=(
        "Account-focused seller who researches before reaching out. In 2026 I started my own business "
        "with no leads or brand, built every target list myself, found the decision-maker at each "
        "account, and ran multi-channel cadences - phone, email and in person - to book discovery "
        "calls and close paying clients. I act on buying signals fast, write my own outreach "
        "templates and sequences, qualify every reply before it takes up anyone's time, and keep "
        "clean records of every touch."),
    systems_title="PROSPECTING &amp; PIPELINE",
    systems=[
        ("Account Research", "Google Maps and search data, Claude API",
         "Built target lists of 3,000+ businesses, profiled each account and its decision-maker, "
         "and used AI to pull services, pain points and pitch angles so every first touch was "
         "specific to the account."),
        ("Acting on Intent Signals", "Cloudflare, custom tracking",
         "Sent prospects a personalized demo page, tracked real visits behind a bot filter, and "
         "called engaged viewers within 2 hours while interest was high."),
        _CV["systems"][2],
        ("Cadences &amp; Templates", "reply and meeting data",
         "Wrote my own email templates and sequences, tested offer and messaging against live reply "
         "and meeting data, and cut three campaigns that didn't convert."),
        ("Qualifying Replies", "phone, email",
         "Answered prospect questions, qualified fit and budget, and booked calls only with "
         "prospects worth the time."),
    ],
    exp=_CV["exp"],
    skills_lines=[
        ("Prospecting", "account-based research, buyer and persona profiling, cold calling, cold "
         "email copy and sequencing, inbound qualification, intent-signal follow-up, objection "
         "handling, meeting booking and hand-off."),
        ("Tools", "CRM pipeline tracking, Instantly, Google Workspace, Excel; Claude and AI research "
         "tools; Python for list building. Quick to learn Salesforce, ZoomInfo, LinkedIn Sales "
         "Navigator and Gong."),
        ("Other", "professional on video and phone; quiet home setup for remote work; strong "
         "written communication."),
    ])

def build_all(only=None):
    """Render the named technical variants into output/technical/. Returns the file paths."""
    global OUTDIR
    OUTDIR = output_dir("technical")
    paths = []
    for fn, v in VARIANTS.items():
        if only and fn not in only:
            continue
        build(fn, v["summary"], v["systems"], v["skills_lines"],
              v.get("systems_title", "SELECTED SYSTEMS"), v.get("exp"))
        paths.append(OUTDIR + fn)
    return paths


if __name__ == "__main__":
    build_all()
