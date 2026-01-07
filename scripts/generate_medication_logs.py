# generate_medication_logs.py
import csv, random
from datetime import timedelta
from config import NUM_USERS, NUM_DAYS, START_DATE, OUTPUT_DIR, RANDOM_SEED

random.seed(RANDOM_SEED)

with open(f"{OUTPUT_DIR}/medication_logs.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["user_id", "date", "medication", "taken"])

    for u in range(NUM_USERS):
        for d in range(NUM_DAYS):
            writer.writerow([
                f"user_{u:04d}",
                (START_DATE + timedelta(days=d)).isoformat(),
                "Metformin",
                random.random() > 0.15  # 15% non-adherence
            ])
