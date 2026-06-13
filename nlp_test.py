import pandas as pd
import random
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# --- Helper Function for MBTI Scoring ---
def calculate_mbti_score(mbti1, mbti2):
    """Scores MBTI based on how many letters match (0 to 100%)"""
    matches = sum(1 for a, b in zip(mbti1, mbti2) if a == b)
    return (matches / 4) * 100

# 1. Load your newly drafted roster
print("Loading players...\n")
df = pd.read_csv("users.csv")

# 2. Put on the Magic Glasses (TF-IDF Vectorizer)
df['combined_text'] = df['professional_summary'] + " " + df['about_me']
vectorizer = TfidfVectorizer(stop_words='english')
text_vectors = vectorizer.fit_transform(df['combined_text'])
similarity_matrix = cosine_similarity(text_vectors)

# 3. Pick two random players
p1_idx = random.randint(0, 49)
p2_idx = random.randint(0, 49)
while p1_idx == p2_idx:
    p2_idx = random.randint(0, 49)

# 4. Extract all their data
player_1 = df.iloc[p1_idx]
player_2 = df.iloc[p2_idx]

# 5. Calculate the 3 individual scores
# Score A: Text (from our matrix)
text_score = similarity_matrix[p1_idx][p2_idx] * 100

# Score B: Location (100 if same, 0 if different)
location_score = 100 if player_1['location'] == player_2['location'] else 0

# Score C: MBTI (using our helper function)
mbti_score = calculate_mbti_score(player_1['mbti'], player_2['mbti'])

# 6. Apply the Core Weighted Formula! (40% Text, 40% MBTI, 20% Location)
w1, w2, w3 = 0.40, 0.40, 0.20
total_score = (w1 * text_score) + (w2 * mbti_score) + (w3 * location_score)

# 7. Print the Final Report
print("--- FULL MATCHMAKING REPORT ---")
print(f"Player 1: {player_1['name']} | City: {player_1['location']} | MBTI: {player_1['mbti']}")
print(f"Player 2: {player_2['name']} | City: {player_2['location']} | MBTI: {player_2['mbti']}\n")

print(f"Text Similarity Score: {text_score:.2f}%")
print(f"Location Match Score:  {location_score:.2f}%")
print(f"MBTI Match Score:      {mbti_score:.2f}%")
print("-" * 30)
print(f"FINAL COMPATIBILITY:   {total_score:.2f}%")