"""Retail / front-desk job list (Oct 2026). File N.pdf = job #N in the list.
Reuses the template and bullets from retail resumes/build_retail_resume.py."""
import sys
from pipeline.config import output_dir
from pipeline.resume import retail as R
BATCH = "front_desk_oct"

FS, FW, FT = R.FRONT_SELF, R.FRONT_WALMART, R.FRONT_TUTOR
OTHER = "Reliable and punctual; available full-time; valid driver's license and reliable vehicle."

DENTAL_SUMMARY = (
    "Friendly, organized, and calm with people. I run my own small web business where I handle "
    "every client conversation, schedule, and follow-up myself, and I pick up new software fast. "
    "Looking for a dental front office role where great scheduling and a warm welcome matter.")
DENTAL = dict(
    summary=DENTAL_SUMMARY,
    skills_work="Patient check-in and check-out, appointment scheduling and confirmations, "
    "answering phones, explaining treatment costs and collecting payments, insurance "
    "verification (quick to learn), keeping the schedule full, calm and friendly communication.",
    skills_tech="Microsoft Office and Google Workspace, spreadsheets, website building, Python and "
    "AI tools; quick to learn Dentrix, Eaglesoft, or other practice software.",
    skills_other="Pre-health coursework (biology, chemistry, physics); " + OTHER.lower(),
    exp={"walmart": FW, "move_in": None, "vs": FS, "tutor": FT})

MEDICAL_SELF = [
    FS[0],
    ("Scheduling &amp; Follow-Up", "Set up calls with interested owners and kept a running "
     "follow-up calendar so every client heard back on time."),
    ("Records &amp; Accuracy", "Kept 3,000+ contact records, notes, and replies organized and up "
     "to date so nothing slipped through."),
    FS[3],
]

JOBS = {
 1: DENTAL,   # Dental Care of Braselton - Dental Office Assistant, Business Assistant (Heartland)
 2: DENTAL,   # Dental Care at Barrow Crossing - Dental Office Assistant, Business Assistant (Heartland)
 3: dict(DENTAL, summary=(  # Athens Dental Associates - general application
    "Friendly, organized, and calm with people. I run my own small web business where I handle "
    "every client conversation, schedule, and follow-up myself, and I pick up new software fast. "
    "Looking for a full-time front desk role at a practice where a warm first impression matters.")),
 4: dict(  # Chateau Elan - Front Desk Agent
    summary="Warm, polished, and steady under pressure. I run my own small web business where I "
    "talk with customers every day, solve problems on the spot, and keep everything organized - "
    "and I want to bring that same care to every guest at a resort front desk.",
    skills_work="Guest check-in and check-out, reservations, answering phones, cash and card "
    "handling, resolving guest concerns, recommending upgrades, dining, spa, and local "
    "experiences, calm and professional under pressure.",
    skills_tech="Microsoft Office and Google Workspace, website building and AI tools; quick to "
    "learn property management systems such as Opera.",
    skills_other=OTHER + " Available for varied shifts.",
    exp={"walmart": [("Guest Service", "Greeted and helped a steady stream of customers through "
                      "busy summer shifts, staying friendly and calm at peak hours."),
                     ("Cash Handling", "Handled cash and card payments accurately at a busy "
                      "register."),
                     ("Problem Solving", "Resolved pricing issues and customer questions on the "
                      "spot without escalating.")],
         "move_in": None,
         "vs": [FS[0], ("Recommending Options", "Comfortable walking people through options and "
                        "suggesting upgrades - a habit from my sales work."), FS[2]],
         "tutor": FT}),
 5: dict(  # Nucraft Dental Arts - Customer Service Representative
    summary="Clear, patient communicator who is organized and comfortable on the phone. I run my "
    "own small web business where I handle every customer call, email, and follow-up myself, "
    "troubleshoot their issues, and keep detailed records - the same skills a customer service "
    "desk runs on.",
    skills_work="Customer service by phone, email, and in person, multi-line phones, front desk "
    "and greeting visitors, calendar and case scheduling, filing and data entry, proofreading, "
    "troubleshooting customer issues, organization and time management.",
    skills_tech="Microsoft Office and Google Workspace, typing accuracy, strong computer skills; "
    "quick to learn dental lab case-management software.",
    skills_other="Reliable and punctual; available full-time, 40 hours per week.",
    exp={"walmart": FW, "move_in": None,
         "vs": [FS[0], ("Problem Solving", "Troubleshot website and account issues for clients "
                        "and explained fixes in plain terms."), FS[2], FS[3]],
         "tutor": FT}),
 6: dict(  # Kidney Clinic of Athens - Front Office Receptionist
    summary="Dependable, friendly, and organized with a strong interest in healthcare. I run my "
    "own small web business where I manage every client call, record, and follow-up myself, and "
    "I learn new systems fast. Ready to support a busy medical practice and travel between "
    "offices as needed.",
    skills_work="Patient check-in and check-out, appointment scheduling, answering phones and "
    "taking messages, preparing charts, referrals and prior authorizations (quick to learn), "
    "faxing and document handling, multi-tasking, teamwork.",
    skills_tech="Microsoft Office and Google Workspace, strong computer skills; quick to learn EMR "
    "systems such as Epic.",
    skills_other="Pre-health coursework (biology, chemistry, physics) and familiarity with "
    "medical terminology; willing to travel to satellite offices; drug-free; " + OTHER.lower(),
    exp={"walmart": FW, "move_in": None, "vs": MEDICAL_SELF, "tutor": FT}),
 7: dict(  # Oconee Primary Care - Front Desk Receptionist
    summary="Friendly, service-minded, and organized. I run my own small web business where I "
    "handle every client conversation, schedule, and follow-up myself, keep careful records, and "
    "learn new software fast. Looking for a front desk role in a primary care practice.",
    skills_work="Greeting and registering patients, verifying demographics and insurance, "
    "scheduling appointments, answering phones, check-out and payment collection, "
    "correspondence and faxes, keeping the reception area neat, patient confidentiality (HIPAA).",
    skills_tech="Microsoft Office and Google Workspace, strong computer skills; quick to learn "
    "EMR and practice management software.",
    skills_other="Pre-health coursework (biology, chemistry, physics); neat, professional "
    "appearance; " + OTHER.lower(),
    exp={"walmart": FW, "move_in": None, "vs": MEDICAL_SELF, "tutor": FT}),
 8: dict(  # Summit Spine and Joint Centers (Athens) - Front Desk Receptionist
    summary="Calm, friendly, and quick to learn, with a strong interest in healthcare. I run my "
    "own small web business where I handle every client conversation and follow-up myself and "
    "keep careful records. Comfortable in a fast-paced clinical setting and happy to cover "
    "multiple locations.",
    skills_work="Patient check-in, copay collection, insurance verification, preparing charts, "
    "check-out, scheduling and referrals, processing messages between patients and offices, "
    "assisting patients, problem-solving and multi-tasking.",
    skills_tech="Microsoft Office and Google Workspace, strong computer skills; quick to learn "
    "EMR and practice management software.",
    skills_other="Pre-health coursework (biology, chemistry, physics), comfortable in a clinical "
    "setting; willing to travel between locations; " + OTHER.lower(),
    exp={"walmart": FW, "move_in": None, "vs": MEDICAL_SELF, "tutor": FT}),
 9: dict(  # Summit Spine and Joint Centers (Braselton) - Lead Front Desk Receptionist
    summary="Organized, steady, and comfortable taking charge. I run my own small web business - "
    "planning the work, keeping records accurate, and handling every client myself - and I have "
    "trained new hires at Walmart. Looking for a lead front desk role where I can keep the office "
    "running smoothly.",
    skills_work="Front desk operations, training new staff, delegating and organizing daily "
    "tasks, patient check-in and payments, end-of-day cash and petty cash reconciliation, "
    "insurance questions, customer service standards.",
    skills_tech="Microsoft Office and Google Workspace, spreadsheets; quick to learn EMR and "
    "practice management software.",
    skills_other="Pre-health coursework (biology, chemistry, physics); willing to travel between "
    "locations; " + OTHER.lower(),
    exp={"walmart": [("Training", "Trained new hires on the register, payments, and checkout "
                      "process."), FW[0],
                     ("Cash Accuracy", "Balanced a busy register accurately and caught pricing "
                      "mistakes before they became problems.")],
         "move_in": None,
         "vs": [("Running the Operation", "Planned the work, set priorities, and kept every "
                 "task, client, and deadline on track on my own."), FS[0], FS[2]],
         "tutor": FT}),
 10: dict(  # Bulldog Steel Fabrication - Administrative Assistant
    summary="Organized, dependable, and great with numbers and people. I run my own small web "
    "business where I keep the records, handle customers by phone and email, and solve problems "
    "myself, and I have finance coursework behind me. Looking for a full-time office role with a "
    "team I can grow with.",
    skills_work="Record keeping, AR/AP support, customer service by phone and email, multi-tasking "
    "and organization, supporting management, production, and sales staff, problem-solving, "
    "general office duties.",
    skills_tech="Microsoft Office (Excel, Word, Outlook) and Windows, spreadsheets, strong "
    "computer skills; quick to learn custom bookkeeping software.",
    skills_other="Finance coursework (Texas A&amp;M); " + OTHER.lower(),
    exp={"walmart": FW, "move_in": None,
         "vs": [FS[0], ("Records &amp; Payments", "Kept client records and payments "
                        "organized and accurate."), FS[2], FS[3]],
         "tutor": None}),
 11: dict(  # Renewed Vision (Jefferson) - Optometric Technician / Assistant
    summary="Patient, detail-oriented, and eager to learn, with a strong interest in healthcare. "
    "I run my own small web business where I handle every client myself and pick up new tools "
    "and equipment fast. Looking to start as an optometric technician and grow with the practice.",
    skills_work="Patient care and communication, pre-testing and eye equipment (quick to learn), "
    "check-in and scheduling, explaining next steps clearly, attention to detail, teamwork.",
    skills_tech="Microsoft Office and Google Workspace, strong computer skills; quick to learn EHR "
    "and diagnostic equipment.",
    skills_other="Pre-health coursework (biology, chemistry, physics); " + OTHER.lower(),
    exp={"walmart": FW, "move_in": None, "vs": MEDICAL_SELF, "tutor": FT}),
 12: dict(  # Athens Behavioral Medicine (Watkinsville) - Front Office Assistant
    summary="Calm, friendly, and organized, with a strong interest in healthcare. I run my own small web "
    "business where I handle every client conversation, schedule, and follow-up myself, keep careful "
    "records, and learn new software fast. Looking for a full-time front office role in a physician practice "
    "where patients feel welcome and respected.",
    skills_work="Patient check-in and check-out, appointment scheduling, answering phones, verifying "
    "insurance and demographics, collecting payments, handling sensitive information with discretion "
    "(HIPAA), calm and patient communication, multi-tasking.",
    skills_tech="Microsoft Office and Google Workspace, strong computer skills; quick to learn EMR, "
    "telehealth, and practice management software.",
    skills_other="Pre-health coursework (biology, chemistry, physics); " + OTHER.lower(),
    exp={"walmart": FW, "move_in": None, "vs": MEDICAL_SELF, "tutor": FT}),
 13: dict(  # Piedmont - Front Office Asst, Outpatient Cardiology (Athens)
    summary="Organized, dependable, and calm in a busy setting, with a strong interest in healthcare. I run my "
    "own small web business where I manage every client call, record, and follow-up myself, and I pick up "
    "new systems fast. Looking for a front office role in an outpatient practice.",
    skills_work="Patient registration and check-in, verifying insurance and demographics, scheduling and "
    "referrals, answering multi-line phones, collecting copays, accurate data entry, patient "
    "confidentiality (HIPAA), friendly and professional communication.",
    skills_tech="Microsoft Office and Google Workspace, strong computer and typing skills; quick to learn Epic "
    "and other EMR systems.",
    skills_other="Pre-health coursework (biology, chemistry, physics); " + OTHER.lower(),
    exp={"walmart": FW, "move_in": None, "vs": MEDICAL_SELF, "tutor": FT}),
 14: dict(  # Law Office of Joshua W. Branch - Legal Assistant
    summary="Organized, detail-oriented, and steady with people. I run my own small business where I handle "
    "client intake, scheduling, records, and follow-up myself, and I write clearly and learn new software "
    "fast. Looking to support a busy law office and grow into legal work.",
    skills_work="Client intake and communication by phone and email, scheduling and calendar management, "
    "organizing files and documents, accurate data entry and proofreading, deadline tracking, handling "
    "confidential information with discretion.",
    skills_tech="Microsoft Office (Word, Excel, Outlook) and Google Workspace, strong typing and computer "
    "skills; quick to learn case management software.",
    skills_other="Finance coursework (Texas A&amp;M); " + OTHER.lower(),
    exp={"walmart": FW, "move_in": None,
         "vs": [FS[0], ("Records &amp; Deadlines", "Kept 3,000+ contact records, notes, and follow-up "
                        "deadlines organized so nothing slipped through."), FS[3]],
         "tutor": FT}),
 15: dict(  # Walmart Supply Chain DC (Monroe) - Administrative Clerical, weekday 1st shift
    summary="Dependable, organized, and quick with numbers and systems - and a former Walmart associate. I run my "
    "own small web business where I keep records, track details, and solve problems on my own, and I learn new "
    "software fast. Looking for a full-time weekday office role at a Walmart distribution center.",
    skills_work="Data entry and record keeping, filing and document control, answering phones and emails, "
    "scheduling, inventory and order accuracy, supporting HR and maintenance teams, following procedures, "
    "attention to detail, teamwork.",
    skills_tech="Microsoft Office (Excel, Word, Outlook) and Google Workspace, spreadsheets, strong typing and "
    "computer skills; quick to learn Walmart and warehouse systems.",
    skills_other="Former Walmart associate; " + OTHER.lower() + " can pass a background check and drug screen.",
    exp={"walmart": [("Walmart Systems", "Learned Walmart's register, pricing, and stocking processes quickly and "
                      "trained new hires on them."), FW[1],
                     ("Stocking &amp; Inventory", "Restocked shelves and caught pricing and inventory mistakes "
                      "before they became problems.")],
         "move_in": None,
         "vs": [("Records &amp; Data", "Tracked 3,000+ contact records, notes, and follow-ups in spreadsheets so "
                 "nothing slipped through."), FS[0], FS[3]],
         "tutor": None}),
 16: dict(  # Underwriters Salvage Company (Jefferson) - Operations Coordinator
    summary="Organized, detail-oriented, and proactive - the person who keeps things moving behind the scenes. I "
    "run my own small business where I answer every call and email, track every file and follow-up, and solve "
    "problems on the first try. Eager to learn the aviation salvage business and grow with the company.",
    skills_work="Answering phones professionally and solving the caller's need on the first call, organizing "
    "files and records, coordinating schedules and follow-ups, written communication, data entry, process "
    "improvement, multi-tasking.",
    skills_tech="Microsoft Office (Excel, Word, Outlook) and Google Workspace, spreadsheets, CRM tools; quick to "
    "learn new systems.",
    skills_other=OTHER,
    exp={"walmart": FW, "move_in": None,
         "vs": [FS[0], ("Process Ownership", "Built simple systems to track leads, files, and follow-ups so nothing "
                        "fell through the cracks."), FS[2], FS[3]],
         "tutor": None}),
 17: dict(  # Camp Twin Lakes (Winder) - Office & A/P Coordinator
    summary="Organized, friendly, and reliable, with a head for numbers. I run my own small business where I keep "
    "records, track payments, and handle every customer call and email myself, and I have finance coursework "
    "behind me. I'd love to support a nonprofit that serves kids and families.",
    skills_work="Office administration, filing and record keeping, answering and directing calls, tracking and "
    "coding receipts and invoices, accounts payable support, onboarding paperwork, customer service, "
    "attention to detail.",
    skills_tech="Microsoft Office (Excel, Word, Outlook) and Google Workspace, spreadsheets; quick to learn "
    "Bill.com and other accounting tools.",
    skills_other="Finance coursework (Texas A&amp;M); " + OTHER.lower() + " open to occasional travel to Rutledge.",
    exp={"walmart": FW, "move_in": None,
         "vs": [("Records &amp; Payments", "Kept client records, payments, and follow-ups organized and accurate."),
                FS[0], FS[2]],
         "tutor": FT}),
 18: dict(  # University Cancer & Blood Center (Watkinsville) - Patient Services Rep, Advanced Endoscopy of GA
    summary="Calm, caring, and organized, with a strong interest in healthcare. I run my own small business where "
    "I handle every client conversation, schedule, and follow-up myself and keep careful records. Looking to "
    "help patients feel at ease while keeping procedure schedules running smoothly.",
    skills_work="Scheduling procedures and appointments, patient check-in and admitting, verifying insurance and "
    "demographics, answering phones, coordinating with clinical staff, patient confidentiality (HIPAA), "
    "compassionate communication.",
    skills_tech="Microsoft Office and Google Workspace, strong computer skills; quick to learn EMR and scheduling "
    "systems.",
    skills_other="Pre-health coursework (biology, chemistry, physics); " + OTHER.lower(),
    exp={"walmart": FW, "move_in": None, "vs": MEDICAL_SELF, "tutor": FT}),
 19: dict(  # Uline (Braselton) - Customer Service Representative, $25-30/hr
    summary="Fast, friendly, and customer-focused. I run my own small business where I talk with customers by "
    "phone and email every day, answer product and pricing questions, and follow up until every issue is "
    "solved. I learn new systems quickly and want a long-term career with a company that trains well.",
    skills_work="Processing orders, product recommendations, answering product, pricing, and shipping questions, "
    "account inquiries, phone and email customer service, problem solving, accuracy and attention to detail.",
    skills_tech="Microsoft Office and Google Workspace, strong typing and computer skills; quick to learn order "
    "entry and CRM systems.",
    skills_other=OTHER + " Available for on-site full-time shifts.",
    exp={"walmart": FW, "move_in": None,
         "vs": [FS[0], ("Product Expert", "Learned my product inside and out and recommended the right option for "
                        "each customer."), FS[2], FS[3]],
         "tutor": None}),
 20: dict(DENTAL, summary=(  # Heartland Dental - Timothy Road Dental Care (Athens) - Business Assistant
    "Friendly, organized, and comfortable with numbers and insurance paperwork. I run my own small web business "
    "where I handle every client conversation, schedule, payment, and follow-up myself, and I learn new software "
    "fast. Eager to learn Dentrix, insurance verification, and claims as a business assistant at Timothy Road Dental Care."),
    skills_work="Greeting and checking in patients, scheduling and confirming appointments for multiple providers, "
    "answering phones and email, verifying insurance benefits and explaining treatment estimates (eager to learn), "
    "posting patient and insurance payments, following up on accounts, calm and friendly communication."),
 21: dict(  # McGrath (Arcade, GA) - Field Service Coordinator, Mon-Fri 7-4
    summary="Organized, clear communicator who keeps schedules and details straight. I run my own small business "
    "where I handle every customer call and email, schedule follow-ups, and troubleshoot problems myself, and I "
    "learn new tools - including AI tools - fast. Looking for a full-time coordinator role with room to grow.",
    skills_work="Answering customer calls and emails, scheduling and dispatching service visits, prioritizing "
    "time-sensitive requests, basic phone troubleshooting, preparing work orders and service tickets, "
    "administrative support, multi-tasking.",
    skills_tech="Microsoft Office (Excel, Word, Outlook) and Google Workspace, scheduling and customer management "
    "tools, AI tools; quick to learn new systems.",
    skills_other=OTHER + " Available Monday-Friday, 7am-4pm.",
    exp={"walmart": FW, "move_in": None,
         "vs": [FS[0], ("Scheduling &amp; Follow-Up", "Kept a running follow-up calendar so every customer heard back "
                        "on time."), ("Troubleshooting", "Diagnosed and fixed website and account issues for clients and "
                        "explained the fix in plain terms."), FS[3]],
         "tutor": None}),
 22: dict(  # UGA University Housing - Residential Services Administrative Specialist
    summary="Organized, steady, and great with students and staff. I run my own small business where I keep records, "
    "schedules, and payments in order and handle every question myself, and I trained new hires at Walmart. Looking to "
    "keep residence hall desks running smoothly for students.",
    skills_work="Front desk operations, answering phones and greeting visitors, scheduling and supervising desk staff, "
    "training new team members, key and mail/package management, record keeping and filing, billing records, "
    "supply orders, resolving student questions and concerns.",
    skills_tech="Microsoft Office (Excel, Word, Outlook) and Google Workspace, spreadsheets, scheduling tools; quick "
    "to learn university systems.",
    skills_other="Former college student (Texas A&amp;M, Blinn) - I know residence-hall life; " + OTHER.lower(),
    exp={"walmart": [("Training", "Trained new hires on the register, payments, and checkout process."), FW[0], FW[1]],
         "move_in": [("Move-In Operations", "Worked campus housing move-in week, moving residents in quickly and keeping "
                      "the process organized."), ("Teamwork", "Coordinated with crew and staff to keep lines moving.")],
         "vs": [FS[0], FS[2], FS[3]], "tutor": None}),
 23: dict(  # Ulm Automotive (Bogart) - Administrative Assistant, $20-26/hr
    summary="Detail-obsessed and organized - I catch the wrong digit before it leaves the desk. I run my own small "
    "business where I manage the calendar, records, deadlines, and every client follow-up myself, and I keep "
    "confidential information confidential. Looking for a full-time office role supporting a leadership team.",
    skills_work="Calendar and meeting scheduling, agendas and meeting notes, action-item tracking, document control "
    "and filing, checking paperwork for accuracy, answering the main line and greeting visitors, ordering supplies, "
    "professional correspondence, discretion.",
    skills_tech="Microsoft 365 (Outlook, Teams, Word, Excel, PowerPoint, OneDrive), Google Workspace, spreadsheets; "
    "quick to learn title and dealer systems.",
    skills_other=OTHER + " Open to getting a Georgia notary commission.",
    exp={"walmart": FW, "move_in": None,
         "vs": [("Running the Office", "Managed my own calendar, inbox, deadlines, vendors, and client follow-ups with "
                 "no support staff."), ("Accuracy", "Kept 3,000+ records organized and caught errors before anything went "
                 "out."), FS[0]],
         "tutor": None}),
 24: dict(  # United Digestive (Athens/Watkinsville) - Front Office Representative
    summary="Warm, organized, and calm with patients, with a strong interest in healthcare. I run my own small "
    "business where I handle every client conversation, payment, and record myself, and I learn new software "
    "fast. Looking for a front office role in a specialty practice.",
    skills_work="Patient check-in and check-out, collecting copays and balances, closing out daily batches, updating "
    "patient information and scanning documents, referrals, monitoring the schedule and patient flow, returning "
    "patient calls and emails, HIPAA confidentiality.",
    skills_tech="Microsoft Office and Google Workspace, strong computer skills; quick to learn Greenway and other "
    "practice management software.",
    skills_other="Pre-health coursework (biology, chemistry, physics); drug-free; " + OTHER.lower(),
    exp={"walmart": FW, "move_in": None, "vs": MEDICAL_SELF, "tutor": FT}),
 25: dict(  # Epting Events (Athens) - Catering Server, part-time weekends
    summary="Friendly, reliable, and calm under pressure, with a strong work ethic. I've handled high-volume customer "
    "service at Walmart and heavy setup and teardown on a campus move-in crew, and I run my own small business. "
    "Available Fridays, Saturdays, and Sundays for upscale events, including early and late hours.",
    skills_work="Guest service, setting up tables, linens, and food service areas, serving food and refilling drinks, "
    "clearing and breaking down dining areas, teamwork with kitchen and bar staff, cleanliness and sanitation, "
    "staying calm and professional at busy events, lifting and moving furniture.",
    skills_tech="Cash and card handling, POS systems, Microsoft Office and Google Workspace.",
    skills_other="Available Friday-Sunday, weekends, holidays, and early/late shifts; " + OTHER.lower(),
    exp={"walmart": [("Guest Service", "Greeted and helped a steady stream of customers through busy summer shifts, "
                      "staying friendly and calm at peak hours."), ("Cleanliness &amp; Accuracy", "Kept my station clean "
                      "and organized and handled cash and card payments accurately."), FW[2]],
         "move_in": [("Setup &amp; Teardown", "Unloaded trucks, moved furniture, and staged supplies during peak move-in week."),
                     ("Teamwork Under Pressure", "Worked fast with the crew to keep things running smoothly and on schedule."),
                     ("Safe Lifting", "Used hand trucks and dollies to move heavy loads safely.")],
         "vs": [FS[0], ("Professional Presence", "Met business owners in person and represented my business "
                        "professionally.")],
         "tutor": None}),
 26: dict(  # Epting Events (Athens) - Catering Bartender, part-time weekends (21+)
    summary="Friendly, quick-thinking, and detail-oriented, and 21+. I've handled high-volume customer service and "
    "cash at Walmart, setup and teardown on a campus move-in crew, and every customer myself in my own small "
    "business. Eager to learn your drink menu, and available Fridays, Saturdays, and Sundays for events.",
    skills_work="Guest service, setting up and breaking down beverage stations and bars, keeping the bar stocked "
    "and organized, learning menu items, garnishes, and preparation quickly, answering guest questions, "
    "cleanliness and safety, multitasking at busy events.",
    skills_tech="Cash and card handling, POS systems, Microsoft Office and Google Workspace.",
    skills_other="21+; willing to complete alcohol-service training (ServSafe Alcohol or TIPS); available Friday-"
    "Sunday, weekends, holidays, and early/late shifts; " + OTHER.lower(),
    exp={"walmart": [("Guest Service", "Greeted and helped a steady stream of customers through busy summer shifts, "
                      "staying friendly and calm at peak hours."), ("Cash Handling", "Handled cash and card payments "
                      "accurately at a busy register."), ("Product Knowledge", "Learned products and prices quickly and "
                      "answered customer questions on the spot.")],
         "move_in": [("Setup &amp; Teardown", "Unloaded trucks, moved furniture, and staged supplies during peak move-in week."),
                     ("Teamwork Under Pressure", "Worked fast with the crew to keep things running smoothly and on schedule.")],
         "vs": [FS[0], ("Problem Solving", "Handled customer requests and concerns directly and followed through until "
                        "they were resolved.")],
         "tutor": None}),
}

def build_all(only=None):
    """Render every job in JOBS (or just the numbers in `only`). Returns the file paths.

    The output folder is set here rather than at import time: the template module is
    shared between batches, so an import-time setting would be overwritten by whichever
    batch was imported last.
    """
    R.OUTDIR = output_dir(BATCH)
    paths = []
    for n, v in JOBS.items():
        if only and n not in only:
            continue
        R.build([], f"{n}.pdf", v["skills_work"], v["skills_tech"], v["skills_other"],
                v.get("exp"), v.get("summary", R.DEFAULT_SUMMARY))
        paths.append(R.OUTDIR + f"{n}.pdf")
    return paths


if __name__ == "__main__":
    build_all({int(a) for a in sys.argv[1:]} or None)
