"""Shared paths and the candidate profile.

Personal details live in profile.json at the repo root (git-ignored). If it is
missing, profile.example.json is used so everything still runs.

Environment overrides (used by the tests):
  JOB_PIPELINE_OUTPUT   folder for generated files (default: <repo>/output)
  JOB_PIPELINE_PROFILE  path to a profile JSON file
"""
import json
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / "output"


def output_root():
    return Path(os.environ.get("JOB_PIPELINE_OUTPUT", OUTPUT))


def output_dir(batch):
    """Folder for one batch of generated resumes, e.g. output/handshake_nov/.

    Resolved when called, not at import, so the output location can change at runtime.
    """
    d = output_root() / batch
    d.mkdir(parents=True, exist_ok=True)
    return str(d) + "/"


def load_profile():
    path = os.environ.get("JOB_PIPELINE_PROFILE")
    path = Path(path) if path else ROOT / "profile.json"
    if not path.exists():
        path = ROOT / "profile.example.json"
    return json.loads(path.read_text())


PROFILE = load_profile()


def contact_line(email=None):
    p = PROFILE
    return f"{p['city']}, {p['state_abbr']} {p['zip']} | {p['phone']} | {email or p['resume_email']}"
