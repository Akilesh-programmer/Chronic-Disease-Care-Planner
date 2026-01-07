# config.py
from datetime import date
from pathlib import Path

NUM_USERS = 200
NUM_DAYS = 90

START_DATE = date(2025, 10, 1)
# Resolve an absolute path for the synthetic data folder (project root / synthetic_data)
BASE_DIR = Path(__file__).resolve().parent.parent
OUTPUT_DIR = str((BASE_DIR / "synthetic_data").resolve())

RANDOM_SEED = 42
