import os
from pathlib import Path
from dotenv import load_dotenv

# Load .env file
load_dotenv()

NAUKRI_USERNAME = os.getenv("NAUKRI_USERNAME")
NAUKRI_PASSWORD = os.getenv("NAUKRI_PASSWORD")
NAUKRI_RESUME_PATH = os.getenv("NAUKRI_RESUME_PATH")

INDEED_USERNAME = os.getenv("INDEED_USERNAME")
INDEED_PASSWORD = os.getenv("INDEED_PASSWORD")
INDEED_RESUME_PATH = os.getenv("INDEED_RESUME_PATH", NAUKRI_RESUME_PATH)


def _validate_resume_path(path_value: str | None, owner: str) -> None:
    if not path_value:
        raise RuntimeError(f"Missing resume path for {owner}")

    resume_file = Path(path_value)
    if not resume_file.exists():
        raise RuntimeError(f"Resume file not found for {owner}: {path_value}")

    if resume_file.suffix.lower() != ".pdf":
        raise RuntimeError(f"Resume for {owner} must be a PDF file")


def validate_naukri_env() -> None:
    if not NAUKRI_USERNAME or not NAUKRI_PASSWORD or not NAUKRI_RESUME_PATH:
        raise RuntimeError(
            "Missing environment variables. "
            "Check .env for NAUKRI_USERNAME, NAUKRI_PASSWORD, NAUKRI_RESUME_PATH"
        )

    _validate_resume_path(NAUKRI_RESUME_PATH, "Naukri")


def validate_indeed_env() -> None:
    if not INDEED_USERNAME or not INDEED_PASSWORD or not INDEED_RESUME_PATH:
        raise RuntimeError(
            "Missing environment variables. "
            "Check .env for INDEED_USERNAME, INDEED_PASSWORD, INDEED_RESUME_PATH"
        )

    _validate_resume_path(INDEED_RESUME_PATH, "Indeed")
