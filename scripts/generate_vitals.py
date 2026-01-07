# generate_vitals.py
import csv, random
from datetime import timedelta
from config import NUM_USERS, NUM_DAYS, START_DATE, OUTPUT_DIR, RANDOM_SEED

random.seed(RANDOM_SEED)

with open(f"{OUTPUT_DIR}/vitals_logs.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow([
        "user_id", "date", "time",
        "fasting_glucose", "postprandial_glucose",
        "systolic_bp", "diastolic_bp", "heart_rate"
    ])

    for u in range(NUM_USERS):
        fg = random.randint(130, 180)
        pp = random.randint(180, 260)
        sbp = random.randint(135, 165)
        dbp = random.randint(85, 105)

        for d in range(NUM_DAYS):
            day = START_DATE + timedelta(days=d)

            # gradual improvement or deterioration
            fg += random.randint(-3, 2)
            pp += random.randint(-4, 3)
            sbp += random.randint(-2, 2)
            dbp += random.randint(-2, 2)

            writer.writerow([
                f"user_{u:04d}",
                day.isoformat(),
                "07:30",
                max(90, fg),
                max(120, pp),
                max(110, sbp),
                max(70, dbp),
                random.randint(65, 90)
            ])
