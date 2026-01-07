# generate_symptoms.py
import json, random
from datetime import timedelta
from config import NUM_USERS, NUM_DAYS, START_DATE, OUTPUT_DIR, RANDOM_SEED

random.seed(RANDOM_SEED)

symptoms = ["headache", "dizziness", "blurred_vision"]

logs = []

for u in range(NUM_USERS):
    for d in range(NUM_DAYS):
        if random.random() < 0.05:
            logs.append({
                "user_id": f"user_{u:04d}",
                "date": (START_DATE + timedelta(days=d)).isoformat(),
                "symptoms": random.sample(symptoms, random.randint(1, 2)),
                "severity": random.choice(["mild", "moderate", "severe"])
            })

with open(f"{OUTPUT_DIR}/symptom_logs.json", "w") as f:
    json.dump(logs, f, indent=2)
