from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side

import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from pipeline.config import OUTPUT
OUTPUT.mkdir(exist_ok=True)
OUT = str(OUTPUT / "job_tracker.xlsx")

hdr_fill = PatternFill("solid", fgColor="1F3864")
town_fill = PatternFill("solid", fgColor="DDEBF7")
hdr_font = Font(bold=True, color="FFFFFF", size=10)
cell_font = Font(size=10)
wrap = Alignment(vertical="top", wrap_text=True)
thin = Side(style="thin", color="D0D0D0")
border = Border(left=thin, right=thin, top=thin, bottom=thin)

IND = ("https://www.indeed.com/jobs?q=car+dealership&l=athens%2C+ga&radius=35&"
       "from=searchOnDesktopSerp%2Cwhatautocomplete%2CwhatautocompleteSourceStandard&")
def il(vjk, start=False):
    return IND + ("start=10&" if start else "") + "vjk=" + vjk
CAP = ("https://myjobs.adp.com/capstonecareersite?__tx_annotation=false&c=1177015&"
       "d=ExternalCareerSite&r=5001199113900&rb=Phenom&&sor=adprm")
SB = "https://careers.stryker.com/"
S = {
 "sust":  SB + "associate-sales-representative-sustainability-solutions-atlanta-ga/job/62D198E85EECB89E111A38DADD641EBF",
 "neuro": SB + "associate-sales-representative-atlanta-ga-neurosurgical/job/6B8935A96660FB3D89592076BB30D9FC",
 "svc":   SB + "service-associate-atlanta-ga-sustainability-solutions/job/41795F90BF737FFCBAAE7AE33D6C1559",
 "fst":   SB + "associate-field-service-technician-northwest-atlanta-transport-treatment/job/E520DE28BFCEF5A77BC64740A8190C79",
 "ortho": SB + "sales-representative-athens-ga-orthopaedic-instruments/job/163C0BD51C9E3ABAD524BD6046828F0C",
 "upper": SB + "upper-extremities-sales-associate-braselton-athens-ga/job/11BEBDF3A359BB168648D0B8FAA13D14",
}
LINKS = {
 "resultscx": "https://careers.resultscx.com/job-detail/customer-service-representative-onsite-p1-5191408-1",
 "homedepot": "https://careers.homedepot.com/job/6948051/cashier-athens-ga/",
 "academy": "https://careers.academy.com/us/en/job/R323237/Store-Team-Member",
 "vet": "https://www.ihireveterinary.com/jobs/view/507068361",
 "amz_pa": "https://www.amazon.jobs/en/jobs/10501110/process-assistant",
 "amz_pa2": "https://www.amazon.jobs/en/jobs/10449305/process-assistant-oga9",
 "amz_dock": "https://www.amazon.jobs/en/jobs/10449302/dock-clerk-oga9",
 "u_wa": "https://www.uline.jobs/JobDetails?culture=en&jobid=R266518",
 "u_op": "https://www.ziprecruiter.com/c/Uline/Job/Warehouse-Order-Picker/-in-Athens,GA?jid=37e989a036e1bf41",
 "u_ev": "https://www.uline.jobs/JobDetails?culture=en&jobid=R266324",
 "u_csr": "https://www.uline.jobs/JobDetails?culture=en&jobid=R266290",
 "u_co": "https://www.uline.jobs/JobDetails?culture=en&jobid=R266439",
}


def style_sheet(ws, headers, widths, rows, town_col=None):
    ws.append(headers)
    for c in ws[1]:
        c.fill = hdr_fill; c.font = hdr_font; c.alignment = wrap; c.border = border
    for w, col in zip(widths, "ABCDEFGHIJKLMN"):
        ws.column_dimensions[col].width = w
    prev_town = None
    for r in rows:
        ws.append(r)
        row = ws[ws.max_row]
        for c in row:
            c.font = cell_font; c.alignment = wrap; c.border = border
        if town_col is not None:
            t = r[town_col]
            if t != prev_town:
                for c in row:
                    c.fill = town_fill
                prev_town = t
    ws.freeze_panes = "A2"


wb = Workbook()

# ================= WALK-IN ROUTE (drive plan, by distance) =================
route = wb.active
route.title = "Walk-in Route"
rt_head = ["Order", "Town", "Company / Role", "Address", "Distance", "Bring resume",
           "Note", "Visited? (Y/N)", "Link"]
rt_w = [6, 14, 30, 30, 14, 34, 40, 12, 30]
rt_rows = [
 [1, "Athens", "ResultsCX - Customer Service Rep", "2411 Jefferson Rd Ste A", "~3.5 mi",
  "Vihaan_Sheth_Resume_CustomerService.pdf", "Call center; weekday only; walk-in iffy - may push you online", "", LINKS["resultscx"]],
 [2, "Athens", "Athens Chevrolet - Sales Associate", "4110 Atlanta Hwy", "~4 mi",
  "Vihaan_Sheth_Professional_AthensChevrolet.pdf", "Car sales; ask for the Sales Manager", "", il("3db1229ccd0223b0")],
 [3, "Athens", "Nissan of Athens - Service Advisor", "4735 Atlanta Hwy", "~5 mi",
  "Vihaan_Sheth_Resume_CustomerService.pdf", "WEAK (experienced only); ask for Service Mgr Tony Bowers", "", il("cd81612b7dc37d93")],
 [4, "Athens", "Capstone - Warehouse Associate", "Athens (addr TBD)", "~5 mi",
  "Vihaan_Sheth_Resume_Warehouse.pdf", "Applies via ADP online; 3rd shift nights", "", CAP],
 [5, "Athens", "Home Depot - Cashier", "1740 Epps Bridge Rd", "~5.5 mi",
  "Vihaan_Sheth_Resume_Retail.pdf", "Best walk-in; ask for a manager/MOD, 9-11a", "", LINKS["homedepot"]],
 [6, "Athens", "Academy Sports - Store Team Member", "Epps Bridge / Oconee Connector", "~6 mi",
  "Vihaan_Sheth_Resume_Retail.pdf", "Online posting FILLED; walk in and ask anyway", "", LINKS["academy"]],
 [7, "Athens", "Vet Clinic - title TBD", "Athens (addr TBD)", "TBD",
  "Vihaan_Sheth_Resume_VetClinic.pdf", "Confirm role first (not a licensed Vet-Tech)", "", LINKS["vet"]],
 [8, "Jefferson", "Amazon - Process Assistant (OGA9)", "Jefferson, GA", "~18 mi",
  "Vihaan_Sheth_Resume_WarehouseOps.pdf", "Fulfillment center; walk-in likely redirected to online/event", "", LINKS["amz_pa"]],
 [9, "Jefferson", "Amazon - Process Assistant #2", "Jefferson, GA", "~18 mi",
  "Vihaan_Sheth_Resume_WarehouseOps.pdf", "Same site as #8 - likely same role", "", LINKS["amz_pa2"]],
 [10, "Jefferson", "Amazon - Dock Clerk (OGA9)", "Jefferson, GA", "~18 mi",
  "Vihaan_Sheth_Resume_WarehouseOps.pdf", "Same site; lift up to 49 lbs", "", LINKS["amz_dock"]],
 [11, "Jefferson", "Jefferson Ford - Salesperson", "130 Lee Street", "~18 mi",
  "Vihaan_Sheth_Professional_JeffersonFord.pdf", "Car sales; ask for the Sales Manager", "", il("4878c512e85a6b0d")],
 [12, "Braselton", "Uline - Warehouse Associate", "705 Braselton Industrial Blvd", "~28 mi",
  "Vihaan_Sheth_Resume_Warehouse.pdf", "No anytime walk-in; apply online + Aug 27 event", "", LINKS["u_wa"]],
 [13, "Braselton", "Uline - Order Picker", "705 Braselton Industrial Blvd", "~28 mi",
  "Vihaan_Sheth_Resume_Warehouse.pdf", "Same as #12", "", LINKS["u_op"]],
 [14, "Braselton", "Uline - Warehouse Hiring Event", "705 Braselton Industrial Blvd", "~28 mi",
  "Vihaan_Sheth_Resume_Warehouse.pdf", "REGISTER for Thu Aug 27, 3-7p (this IS the walk-in day)", "", LINKS["u_ev"]],
 [15, "Braselton", "Uline - Customer Service Rep", "705 Braselton Industrial Blvd", "~28 mi",
  "Vihaan_Sheth_Resume_CustomerService.pdf", "Apply online", "", LINKS["u_csr"]],
 [16, "Braselton", "Uline - Custom Orders Rep", "705 Braselton Industrial Blvd", "~28 mi",
  "Vihaan_Sheth_Resume_Uline_CustomOrders.pdf", "WEAK (needs Adobe + 2yr CS); apply online", "", LINKS["u_co"]],
 [17, "Loganville", "Colonial Buick GMC - Service Tech Apprentice", "3965 Atlanta Hwy", "~35 mi",
  "Vihaan_Sheth_Resume.pdf", "Trade apprentice; they train; bg check + drug + MVR", "", il("d02b00b0045231a9")],
 [18, "Greensboro", "Jimmy Britt Chevrolet GMC - Sales & Internet Specialist", "Greensboro, GA 30642", "~40 mi",
  "Vihaan_Sheth_Professional_JimmyBritt.pdf", "BEST sales fit (NO exp req); ask for Sales Manager", "", il("be7e3ab7a1ba913e")],
 [19, "Gainesville", "Exotic Luxury Autos - Luxury Car Sales", "1407 Browns Bridge Rd", "~40 mi",
  "Vihaan_Sheth_Professional_ExoticLuxury.pdf", "No exp welcomed; contact Jamal 470-440-9986", "", il("dcff89bab45b4593")],
 [20, "Lawrenceville", "Sosebee Outdoor Power - Service Writer / Sales", "Lawrenceville, GA 30046", "~40 mi",
  "Vihaan_Sheth_Resume_CustomerService.pdf", "Counter + sales; will train; Spanish a plus", "", il("426c5a3c19b36cc7", start=True)],
 [21, "Lawrenceville", "NAPA Auto Parts - Counter Service", "620 Swanson Drive", "~42 mi",
  "Vihaan_Sheth_Resume_Retail.pdf", "Parts counter; will train", "", il("14b854aaf8b756dc", start=True)],
 [22, "Flowery Branch", "Great Day/Patio - Sales Consultant (in-home)", "4034 Enterprise Way", "~45 mi",
  "Vihaan_Sheth_Professional_GreatDay.pdf", "In-home sales co.; hiring is a VIRTUAL interview Aug 19 8a-3p ET - included per your request", "", il("7e87bbe70465d2a2")],
]
style_sheet(route, rt_head, rt_w, rt_rows, town_col=1)
route.append([])
route.append(["NOT in route:", "Stryker (6 roles) = apply online / referral - see Professional tab."])

# ================= RETAIL TAB (tracking) =================
retail = wb.create_sheet("Retail (tracking)")
r_head = ["Company / Role", "Location", "Distance", "Pay", "Resume file",
          "Applied? (Y/N)", "Spoke to manager", "Interview (X=rejected)", "Notes", "Link"]
r_w = [30, 28, 14, 16, 34, 12, 16, 18, 34, 30]
r_rows = [
 ["ResultsCX - Customer Service Rep", "Athens (Jefferson Rd)", "~3.5 mi", "$14/hr",
  "Vihaan_Sheth_Resume_CustomerService.pdf", "", "", "", "Onsite; open 7-day availability", LINKS["resultscx"]],
 ["Nissan of Athens - Service Advisor", "Athens (Atlanta Hwy)", "~5 mi", "$50-130K",
  "Vihaan_Sheth_Resume_CustomerService.pdf", "", "", "", "WEAK: experienced only", il("cd81612b7dc37d93")],
 ["Capstone - Warehouse Associate", "Athens", "~5 mi", "$800-1100/wk",
  "Vihaan_Sheth_Resume_Warehouse.pdf", "", "", "", "3rd shift nights; ADP online", CAP],
 ["Home Depot - Cashier", "Athens (Epps Bridge)", "~5.5 mi", "n/a",
  "Vihaan_Sheth_Resume_Retail.pdf", "", "", "", "Walk-in; ask for manager", LINKS["homedepot"]],
 ["Academy - Store Team Member", "Athens (Epps Bridge)", "~6 mi", "n/a",
  "Vihaan_Sheth_Resume_Retail.pdf", "", "", "", "Posting FILLED; walk in anyway", LINKS["academy"]],
 ["Vet Clinic - title TBD", "Athens (TBD)", "TBD", "TBD",
  "Vihaan_Sheth_Resume_VetClinic.pdf", "", "", "", "Confirm NOT licensed Vet-Tech", LINKS["vet"]],
 ["Amazon - Process Assistant (OGA9)", "Jefferson, GA", "~18 mi", "$22.50-24/hr",
  "Vihaan_Sheth_Resume_WarehouseOps.pdf", "", "", "", "Online apply", LINKS["amz_pa"]],
 ["Amazon - Process Assistant #2", "Jefferson, GA", "~18 mi", "$22.50-24/hr",
  "Vihaan_Sheth_Resume_WarehouseOps.pdf", "", "", "", "Same role as above", LINKS["amz_pa2"]],
 ["Amazon - Dock Clerk (OGA9)", "Jefferson, GA", "~18 mi", "$22-24/hr",
  "Vihaan_Sheth_Resume_WarehouseOps.pdf", "", "", "", "Lift up to 49 lbs", LINKS["amz_dock"]],
 ["Uline - Warehouse Associate", "Braselton, GA", "~28 mi", "$26-34/hr",
  "Vihaan_Sheth_Resume_Warehouse.pdf", "", "", "", "Online + Aug 27 event", LINKS["u_wa"]],
 ["Uline - Order Picker", "Braselton, GA", "~28 mi", "$26-32/hr",
  "Vihaan_Sheth_Resume_Warehouse.pdf", "", "", "", "Same as WA", LINKS["u_op"]],
 ["Uline - Warehouse Hiring Event", "Braselton, GA", "~28 mi", "$26-34/hr",
  "Vihaan_Sheth_Resume_Warehouse.pdf", "", "", "", "Register Aug 27, 3-7p", LINKS["u_ev"]],
 ["Uline - Customer Service Rep", "Braselton, GA", "~28 mi", "$25-30/hr",
  "Vihaan_Sheth_Resume_CustomerService.pdf", "", "", "", "Onsite", LINKS["u_csr"]],
 ["Uline - Custom Orders Rep", "Braselton, GA", "~28 mi", "$ n/a",
  "Vihaan_Sheth_Resume_Uline_CustomOrders.pdf", "", "", "", "WEAK: Adobe + 2yr CS", LINKS["u_co"]],
 ["Colonial Buick GMC - Service Tech Apprentice", "Loganville, GA", "~35 mi", "$30-50K",
  "Vihaan_Sheth_Resume.pdf", "", "", "", "Trade; they train", il("d02b00b0045231a9")],
 ["Sosebee Outdoor Power - Service Writer / Sales", "Lawrenceville, GA", "~40 mi", "$50-90K",
  "Vihaan_Sheth_Resume_CustomerService.pdf", "", "", "", "Counter + sales; will train", il("426c5a3c19b36cc7", start=True)],
 ["NAPA - Counter Service (Parts)", "Lawrenceville, GA", "~42 mi", "n/a",
  "Vihaan_Sheth_Resume_Retail.pdf", "", "", "", "Parts counter; will train", il("14b854aaf8b756dc", start=True)],
]
style_sheet(retail, r_head, r_w, r_rows)

# ================= PROFESSIONAL TAB (tracking) =================
pro = wb.create_sheet("Professional (tracking)")
p_head = ["Company / Role", "Location", "Req ID", "Pay", "Resume file",
          "Applied? (Y/N)", "Date applied", "Status", "Interview (X=rejected)", "Notes", "Link"]
p_w = [30, 22, 10, 14, 34, 12, 12, 14, 18, 38, 30]
p_rows = [
 ["Athens Chevrolet - Sales Associate", "Athens, GA", "-", "$36-120K",
  "Vihaan_Sheth_Professional_AthensChevrolet.pdf", "", "", "", "",
  "Exp preferred; local", il("3db1229ccd0223b0")],
 ["Jimmy Britt - Sales & Internet Specialist", "Greensboro, GA", "-", "$65-175K",
  "Vihaan_Sheth_Professional_JimmyBritt.pdf", "", "", "", "",
  "NO exp required - BEST fit", il("be7e3ab7a1ba913e")],
 ["Jefferson Ford - Salesperson", "Jefferson, GA", "-", "$50-85K",
  "Vihaan_Sheth_Professional_JeffersonFord.pdf", "", "", "", "",
  "Sales pref; Reynolds/Excel", il("4878c512e85a6b0d")],
 ["Exotic Luxury Autos - Luxury Car Sales", "Gainesville, GA", "-", "$50-95K",
  "Vihaan_Sheth_Professional_ExoticLuxury.pdf", "", "", "", "",
  "No exp welcomed; Jamal 470-440-9986", il("dcff89bab45b4593")],
 ["Great Day/Patio - Sales Consultant (in-home)", "Flowery Branch, GA", "-", "$150-200K",
  "Vihaan_Sheth_Professional_GreatDay.pdf", "", "", "", "",
  "VIRTUAL INTERVIEW Aug 19, 8a-3p ET; warm leads, no cold calling", il("7e87bbe70465d2a2")],
 ["Stryker - Service Associate (Sustainability)", "Atlanta, GA", "R566637", "~$20-30/hr",
  "Vihaan_Sheth_Professional.pdf", "", "", "", "",
  "HS/GED - you CLEAR this; internal path to sales later", S["svc"]],
 ["Stryker - Assoc. Field Service Tech (Transport)", "NW Atlanta, GA", "R569878", "~$25-35/hr",
  "Vihaan_Sheth_Professional.pdf", "", "", "", "",
  "PREMIER: clears all reqs, best pay; not sales; 21+, nights/weekends", S["fst"]],
 ["Stryker - Assoc. Sales Rep (Sustainability)", "Atlanta, GA", "R568663", "$50K base",
  "Vihaan_Sheth_Professional_Sales.pdf", "", "", "", "",
  "Bachelor's REQUIRED (referral pitch); 0-2yr sales pref; 25% travel", S["sust"]],
 ["Stryker - Assoc. Sales Rep (Neurosurgical)", "Atlanta, GA", "R568348", "$70K base",
  "Vihaan_Sheth_Professional_Sales.pdf", "", "", "", "",
  "Bachelor's REQUIRED (referral pitch)", S["neuro"]],
 ["Stryker - Upper Extremities Sales Associate", "Braselton, GA", "R568538", "$65K base",
  "Vihaan_Sheth_Professional_Sales.pdf", "", "", "", "",
  "Bachelor's OR Associate + prof exp; pref 1yr clinical/sales", S["upper"]],
 ["Stryker - Sales Rep (Orthopaedic Instruments)", "Athens, GA", "R557785", "$ (base+comm)",
  "Vihaan_Sheth_Professional_Sales.pdf", "", "", "", "",
  "VERY WEAK: 5+ yrs sales REQUIRED (but local Athens)", S["ortho"]],
]
style_sheet(pro, p_head, p_w, p_rows)

wb.save(OUT)
print("wrote", OUT, "| route:", len(rt_rows), "| retail:", len(r_rows), "| pro:", len(p_rows))
