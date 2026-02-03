# constants.py
import os
from pathlib import Path
from dotenv import load_dotenv

# Load .env file
load_dotenv()

USERNAME = os.getenv("NAUKRI_USERNAME")
PASSWORD = os.getenv("NAUKRI_PASSWORD")
RESUME_PATH = os.getenv("NAUKRI_RESUME_PATH")

# ---- VALIDATION (fail fast) ----
if not USERNAME or not PASSWORD or not RESUME_PATH:
    raise RuntimeError(
        "Missing environment variables. "
        "Check .env for NAUKRI_USERNAME, NAUKRI_PASSWORD, NAUKRI_RESUME_PATH"
    )

resume_file = Path(RESUME_PATH)
if not resume_file.exists():
    raise RuntimeError(f"Resume file not found: {RESUME_PATH}")

if resume_file.suffix.lower() != ".pdf":
    raise RuntimeError("Resume must be a PDF file")
