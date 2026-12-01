# Roadmap

Where this project is going, roughly in order. Earlier items make later ones easier.

## 1. Tests
There are none yet, and everything below is safer with them.
- Every variant renders and stays on one page (`pytest` over all batches).
- `find_jobs.flags()` against a set of saved job descriptions with known answers
  (bachelor's required vs. preferred, "1+ years" vs. "1+ years preferred", location limits).
- Form helpers against saved HTML snapshots of Lever / Ashby / Rippling pages, so a site
  redesign shows up as a failing test instead of a silent bad application.

## 2. Application database
Replace the loose JSON files and the Excel tracker with SQLite.
- Tables: `jobs`, `applications` (job, resume file, date, channel, status), `replies`.
- One place to answer "did I already apply here?" and "what happened with X?".
- `tools/build_tracker.py` becomes an export from the database.

## 3. Resume content as data
Move summaries, bullets and skills out of Python dicts into YAML.
- Templates read the data; variants become short files that pick blocks and add a summary.
- Validation: every bullet comes from the verified block library, so tailoring can change
  emphasis but never invent experience.

## 4. One CLI
`jobs find | triage | build | apply | inbox | status` instead of separate scripts,
with consistent flags and output.

## 5. ATS adapters as classes
- A base `Adapter` with `open()`, `fill(profile)`, `answer(questions)`, `submit()`, `verify()`.
- Subclasses for Handshake, Lever, Ashby, Rippling, Greenhouse, ClearCompany.
- Shared retries, timeouts and screenshots on failure; never submit if a required
  question has no known answer.

## 6. Smarter triage
- Score fit (0-100) instead of pass/fail, with the reasons listed.
- Learn from outcomes: which kinds of postings actually lead to replies.

## 7. AI-assisted tailoring
- Draft the per-job summary from the description with the Claude API.
- Guardrails: draft only from verified facts, check the one-page limit, and keep a
  human review step before anything is sent.

## 8. Reply tracking
- Gmail API instead of reading the web UI.
- Match each reply (interview, assessment, rejection) to its application automatically
  and update the database.
- Flag likely scams (brand-new domains, mismatched company names, requests for
  personal or financial info).

## 9. Dashboard
A small local page showing the funnel: found → applied → replied → interview → offer,
by source and job type.
