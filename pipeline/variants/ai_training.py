"""One resume for online AI-training / remote contract platforms (Alignerr, Mercor,
Invisible, Respondent). Uses the technical track in professional resumes/build_ai_resume.py."""
from pipeline.config import PROFILE, output_dir
from pipeline.resume import technical as A
BATCH = "ai_training"

S = {s[0]: s for s in A.SYSTEMS_CORE}

def build_all(only=None):
    """Render the single AI-training resume. Returns the file path in a list."""
    A.OUTDIR = output_dir(BATCH)
    A.build(
        "Vihaan_Sheth_Resume.pdf",
        summary=(
            "Detail-oriented generalist with a communication, STEM, finance and hands-on AI "
            "background. I earned a bachelor's in Communication from Texas A&amp;M, with coursework "
            "in calculus, chemistry, biology, physics and finance, and am now taking business "
            "administration courses. I tutored classmates in all four sciences and build Python and LLM tools "
            "almost every day - so I can check a model's answer for correctness, explain exactly "
            "where it went wrong, and write clear, rubric-based feedback. Fast, careful, and "
            "comfortable working independently and remotely."),
        systems_title="AI &amp; CODING PROJECTS",
        systems=[
            S["AI Verification Layer"],
            S["Multi-Agent Simulation Engine"],
            S["Lead Data Pipeline"],
            S["Document Automation"],
        ],
        exp={"gd": None},
        post_exp=[
            ("Peer Tutor", "College Station, TX", "Calculus, Chemistry, Biology &amp; Physics",
             "2023 - 2025",
             [("Explaining the Why", "Walked classmates through problems step by step, found "
               "where their reasoning broke down, and explained the fix in plain terms.")]),
        ],
        skills_lines=[
            ("AI Evaluation", "comparing and ranking LLM responses, fact-checking, spotting "
             "hallucinations and instruction-following errors, rubric-based scoring, prompt "
             "writing, clear written explanations."),
            ("Coding", "Python (requests, pandas, BeautifulSoup, openpyxl), JavaScript, HTML/CSS, "
             "Bash, REST APIs; Claude API and Claude Code, Gemini, Groq / OpenAI-compatible APIs."),
            ("Subjects", "calculus, general chemistry, biology, physics (university level); "
             "finance and business; strong written English."),
        ],
        education=[
            ("Texas A&amp;M University", "College Station, TX",
             "Bachelor of Arts, Communication; Finance Coursework", "Graduated Dec 2025"),
            ("Blinn College", "Online", "Business Administration Coursework", "Current"),
        ],
        email=PROFILE.get("ai_training_email"))
    return [A.OUTDIR + "Vihaan_Sheth_Resume.pdf"]


if __name__ == "__main__":
    build_all()
