# generate_food_logs.py
import json, random
from datetime import timedelta
from config import NUM_USERS, NUM_DAYS, START_DATE, OUTPUT_DIR, RANDOM_SEED

random.seed(RANDOM_SEED)

foods = [
    ("white_rice", "high", 60),
    ("brown_rice", "medium", 45),
    ("chapati", "medium", 40),
    ("dal", "low", 20),
    ("vegetables", "low", 15)
]

logs = []

for u in range(NUM_USERS):
    for d in range(NUM_DAYS):
        if random.random() < 0.6:  # not logged every day
            day = START_DATE + timedelta(days=d)
            meal_foods = random.sample(foods, 2)

            logs.append({
                "user_id": f"user_{u:04d}",
                "date": day.isoformat(),
                "meal": random.choice(["breakfast", "lunch", "dinner"]),
                "food_items": [
                    {
                        "name": f[0],
                        "carbs_g": f[2],
                        "glycemic_index": f[1]
                    }
                    for f in meal_foods
                ]
            })

with open(f"{OUTPUT_DIR}/food_logs.json", "w") as f:
    json.dump(logs, f, indent=2)
