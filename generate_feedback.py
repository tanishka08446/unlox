import pandas as pd
import random
from datetime import datetime, timedelta

# 1. Load the roster to get our valid User IDs
print("Loading user IDs...")
try:
    users_df = pd.read_csv("users.csv")
    user_ids = users_df['user_id'].tolist()
except FileNotFoundError:
    print("Error: Make sure users.csv is in the same folder!")
    exit()

feedback_data = []

# 2. Generate 5 to 10 random interactions for EVERY single user
for viewer_id in user_ids:
    num_interactions = random.randint(5, 10)
    
    # Get a list of everyone else (you can't match with yourself!)
    possible_matches = [uid for uid in user_ids if uid != viewer_id]
    
    # Pick random people to show to the viewer
    matched_ids = random.sample(possible_matches, num_interactions)

    for match_id in matched_ids:
        # Randomly Accept (1) or Reject (0)
        action = random.choice([0, 1])
        
        # Give it a random date from the last 30 days
        random_days_ago = random.randint(0, 30)
        timestamp = (datetime.now() - timedelta(days=random_days_ago)).strftime('%Y-%m-%d')

        # Add the record to our game tape
        feedback_data.append({
            "user_id": viewer_id,
            "matched_user_id": match_id,
            "action": action,
            "timestamp": timestamp
        })

# 3. Save the final Replay Reel
feedback_df = pd.DataFrame(feedback_data)
feedback_df.to_csv("feedback.csv", index=False)
print(f"Success! feedback.csv has been generated with {len(feedback_df)} simulated interactions.")