# CIS-117 Final Project — Numerical Integration Lab
# Local paths and configuration.

from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent
DATABASE_PATH = PROJECT_DIR / "experiments.sqlite3"
ENV_PATH = PROJECT_DIR / ".env"
