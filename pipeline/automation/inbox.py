"""Scan Gmail (in the logged-in browser) for replies to applications.

    python -m pipeline.automation.inbox --account 5 --since 2026/11/28

--account is the /mail/u/N/ index of the inbox in Chrome. Prints sender, subject and
date for anything that looks like an interview invite, assessment or decision, so
it can be matched back to the application it answers.
"""
import argparse
import urllib.parse

from pipeline.automation import webbridge as wb

QUERY = ('(interview OR assessment OR "next steps" OR schedule OR availability OR "phone screen" '
         'OR invited OR "moving forward" OR calendly OR unfortunately OR "not selected") '
         '-category:promotions -subject:"top applicant"')


def scan(account, since):
    q = QUERY + (f" after:{since}" if since else "")
    wb.open_url("https://mail.google.com/mail/u/%d/#search/%s" % (account, urllib.parse.quote(q)), new_tab=True)
    rows = wb.ev_json("""JSON.stringify([...document.querySelectorAll('tr.zA')].map(r=>[
(r.querySelector('.xW')||{}).textContent||'',(r.querySelector('.yW')||{}).textContent||'',(r.querySelector('.y6')||{}).textContent||'']))""", [])
    print(f"inbox u/{account}: {len(rows)} matches")
    for date, sender, subject in rows:
        print(f"  {date:<8} {sender[:28]:<28} {subject[:110]}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--account", type=int, required=True)
    ap.add_argument("--since", help="YYYY/MM/DD")
    a = ap.parse_args()
    scan(a.account, a.since)
