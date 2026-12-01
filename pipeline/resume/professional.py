from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
from reportlab.lib.colors import HexColor
from reportlab.lib.enums import TA_CENTER, TA_RIGHT
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle

from pipeline.config import PROFILE, contact_line, output_dir

OUTDIR = None  # set by build_all
DARK = HexColor("#000000")
styles = getSampleStyleSheet()

name_style = ParagraphStyle("Name", parent=styles["Normal"], fontName="Times-Bold",
    fontSize=19, textColor=DARK, alignment=TA_CENTER, spaceAfter=2, leading=22)
contact_style = ParagraphStyle("Contact", parent=styles["Normal"], fontName="Times-Roman",
    fontSize=10.5, textColor=DARK, alignment=TA_CENTER, spaceAfter=2, leading=13)
section_style = ParagraphStyle("Section", parent=styles["Normal"], fontName="Times-Bold",
    fontSize=10.5, textColor=DARK, spaceBefore=6, spaceAfter=1, leading=12)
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


def build(out_path, summary, skills_lines):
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
        contact_line(), contact_style))
    story.append(Spacer(1, 4))

    section("SUMMARY")
    story.append(Paragraph(summary, body_style))

    section("EXPERIENCE")
    header_row("VS Digital", "Remote", org_left, loc_right)
    header_row("Founder &amp; Operator", "Jan 2026 - Present", title_left, date_right)
    bullet("Full-Stack Build",
           "Built prospect research, ICP filtering, deliverability infrastructure, "
           "personalized landing pages, and sequenced follow-up myself - learning "
           "where each layer breaks first is what taught me what moves conversion.")
    bullet("Sales",
           "Closed deals directly and got told no far more often, which taught me to "
           "treat an objection as information about targeting or offer, not a "
           "personal reaction.")
    bullet("Iteration",
           "Ran three self-funded outbound experiments in parallel, killing each on "
           "live data rather than sunk cost - every one produced a specific, "
           "transferable insight about a market or channel.")
    story.append(Spacer(1, 2))

    header_row("SME Automation Services (Singapore)", "Remote", org_left, loc_right)
    header_row("Founder", "2026 - Present", title_left, date_right)
    bullet("Market Research",
           "Spent two months on primary research - forum threads, operator "
           "interviews, labor-market economics - to find a segment I could serve "
           "better than existing options.")
    bullet("Thesis",
           "Identified SMEs caught between rising local wages and unaffordable "
           "foreign hires, underserved by both SaaS and offshore BPO, by analyzing "
           "Singapore's work-pass framework and quota structure.")
    bullet("Execution",
           "Built the sourcing pipeline, qualification framework, and outreach "
           "cadence from scratch; iterating on messaging and ICP filters as replies "
           "come in.")
    story.append(Spacer(1, 2))

    header_row("Direct Sales - Website Development", "Independent", org_left, loc_right)
    header_row("Cold Calling", "2026", title_left, date_right)
    bullet("Cold Closing",
           "Sold custom websites to local blue-collar businesses by phone - closed "
           "two full-price builds at $500 each, with no referrals or warm intros.")
    bullet("Lesson",
           "Learned that a specific, useful offer to the right person beats a "
           "polished pitch to anyone who will listen.")
    story.append(Spacer(1, 2))

    header_row("Walmart Supercenter", "Murphy, TX", org_left, loc_right)
    header_row("Cashier", "Summer 2024", title_left, date_right)
    bullet("Composure",
           "High-volume, face-to-face customer service; learned to stay steady "
           "during peak-hour chaos and read people quickly - habits that carried "
           "into sales.")

    section("EDUCATION")
    header_row("Blinn College", "Online (Distance)", org_left, loc_right)
    header_row("Associate of Arts, Business Administration", "Expected May 2027",
               title_left, date_right)
    story.append(Paragraph(
        "Completing AA fully online; schedule flexes around work, no geographic "
        "constraint.", body_style))
    story.append(Spacer(1, 2))
    header_row("Texas A&amp;M University - Mays Business School", "College Station, TX",
               org_left, loc_right)
    header_row("Finance Coursework", "Aug 2023 - Dec 2025", title_left, date_right)
    story.append(Paragraph(
        "Transferred to Blinn for financial reasons. Coursework in Biology (BIOL 111) "
        "and Chemistry (CHEM 119); tutored peers in calculus, chemistry, biology, "
        "and physics.", body_style))

    section("SKILLS")
    for label, text in skills_lines:
        story.append(Paragraph(f"<b>{label}:</b> {text}", body_style))
        story.append(Spacer(1, 2))

    doc = SimpleDocTemplate(
        OUTDIR + out_path, pagesize=letter,
        leftMargin=0.75 * inch, rightMargin=0.75 * inch,
        topMargin=0.55 * inch, bottomMargin=0.45 * inch,
        title=PROFILE["name"] + " - Resume", author=PROFILE["name"])
    doc.build(story)
    print("wrote", out_path)


SUMMARY_BASE = (
    "Self-taught operator who learns by building. Started multiple B2B ventures from "
    "zero, closed real deals through cold outreach, and iterate fast when the data "
    "says something isn't working. Comfortable in unfamiliar territory - I take on "
    "problems I don't fully understand yet and figure them out through direct "
    "customer contact, hands-on technical work, and honest feedback loops. Currently "
    "completing a business degree online while running outbound to Singapore SMEs.")

SUMMARY_SALES = (
    "Entrepreneurial sales operator who learns by doing. Built B2B outbound programs "
    "from zero - cold email, cold calling, and door-to-door - and closed real deals "
    "with no brand or warm leads behind me. I treat rejection as data, iterate fast, "
    "and want to bring that persistence into a role where a strong product does part "
    "of the work of closing. Currently completing a business degree online.")

SKILLS_BASE = [
    ("Sales & Outreach", "cold email, cold calling, door-to-door prospecting, live "
     "objection handling, multi-channel follow-up, CRM tracking, ICP development."),
    ("Technical", "Python, HTML/CSS, JavaScript basics, Cloudflare Pages, SMTP "
     "deliverability (SPF/DKIM/DMARC), n8n automation, Claude/GPT API for extraction "
     "and personalization, Serper and Apify for lead sourcing."),
    ("Personal", "fast learner, comfortable with rejection and ambiguity; valid "
     "driver's license and reliable vehicle; available for travel and non-standard hours."),
]

SKILLS_SALES = [
    ("Sales & Go-to-Market", "B2B prospecting, cold calling and cold email, "
     "door-to-door outreach, live objection handling, pipeline and follow-up cadence, "
     "closing, CRM tracking, ICP and territory development, quota-driven mindset."),
    ("Communication", "phone, email, and in-person; comfortable with decision-makers "
     "and owners; fast rapport-building; calm under pressure."),
    ("Technical & Other", "Microsoft Office, CRM tools, basic automation and data "
     "analysis; valid driver's license and reliable vehicle; available for travel "
     "and non-standard hours; 21+."),
]

BASE_VARIANTS = {
    "Vihaan_Sheth_Professional.pdf": (SUMMARY_BASE, SKILLS_BASE),
    "Vihaan_Sheth_Professional_Sales.pdf": (SUMMARY_SALES, SKILLS_SALES),
}

# ---- Per-dealership tailored sales resumes (ATS-tuned to each JD) ----
DEALERS = {
 "Vihaan_Sheth_Professional_JimmyBritt.pdf": (
    "Motivated, coachable communicator looking to launch an automotive sales "
    "career. Built B2B outbound programs from zero - working internet leads by "
    "phone, text, and email, following up relentlessly, and closing deals with no "
    "brand behind me. Comfortable with CRM and digital tools, energized by goals "
    "and income potential, and ready to learn a proven sales process.",
    [("Internet & Phone Sales", "responding fast to internet leads, phone/text/"
      "email/video outreach, appointment setting, consistent follow-up, "
      "relationship-building, product knowledge (quick to learn)."),
     ("Tools & Process", "CRM lead and activity tracking, digital retailing tools, "
      "Microsoft Office; coachable and process-driven."),
     ("Personal", "goal- and income-motivated, high energy, dependable; valid "
      "driver's license and reliable vehicle; available weekends and evenings.")]),

 "Vihaan_Sheth_Professional_AthensChevrolet.pdf": (
    "Driven, sales-minded communicator with hands-on outbound sales experience, "
    "seeking an automotive sales role. Built and ran B2B outreach from zero, closed "
    "deals cold, and managed leads and follow-up in a CRM. Goal-oriented, "
    "customer-focused, and comfortable in a fast-paced dealership environment.",
    [("Automotive Sales Skills", "prospecting and lead follow-up (phone/text/email/"
      "internet), relationship-building, negotiation, needs assessment, meeting and "
      "exceeding sales goals, customer retention."),
     ("Tools", "CRM lead and activity management, Microsoft Office."),
     ("Personal", "self-motivated and dependable; valid driver's license and clean "
      "driving record; available a flexible schedule including weekends.")]),

 "Vihaan_Sheth_Professional_JeffersonFord.pdf": (
    "Outbound-focused communicator with real cold-calling and closing experience, "
    "seeking an automotive sales role. Comfortable making outbound calls, building "
    "rapport fast, and maintaining customer relationships and referrals. Strong "
    "phone presence, organized, and quick to learn dealership software.",
    [("Sales & Phone", "outbound calling, strong phone presence, rapport and "
      "referral building, customer relationship management, multitasking."),
     ("Tools", "Microsoft Outlook and Excel; quick to learn Reynolds & Reynolds "
      "and dealership CRM."),
     ("Personal", "motivated team player; valid driver's license and reliable "
      "vehicle; available full-time including weekends.")]),

 "Vihaan_Sheth_Professional_ExoticLuxury.pdf": (
    "Customer-focused, coachable communicator looking to grow into luxury "
    "automotive sales. Built B2B outreach from zero, closed deals cold, and kept a "
    "pipeline organized in a CRM. Strong interpersonal skills, a genuine drive to "
    "help people, and eagerness to learn high-end product and process.",
    [("Sales & Client Care", "consultative selling, test-drive and product "
      "presentation (quick to learn inventory), pipeline follow-up (phone/text/"
      "email/digital), relationship-building, referrals and repeat business."),
     ("Tools", "CRM pipeline tracking, Microsoft Office."),
     ("Personal", "customer-service and direct-sales background, coachable and "
      "goal-driven; valid driver's license and clean driving record.")]),

 "Vihaan_Sheth_Professional_GreatDay.pdf": (
    "High-energy, relationship-driven closer seeking an in-home sales consultant "
    "role. Built trust with strangers and closed deals through direct face-to-face "
    "and phone outreach - and I will do it with warm, pre-set leads and a proven "
    "presentation. Motivated by uncapped commission and comfortable adapting to a "
    "flexible schedule.",
    [("In-Home & Consultative Sales", "in-home presentations, building trust fast, "
      "needs assessment, educating customers, negotiating and closing, following a "
      "proven sales process."),
     ("Edge", "comfortable in unfamiliar, high-stakes situations - cold outreach "
      "and door-to-door; warm, pre-set leads are a step up."),
     ("Personal", "goal- and income-motivated, self-driven, adaptable schedule; "
      "valid driver's license and reliable transportation.")]),
}


def build_all(only=None):
    """Render the base and per-dealership variants into output/professional/."""
    global OUTDIR
    OUTDIR = output_dir("professional")
    paths = []
    for fn, (summ, sk) in {**BASE_VARIANTS, **DEALERS}.items():
        if only and fn not in only:
            continue
        build(fn, summ, sk)
        paths.append(OUTDIR + fn)
    return paths


if __name__ == "__main__":
    build_all()
