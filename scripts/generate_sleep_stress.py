# generate_sleep_stress.py
import json, random
from datetime import timedelta
from config import NUM_USERS, NUM_DAYS, START_DATE, OUTPUT_DIR, RANDOM_SEED

random.seed(RANDOM_SEED)

logs = []

for u in range(NUM_USERS):
    for d in range(NUM_DAYS):
        logs.append({
            "user_id": f"user_{u:04d}",
            "date": (START_DATE + timedelta(days=d)).isoformat(),
            "sleep_hours": round(random.uniform(4.5, 7.5), 1),
            "stress_level": random.choice(["low", "medium", "high"])
        })

with open(f"{OUTPUT_DIR}/sleep_stress_logs.json", "w") as f:
    json.dump(logs, f, indent=2)
