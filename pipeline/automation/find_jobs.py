"""Find jobs on Handshake and triage them before writing any resumes.

    python -m pipeline.automation.find_jobs search  --pages 22 --out output/jobs.json
    python -m pipeline.automation.find_jobs details --jobs output/jobs.json --out output/details.json
    python -m pipeline.automation.find_jobs triage  --details output/details.json

`search` lists remote, no-experience-required jobs. `details` opens each job and saves
the description and apply button type. `triage` flags requirements the candidate
doesn't meet so only real fits get a tailored resume.
"""
import argparse
import json
import os
import re
import time

from pipeline.automation import webbridge as wb

SEARCH_URL = ("https://app.joinhandshake.com/job-search?remoteWork=remote"
              "&experienceLevel=noExperienceRequired&per_page=25&page=%d")

# Titles not worth opening: licensed/commission sales, travel host agencies, senior roles, other languages.
SKIP_TITLE = re.compile(
    r"Primerica|Insurance Agent|Life Insurance|Financial (Services )?Rep|Travel Agent|Travel Advisor|"
    r"Commission Sales|1099|Independent Sales|Ambassador|Unpaid|Volunteer|Senior|Sr\.|Manager|Nurse|"
    r"\bRN\b|Physician|Therap|Clearance|NOT Remote|Bilingual|Spanish|French|German|Japanese|Korean|"
    r"Mandarin|Portuguese|Italian|Arabic", re.I)


def search(pages, out):
    jobs = {}
    for page in range(1, pages + 1):
        wb.open_url(SEARCH_URL % page, new_tab=(page == 1))
        rows = wb.ev_json("""JSON.stringify([...document.querySelectorAll('a[href*="/job-search/"]')]
.map(a=>[a.href.match(/job-search\\/(\\d+)/)?.[1],(a.getAttribute('aria-label')||a.textContent||'').replace(/\\s+/g,' ').slice(0,200)]))""", [])
        new = 0
        for jid, title in rows:
            if jid and title and jid not in jobs and not SKIP_TITLE.search(title):
                jobs[jid] = title
                new += 1
        print(f"page {page}: +{new} ({len(jobs)} total)", flush=True)
    json.dump(jobs, open(out, "w"), indent=1)


def details(jobs_path, out):
    jobs = json.load(open(jobs_path))
    done = json.load(open(out)) if os.path.exists(out) else {}
    for i, jid in enumerate(jobs):
        if jid in done:
            continue
        wb.open_url(wb.hs_job_url(jid), new_tab=(i == 0))
        wb.ev("(()=>{const b=[...document.querySelectorAll('button,a')].find(e=>/^More$/.test((e.innerText||'').trim()));b&&b.click()})()")
        time.sleep(1)
        text = wb.txt(60000)
        start = text.find("At a glance")
        buttons = wb.ev_json("""JSON.stringify([...document.querySelectorAll('button,a')].filter(e=>e.offsetParent!==null)
.map(e=>(e.innerText||'').trim()).filter(t=>/^(Apply|Quick apply|Apply externally|Applied|Withdraw application)$/.test(t)))""", [])
        done[jid] = dict(title=wb.ev("document.title"), buttons=buttons,
                         text=text[start:start + 10000] if start >= 0 else "")
        json.dump(done, open(out, "w"))  # save as we go so a crash loses nothing
        print(jid, str(done[jid]["title"])[:70], buttons[:1], flush=True)


def flags(text):
    """Requirements that rule a job out for this candidate (no degree yet, <1 yr formal experience)."""
    f = []
    low = text.lower()
    m = re.search(r"bachelor'?s?[^.\n]{0,80}", text, re.I)
    if m and not re.search(r"prefer|plus|or equivalent|not required|nice to have|bonus",
                           m.group(0) + text[m.end():m.end() + 60], re.I):
        f.append("BACHELORS")
    for m in re.finditer(r"(\d)\+?\s*(?:-|–|to)?\s*\d*\s*\+?\s*years?", text):
        ctx = text[max(0, m.start() - 60):m.end() + 60]
        if int(m.group(1)) >= 1 and "experience" in ctx.lower() and not re.search(r"prefer|plus|bonus|ideal|nice", ctx, re.I):
            f.append("YEARS:" + m.group(0))
            break
    if re.search(r"must (reside|live|be located|be based) in(?! the (united states|us|u\.s))", low):
        f.append("LOCATION")
    if re.search(r"clearance|licensed|license required|series [67]", low):
        f.append("LICENSE")
    if re.search(r"commission[- ]only|100% commission|1099", low):
        f.append("COMMISSION_ONLY")
    if re.search(r"four-year|4-year college", low):
        f.append("FOUR_YEAR_SCHOOL")
    return f


def triage(details_path):
    rows = []
    for jid, d in json.load(open(details_path)).items():
        f = flags(d["text"]) if d["text"] else ["NO_DESCRIPTION"]
        rows.append((not f, jid, ",".join(f) or "OK", d["title"], (d["buttons"] or ["-"])[0]))
    for ok, jid, f, title, btn in sorted(rows, reverse=True):
        print(f"{jid}  {f:<22} {btn:<16} {str(title)[:80]}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("step", choices=["search", "details", "triage"])
    ap.add_argument("--pages", type=int, default=22)
    ap.add_argument("--jobs", default="output/jobs.json")
    ap.add_argument("--details", default="output/details.json")
    ap.add_argument("--out")
    a = ap.parse_args()
    os.makedirs("output", exist_ok=True)
    if a.step == "search":
        search(a.pages, a.out or a.jobs)
    elif a.step == "details":
        details(a.jobs, a.out or a.details)
    else:
        triage(a.details)
