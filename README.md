# job-appl-pipeline

A personal pipeline for running a job search: it finds openings, screens them against
what I actually qualify for, generates a one-page resume tailored to each posting,
fills out applications in a real browser, and checks my inbox for replies.

I built it while applying to hourly, front-desk, sales-development and AI-training
roles in late 2026, and I use it daily. It has produced 120+ tailored resumes.

## How it works

```
find jobs ──► triage ──► tailor resume ──► fill application ──► check inbox
(Handshake)   (rules)    (ReportLab)       (browser automation)  (Gmail)
```

1. **Find** - `find_jobs search` walks Handshake's remote, no-experience-required
   listings and drops titles that are never a fit (licensed/commission-only sales,
   senior roles, other languages).
2. **Triage** - `find_jobs details` saves each description; `find_jobs triage` flags hard
   requirements I don't meet (bachelor's required, 1+ years required, must live in a
   specific state, license/clearance, commission-only, four-year school only).
   Anything flagged is skipped, so only real fits get a resume.
3. **Tailor** - each posting gets an entry in a variant file (a summary written for that
   job, plus the right mix of experience bullets and skills). One command renders the
   PDFs. All claims come from one set of verified building blocks, so tailoring changes
   emphasis, never facts.
4. **Apply** - `automation/webbridge.py` drives a logged-in Chrome through the Kimi
   WebBridge daemon: Handshake Quick Apply, and Lever, Ashby, Rippling and ClearCompany
   forms. Screening questions it can't answer from the profile are left for me.
5. **Follow up** - `automation/inbox.py` searches Gmail for interview invites,
   assessments and rejections so they can be matched to applications.

## Layout

```
pipeline/
  config.py              paths + loads profile.json (falls back to profile.example.json)
  resume/
    technical.py         template with a projects section (AI, sales, ops roles)
    retail.py            template for hourly / front-desk roles
    professional.py      earlier sales template
  variants/              one file per batch of applications; N.pdf = job #N
    handshake_nov.py     38 Handshake postings, grouped by category
    remote_tech.py       remote tech/AI roles; holds the shared verified bullet blocks
    front_desk_oct.py    26 local front-desk / office roles
    ...
  automation/
    webbridge.py         browser client, form helpers, ATS adapters
    find_jobs.py         search -> details -> triage
    inbox.py             reply scanner
tools/build_tracker.py   Excel tracker of target employers
profile.example.json     contact details template (copy to profile.json)
```

## Setup

```bash
pip install -r requirements.txt
cp profile.example.json profile.json   # then fill in your details
```

`profile.json` is git-ignored. Generated PDFs go to `output/` (also ignored).

## Usage

```bash
# render every resume in a batch, or only some jobs
python -m pipeline.variants.handshake_nov
python -m pipeline.variants.handshake_nov 12 13 14

# job discovery (needs Chrome + the Kimi WebBridge daemon running)
python -m pipeline.automation.find_jobs search --pages 22
python -m pipeline.automation.find_jobs details
python -m pipeline.automation.find_jobs triage

# replies
python -m pipeline.automation.inbox --account 5 --since 2026/11/28
```

## Running tests

```bash
pip install -r requirements-dev.txt
python -m pytest
```

The suite renders every batch into a temporary folder and checks each resume is one
page and uses the profile header, checks batches that share a template don't write into
each other's folders, and covers the triage rules (`tests/test_triage.py`) with real
wording from postings: required vs. preferred, "0-2 years", "6 months - 2 years",
"no bachelor's required", location limits, commission-only. Tests always run against
`profile.example.json`, never your real profile.

## Design notes

- **Content separate from layout.** Templates own layout only; variants supply text.
  Experience bullets live in shared dictionaries so a fact is written once and reused.
- **One page, always.** Every variant is rendered and page-counted; a batch that spills
  onto two pages is a bug.
- **React-friendly form filling.** Most ATS forms are React apps that ignore plain
  `value =` assignments. The helpers use the native value setter plus input/change
  events, call react-select's `selectOption` through the component fiber, and fall back
  to real CDP mouse and keyboard events for date pickers and comboboxes.
- **Capturing external apply links.** Handshake opens employer sites with
  `window.open('about:blank')` and sets the URL afterwards, so `hs_external_link`
  replaces `window.open` with a stub window that records the destination.
- **Humans stay in the loop.** CAPTCHAs, account creation and questions only the
  candidate can answer are never automated.

Built with Claude Code as a pair programmer.
