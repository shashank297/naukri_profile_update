# naukri_profile_update

Automation scripts for updating resumes on **Naukri** and **Indeed** using Selenium.

## Setup

1. Create and activate a Python virtual environment.
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Create a `.env` file in the project root.

### Required `.env` values

For Naukri:

```env
NAUKRI_USERNAME=your_email_or_username
NAUKRI_PASSWORD=your_password
NAUKRI_RESUME_PATH=/absolute/path/to/resume.pdf
```

For Indeed:

```env
INDEED_USERNAME=your_email
INDEED_PASSWORD=your_password
# Optional: defaults to NAUKRI_RESUME_PATH if omitted
INDEED_RESUME_PATH=/absolute/path/to/resume.pdf
```

## Run

Naukri flow (login, headline toggle, resume upload):

```bash
python main.py
```

Indeed flow (login + resume upload):

```bash
python main_indeed.py
```

Both scripts use lock files (`naukri.lock`, `indeed.lock`) to avoid concurrent executions (using `portalocker` when available and OS-native fallback otherwise).
