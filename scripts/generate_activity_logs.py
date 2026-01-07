# generate_activity_logs.py
import json, random
from datetime import timedelta
from config import NUM_USERS, NUM_DAYS, START_DATE, OUTPUT_DIR, RANDOM_SEED

random.seed(RANDOM_SEED)

logs = []

for u in range(NUM_USERS):
    for d in range(NUM_DAYS):
        if random.random() < 0.4:
            logs.append({
                "user_id": f"user_{u:04d}",
                "date": (START_DATE + timedelta(days=d)).isoformat(),
                "activity": "walking",
                "duration_minutes": random.randint(10, 60),
                "intensity": random.choice(["low", "moderate"])
            })

with open(f"{OUTPUT_DIR}/activity_logs.json", "w") as f:
    json.dump(logs, f, indent=2)
