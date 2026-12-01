"""find_jobs.flags(): hard requirements vs. soft preferences."""
import pytest

from pipeline.automation.find_jobs import flags


@pytest.mark.parametrize("text, expected", [
    # bachelor's degree
    ("Bachelor's degree required.", ["BACHELORS"]),
    ("Completed bachelor’s degree required", ["BACHELORS"]),
    ("Bachelor's degree preferred.", []),
    ("Bachelor's degree or equivalent experience", []),
    ("Bachelor’s degree in Business (preferred but not required).", []),
    ("No bachelor's degree required - we train you.", []),
    # years of experience
    ("2+ years of B2B sales experience required", ["YEARS:2+ years"]),
    ("Requirements: 1-2 years customer service experience", ["YEARS:1-2 years"]),
    ("3+ years of experience preferred", []),
    ("1-2 years of customer service experience is a plus", []),
    ("0–2 years of experience; internships count", []),
    ("6 months – 2 years claim processing experience", []),
    ("For over 30 years of experience serving clients, we have led the market.", []),
    # location
    ("Must reside in Texas and be within 50 miles of San Antonio", ["LOCATION"]),
    ("Must reside within 50 miles of San Antonio", ["LOCATION"]),
    ("Remote - must be located in the United States", []),
    ("You must be located in the US", []),
    # other hard stops
    ("This position requires an active Public Trust clearance", ["LICENSE"]),
    ("Commission-only role with uncapped earnings", ["COMMISSION_ONLY"]),
    ("This is a performance-based, success-fee only contract", ["COMMISSION_ONLY"]),
    ("1099 independent contractor, $21/hr", []),
    ("Open to students at four-year colleges and universities", ["FOUR_YEAR_SCHOOL"]),
    ("Open to students at four year universities", ["FOUR_YEAR_SCHOOL"]),
    # nothing at all
    ("No experience needed. Training provided.", []),
])
def test_flags(text, expected):
    assert flags(text) == expected


def test_multiple_flags():
    text = "Bachelor's degree required. 2+ years of sales experience required. Must reside in Ohio."
    assert flags(text) == ["BACHELORS", "YEARS:2+ years", "LOCATION"]
