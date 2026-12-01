"""Oct 28 2026 job list. File N.pdf = job #N.
Reuses the template from retail resumes/build_retail_resume.py and bullets from
Retail Jobs - Oct 2026/build_retail_jobs.py."""
import sys
from pipeline.config import output_dir
from pipeline.resume import retail as R
from pipeline.variants import front_desk_oct as J
BATCH = "front_desk_oct28"

FS, FW, FT, MEDICAL_SELF, OTHER = J.FS, J.FW, J.FT, J.MEDICAL_SELF, J.OTHER

RVR = [
    ("Transaction Coordination", "Helped prepare, organize, and track contracts, disclosures, and "
     "closing paperwork so every file was complete and deadlines were met from contract to close."),
    ("Tenant Relations", "Answered tenant questions and requests, passed along maintenance issues, "
     "and followed up until they were resolved."),
    ("Property Search", "Researched available properties and pulled listing details to help clients "
     "and the business find the right fit."),
    ("Open Houses &amp; Video Tours", "Set up open houses - signage, staging, and visitor sign-in - "
     "and helped plan, set up, and record video walkthrough tours of listings."),
]

JOBS = {
 1: dict(  # Marks Commercial Realty (Athens) - Entry-Level Executive Assistant, M-F 9-5
    summary="Organized, dependable, and comfortable with tenants, vendors, and paperwork. I spent "
    "two years helping a family real estate and property management business with transaction "
    "paperwork, tenant communication, and open houses, and I now run my own small business where "
    "I handle every client, record, and deadline myself.",
    skills_work="Administrative support, answering phones and email, greeting tenants, vendors, and "
    "visitors, scheduling meetings and vendor visits, preparing, scanning, and filing documents, "
    "tenant paperwork and property management files, invoices and receipts, letters and notices.",
    skills_tech="Microsoft Office (Word, Excel, Outlook) and Google Workspace, spreadsheets, "
    "scanning and electronic filing; quick to learn property management software.",
    skills_other=OTHER + " Comfortable traveling locally between the office and properties.",
    exp={"rvr": RVR, "sme": None, "move_in": None, "tutor": None,
         "walmart": [FW[0], FW[1]],
         "vs": [("Running the Office", "Managed my own calendar, inbox, invoices, and client "
                 "follow-ups with no support staff."), FS[0], FS[2]]}),
 2: dict(  # Origins Spine and Joint Physicians (Watkinsville) - Front Desk Receptionist, $17-19/hr
    summary="Calm, friendly, and quick to learn, with a strong interest in healthcare. I run my own "
    "small web business where I handle every client call, schedule, and follow-up myself and keep "
    "careful records. Looking for a front desk role where patients feel taken care of from the "
    "first call.",
    skills_work="Answering patient calls, scheduling new and returning patients, check-in and "
    "check-out, verifying demographics and insurance, coordinating referrals, collecting payments "
    "before visits, monitoring voicemails, patient confidentiality (HIPAA).",
    skills_tech="Microsoft Office and Google Workspace, strong computer and typing skills; quick to "
    "learn EMR and practice management software.",
    skills_other="Pre-health coursework (biology, chemistry, physics); " + OTHER.lower(),
    exp={"walmart": FW, "move_in": None, "vs": MEDICAL_SELF, "tutor": FT}),
 3: dict(  # Georgia Skin Cancer & Aesthetic Dermatology (Watkinsville) - Front Desk Cosmetic Rep
    summary="Warm, polished, and hospitality-minded. I run my own small web business that works "
    "with med spas and aesthetic practices, and I talk with clients every day, so I "
    "know how much a personal welcome matters. Looking to create a great experience for cosmetic "
    "patients from the moment they walk in.",
    skills_work="Greeting patients by name, check-in and check-out, scheduling and rescheduling "
    "appointments, processing payments and product purchases, learning services and skincare "
    "products to recommend them confidently, coordinating with providers, a polished front desk.",
    skills_tech="Microsoft Office and Google Workspace, website building and AI tools; quick to "
    "learn practice management systems.",
    skills_other="Pre-health coursework (biology, chemistry, physics); " + OTHER.lower(),
    exp={"walmart": [FW[0], FW[1]], "move_in": None, "tutor": None,
         "vs": [("Aesthetics Clients", "Researched and reached out to med spas and aesthetic "
                 "practices, learning their services, pricing, and what their clients care about."),
                ("Recommending Options", "Comfortable walking people through options and suggesting "
                 "the right fit - a habit from my sales work."),
                FS[0], FS[2]]}),
 4: dict(J.JOBS[13], summary=(  # Piedmont (Watkinsville) - Front Office Asst, Primary Care
    "Organized, dependable, and calm in a busy setting, with a strong interest in healthcare. I run "
    "my own small web business where I manage every client call, record, and follow-up myself, and "
    "I pick up new systems fast. Looking for a front office role in a primary care practice.")),
 5: dict(  # Bank OZK (Athens) - Client Service Specialist (Teller)
    summary="Friendly, trustworthy, and careful with money and details. I handled cash and card "
    "payments at a busy Walmart register, studied finance at Texas A&amp;M, and run my own small "
    "business where I talk with customers about their needs and recommend the right fit.",
    skills_work="Cash handling and balancing, processing transactions accurately, customer service, "
    "understanding customer needs and making referrals, keeping detailed notes, fraud awareness, "
    "confidentiality, teamwork and following procedures.",
    skills_tech="Microsoft Office (Excel, Word, Outlook) and Google Workspace; comfortable with "
    "online and mobile banking; quick to learn banking software.",
    skills_other=OTHER,
    exp={"walmart": [("Cash Handling", "Handled cash and card payments accurately at a busy register "
                      "and caught pricing mistakes before they became problems."), FW[0], FW[2]],
         "move_in": None, "tutor": None,
         "vs": [("Customer Needs", "Talked with 1,500+ small-business owners about their goals and "
                 "recommended the option that fit them best."),
                ("Follow-Through", "Kept detailed notes on 3,000+ contacts so every conversation "
                 "picked up where it left off."),
                ("Payments", "Collected and tracked client payments for two $500 website builds.")]}),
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
