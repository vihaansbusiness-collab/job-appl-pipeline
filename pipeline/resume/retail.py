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
    fontSize=10.5, textColor=DARK, spaceBefore=6, spaceAfter=1, leading=12)
org_left = ParagraphStyle("OrgL", parent=styles["Normal"], fontName="Times-Bold",
    fontSize=10, textColor=DARK, leading=12.2)
loc_right = ParagraphStyle("LocR", parent=styles["Normal"], fontName="Times-Bold",
    fontSize=10, textColor=DARK, leading=12.2, alignment=TA_RIGHT)
title_left = ParagraphStyle("TitL", parent=styles["Normal"], fontName="Times-Italic",
    fontSize=10, textColor=DARK, leading=12.2)
date_right = ParagraphStyle("DateR", parent=styles["Normal"], fontName="Times-Italic",
    fontSize=10, textColor=DARK, leading=12.2, alignment=TA_RIGHT)
body_style = ParagraphStyle("Body", parent=styles["Normal"], fontName="Times-Roman",
    fontSize=10, textColor=DARK, leading=12.4)
bullet_style = ParagraphStyle("Bullet", parent=styles["Normal"], fontName="Times-Roman",
    fontSize=10, textColor=DARK, leading=12.4, leftIndent=18, bulletIndent=7, spaceAfter=1)


DEFAULT_SUMMARY = (
    "Dependable, people-first worker who learns fast and takes ownership. I started and run "
    "my own small web business - built the product, sold it by phone, and handled every "
    "customer myself - and I bring that same work ethic, organization, and calm under "
    "pressure to every shift.")

DEFAULT_EXP = {
    "vs": [
        ("Built the Product", "Built 800+ personalized website samples for local businesses "
         "and ran the hosting, tools, and email setup myself."),
        ("Sales &amp; Customer Contact", "Reached 1,500+ local business owners by email and "
         "phone, answered their questions, and closed two website builds at $500 each with no "
         "referrals or warm leads."),
        ("Organization", "Tracked 3,000+ business leads, follow-ups, and replies in spreadsheets "
         "so nothing fell through the cracks."),
        ("Self-Taught", "Taught myself Python, web hosting, and AI tools to automate repetitive "
         "work and run the whole business solo on almost no budget."),
    ],
    "sme": [
        ("Research", "Spent two months researching an overseas market - owner forums, "
         "conversations with operators, and local labor rules - to find a problem worth solving."),
        ("Planning &amp; Outreach", "Built the lead list, qualification checklist, and outreach "
         "plan from scratch, and adjust the messaging as replies come in."),
    ],
    "rvr": None,  # family real estate work - only on resumes that set it
    "walmart": [
        ("High-Volume Service", "Ran the register through busy summer shifts and kept lines "
         "moving during peak hours."),
        ("Stocking &amp; Freight", "Restocked shelves and moved product, regularly lifting boxes "
         "up to 50 lbs."),
        ("Accuracy", "Counted items and caught pricing and inventory mistakes before they "
         "became problems."),
        ("Training", "Showed new hires how the register and stocking process worked."),
    ],
    "move_in": [
        ("Loading &amp; Unloading", "Unloaded trucks and moved furniture and supplies during "
         "peak move-in week."),
        ("Organization", "Loaded and staged carts to keep move-in running quickly and orderly."),
        ("Equipment", "Used hand trucks and dollies to move heavy loads safely."),
    ],
    "tutor": [
        ("Student Support", "Helped classmates work through tough STEM material and prep for "
         "exams, explaining concepts in plain terms until they clicked."),
    ],
}


def build(story, out_path, skills_work, skills_tech, skills_other, exp=None,
          summary=DEFAULT_SUMMARY):
    """exp: override bullets per job (vs / sme / rvr / walmart / move_in / tutor); set a key to
    [] or None to leave that job off."""
    exp = {**DEFAULT_EXP, **(exp or {})}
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
            ("LEFTPADDING", (0, 0), (-1, -1), 0),
            ("RIGHTPADDING", (0, 0), (-1, -1), 0),
            ("TOPPADDING", (0, 0), (-1, -1), 0),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 1)]))
        story.append(t)

    story.append(Paragraph(PROFILE["name"], name_style))
    story.append(Paragraph(
        contact_line(), contact_style))
    story.append(Spacer(1, 2))

    section("SUMMARY")
    story.append(Paragraph(summary, body_style))

    section("EXPERIENCE")
    jobs = [
        ("vs", "VS Digital - Web Design &amp; Sales", "Remote", "Owner / Operator",
         "Jan 2026 - Present"),
        ("sme", "SME Automation Services (Singapore)", "Remote",
         "Market Research &amp; Outreach", "2026 - Present"),
        ("rvr", "RVR Property Management", "Dallas, TX",
         "Real Estate &amp; Property Management Assistant (Part-Time)", "2023 - 2025"),
        ("walmart", "Walmart Supercenter", "Murphy, TX", "Cashier", "Summer 2024"),
        ("move_in", "Campus Housing Move-In Crew", "College Station, TX",
         "Seasonal Crew Member", "Aug 2024 - Sep 2024"),
        ("tutor", "Peer Tutor", "College Station, TX",
         "Calculus, Chemistry, Biology &amp; Physics", ""),
    ]
    shown = [j for j in jobs if exp.get(j[0])]
    for i, (key, org, loc, title, dates) in enumerate(shown):
        header_row(org, loc, org_left, loc_right)
        header_row(title, dates, title_left, date_right)
        for label, text in exp[key]:
            bullet(label, text)
        if i < len(shown) - 1:
            story.append(Spacer(1, 3))

    section("SKILLS")
    story.append(Paragraph(f"<b>Work:</b> {skills_work}", body_style))
    story.append(Spacer(1, 2))
    story.append(Paragraph(f"<b>Technical:</b> {skills_tech}", body_style))
    story.append(Spacer(1, 2))
    story.append(Paragraph(f"<b>Other:</b> {skills_other}", body_style))

    section("EDUCATION")
    header_row("Blinn College (Online) - Business Administration", "In Progress",
               body_style, date_right)
    header_row("Texas A&amp;M University - Finance Coursework", "2023 - 2025",
               body_style, date_right)

    doc = SimpleDocTemplate(
        OUTDIR + out_path, pagesize=letter,
        leftMargin=0.7 * inch, rightMargin=0.7 * inch,
        topMargin=0.5 * inch, bottomMargin=0.45 * inch,
        title=PROFILE["name"] + " - Resume", author=PROFILE["name"])
    doc.build(story)
    print("wrote", out_path)


OTHER_BASE = ("Valid driver's license and reliable personal vehicle; can pass a "
              "background check and pre-employment drug screening;")

VARIANTS = {
    "Vihaan_Sheth_Resume.pdf": dict(
        skills_work="Customer service, cash handling, stocking and inventory, "
        "lifting and moving 50-70 lbs, fast-paced physical work.",
        skills_tech="Microsoft Office (Word, Excel, PowerPoint), basic computer, "
        "spreadsheet, and web tools.",
        skills_other=OTHER_BASE + " available full-time, nights, weekends, and overtime."),

    "Vihaan_Sheth_Resume_Warehouse.pdf": dict(
        skills_work="Order picking and packing, loading and unloading trailers, "
        "inventory accuracy and quality checks, warehouse equipment, comfortable "
        "working at heights, lifting and moving 50-70 lbs, attention to detail, "
        "time management.",
        skills_tech="Handheld / RF scanners (willing to train), forklift and pallet "
        "jack (willing to certify), Microsoft Office, basic computer.",
        skills_other=OTHER_BASE + " available full-time, day and night shifts, "
        "weekends, and overtime."),

    "Vihaan_Sheth_Resume_WarehouseOps.pdf": dict(
        skills_work="Warehouse operations, order flow and labor allocation, training "
        "and coaching associates, standard operating procedures (SOPs), safety "
        "compliance, continuous improvement (Kaizen), problem-solving, attention to "
        "detail.",
        skills_tech="Microsoft Office (Excel, Word, Outlook), handheld / RF scanners, "
        "forklift and pallet jack (willing to certify), basic data tracking.",
        skills_other=OTHER_BASE + " available for flexible shifts including weekends, "
        "nights, and holidays; able to lift up to 49 lbs and stand 10-12 hours."),

    "Vihaan_Sheth_Resume_CustomerService.pdf": dict(
        skills_work="Customer service, inbound and outbound phone, email, and chat "
        "support, order processing, account and billing inquiries, active listening, "
        "problem-solving, product knowledge, conflict resolution.",
        skills_tech="Microsoft Office, multi-system navigation, CRM and ticketing "
        "tools (quick to learn), typing 40+ WPM, basic computer.",
        skills_other=OTHER_BASE + " open availability 7 days a week including "
        "weekends and evenings."),

    "Vihaan_Sheth_Resume_Uline_CustomOrders.pdf": dict(
        skills_work="Customer service, order processing and management, proof and "
        "artwork review, attention to detail, vendor coordination, phone and email "
        "support, problem-solving.",
        skills_tech="Microsoft Office; Adobe Illustrator and Photoshop (basic, eager "
        "to develop); spreadsheet and web tools.",
        skills_other=OTHER_BASE + " available full-time on-site, weekends as needed."),

    "Vihaan_Sheth_Resume_Retail.pdf": dict(
        skills_work="Customer service, cash handling, POS and checkout, self-checkout "
        "monitoring, stocking and inventory, sales floor support, loss-prevention "
        "awareness, fast, friendly, and accurate service.",
        skills_tech="Point-of-sale (POS) systems, Microsoft Office, basic computer.",
        skills_other=OTHER_BASE + " able to lift up to 50 lbs; available nights, "
        "weekends, and holidays."),

    "Vihaan_Sheth_Resume_VetClinic.pdf": dict(
        skills_work="Client and customer service, front-desk and reception support, "
        "appointment scheduling, phone and email communication, comfortable around "
        "animals, attention to detail, teamwork, calm under pressure.",
        skills_tech="Microsoft Office, scheduling and basic records software, basic "
        "computer; pre-health coursework in biology, chemistry, and physics.",
        skills_other=OTHER_BASE + " available flexible hours including weekends."),
}


FRONT_SELF = [
    ("Client Communication", "Talked with 1,500+ small-business owners by phone, email and in "
     "person, answered their questions, and kept up friendly, consistent follow-up."),
    ("Scheduling &amp; Follow-Up", "Set up calls with interested owners and kept a running "
     "follow-up calendar so every client heard back on time."),
    ("Organization", "Tracked 3,000+ leads, contact records and replies in spreadsheets so "
     "nothing slipped through."),
    ("Tech-Savvy", "Taught myself Python, web hosting and AI tools to build 800+ website "
     "samples and closed two builds at $500 each - I pick up new software fast."),
]
FRONT_TUTOR = [
    ("Clear Communication", "Explained tough biology, chemistry and physics material to "
     "classmates in plain terms - patient, clear and reassuring."),
]
FRONT_WALMART = [
    ("Customer Service", "Greeted and checked out a steady stream of customers through "
     "busy summer shifts, staying friendly and calm at peak hours."),
    ("Accuracy", "Handled cash and card payments accurately and caught pricing mistakes "
     "before they became problems."),
    ("Training", "Showed new hires how the register and checkout process worked."),
]
VARIANTS["Vihaan_Sheth_Resume_FrontOffice.pdf"] = dict(  # dental / ortho / eye doctor front desk
    skills_work="Front desk and check-in, appointment scheduling and reminders, answering phones, "
    "greeting patients, payment handling, calm and friendly communication, attention to detail.",
    skills_tech="Microsoft Office and Google Workspace, spreadsheets, website building, "
    "Python and AI tools; quick to learn practice software such as Dentrix or Eaglesoft.",
    skills_other="Pre-health coursework (biology, chemistry, physics); reliable and punctual; "
    "available full-time.",
    exp={"walmart": FRONT_WALMART, "move_in": None, "vs": FRONT_SELF, "tutor": FRONT_TUTOR})
VARIANTS["Vihaan_Sheth_Resume_Hotel.pdf"] = dict(  # hotel front desk / guest services
    skills_work="Guest check-in and check-out, reservations, answering phones, cash and card "
    "handling, resolving guest issues, recommending upgrades and local spots, calm under pressure.",
    skills_tech="Microsoft Office and Google Workspace, website building and AI tools; quick "
    "to learn property management systems such as Opera or OnQ.",
    skills_other="Reliable and punctual; available full-time; valid driver's license and "
    "reliable vehicle.",
    exp={"walmart": [
            ("Guest Service", "Greeted and helped a steady stream of customers through busy "
             "summer shifts, staying friendly and calm at peak hours."),
            ("Cash Handling", "Handled cash and card payments accurately at a busy register."),
            ("Problem Solving", "Resolved pricing issues and customer questions on the spot "
             "without escalating.")],
         "move_in": None,
         "vs": [FRONT_SELF[0],
                  ("Recommending Options", "Comfortable walking people through options and "
                   "suggesting upgrades - a habit from my sales work."),
                  FRONT_SELF[1]],
         "tutor": FRONT_TUTOR})

VARIANTS["Vihaan_Sheth_Resume_Nucraft.pdf"] = dict(  # Nucraft Dental Arts - Customer Service Rep
    skills_work="Customer service by phone, email and in person, multi-line phones, front desk "
    "and greeting visitors, calendar and case scheduling, filing and data entry, proofreading, "
    "troubleshooting customer issues, organization and time management.",
    skills_tech="Microsoft Office and Google Workspace, typing accuracy, strong computer skills; "
    "quick to learn dental lab case-management software.",
    skills_other="Reliable and punctual; available full-time, 40 hours per week.",
    exp={"walmart": FRONT_WALMART, "move_in": None,
         "vs": [FRONT_SELF[0],
                  ("Problem Solving", "Troubleshot website and account issues for clients and "
                   "explained fixes in plain terms."),
                  FRONT_SELF[1]],
         "tutor": FRONT_TUTOR})

S_WAREHOUSE = (
    "Hard-working, dependable, and quick to learn. I've moved freight and handled high-volume "
    "shifts at Walmart and on a move-in crew, and I run my own small web business - so I show "
    "up on time, stay organized, and take ownership of the work.")
S_CS = (
    "Clear, patient communicator who is organized and comfortable on the phone. I run my own "
    "small web business where I handle every customer call, email, and follow-up myself, "
    "troubleshoot their issues, and keep detailed records - the same skills a customer service "
    "desk runs on.")
SUMMARIES = {
    "Vihaan_Sheth_Resume_Warehouse.pdf": S_WAREHOUSE,
    "Vihaan_Sheth_Resume_WarehouseOps.pdf": S_WAREHOUSE,
    "Vihaan_Sheth_Resume_Uline_CustomOrders.pdf": S_CS,
    "Vihaan_Sheth_Resume_CustomerService.pdf": S_CS,
    "Vihaan_Sheth_Resume_Nucraft.pdf": S_CS,
    "Vihaan_Sheth_Resume_VetClinic.pdf": (
        "Friendly, calm, and organized with people and animals alike. I run my own small web "
        "business where I handle every client conversation and follow-up myself, and I pick up "
        "new software fast. Looking for a front desk role where a warm welcome matters."),
    "Vihaan_Sheth_Resume_FrontOffice.pdf": (
        "Friendly, organized, and calm with people. I run my own small web business where I "
        "handle every client conversation, follow-up, and schedule myself, and I pick up new "
        "software fast. Looking for a full-time front desk role where a warm first impression "
        "and reliability matter."),
    "Vihaan_Sheth_Resume_Hotel.pdf": (
        "Warm, guest-focused, and steady under pressure. I run my own small web business where "
        "I talk with customers every day, solve problems on the spot, and keep everything "
        "organized - and I bring that same care to every guest at the front desk."),
}

def build_all(only=None):
    """Render the generic retail variants into output/retail/. Returns the file paths."""
    global OUTDIR
    OUTDIR = output_dir("retail")
    paths = []
    for out_path, v in VARIANTS.items():
        if only and out_path not in only:
            continue
        build([], out_path, v["skills_work"], v["skills_tech"], v["skills_other"], v.get("exp"),
              SUMMARIES.get(out_path, DEFAULT_SUMMARY))
        paths.append(OUTDIR + out_path)
    return paths


if __name__ == "__main__":
    build_all()
