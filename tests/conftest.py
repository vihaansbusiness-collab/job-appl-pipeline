"""Test setup: always use the example profile, never the real profile.json.

This runs before any `pipeline` module is imported, so config.PROFILE picks it up.
"""
import os
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
os.environ["JOB_PIPELINE_PROFILE"] = str(ROOT / "profile.example.json")
sys.path.insert(0, str(ROOT))
