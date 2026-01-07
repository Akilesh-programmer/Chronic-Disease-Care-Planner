# generate_user_profiles.py
import json
import random
from pathlib import Path
from config import NUM_USERS, OUTPUT_DIR, RANDOM_SEED

random.seed(RANDOM_SEED)

conditions = [
    ["type2_diabetes"],
    ["hypertension"],
    ["type2_diabetes", "hypertension"]
]

profiles = []

for i in range(NUM_USERS):
    profiles.append({
        "user_id": f"user_{i:04d}",
        "age": random.randint(35, 75),
        "gender": random.choice(["male", "female"]),
        "conditions": random.choice(conditions),
        "preferred_language": random.choice(["en", "ta", "hi"]),
        "diet_preference": random.choice(["vegetarian", "mixed"]),
        "activity_level": random.choice(["low", "moderate"]),
        "medications": [
            {"name": "Metformin", "dose_mg": 500, "frequency": "twice_daily"}
        ]
    })

# Ensure output directory exists
Path(OUTPUT_DIR).mkdir(parents=True, exist_ok=True)
output_path = Path(OUTPUT_DIR) / "user_profiles.json"
with open(output_path, "w") as f:
    json.dump(profiles, f, indent=2)
