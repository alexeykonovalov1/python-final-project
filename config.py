# CIS-117 Final Project — Numerical Integration Lab
# Local paths and configuration.

from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent
DATABASE_PATH = PROJECT_DIR / "experiments.sqlite3"
ENV_PATH = PROJECT_DIR / ".env"

# TODO: Load GEMINI_API_KEY and GEMINI_MODEL from local configuration
# when the Gemini integration is implemented.
