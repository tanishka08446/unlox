import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# --- Helper Function ---
def calculate_mbti_score(mbti1, mbti2):
    return sum(1 for a, b in zip(mbti1, mbti2) if a == b) / 4.0

# 1. Load the Roster and the Game Tape
print("Loading data...")
users_df = pd.read_csv("users.csv")
feedback_df = pd.read_csv("feedback.csv")

# 2. Setup the Magic Glasses
users_df['combined_text'] = users_df['professional_summary'] + " " + users_df['about_me']
vectorizer = TfidfVectorizer(stop_words='english')
text_vectors = vectorizer.fit_transform(users_df['combined_text'])
similarity_matrix = cosine_similarity(text_vectors)

# 3. Pick a specific user to train the coach for
target_user = "U005"
user_feedback = feedback_df[feedback_df['user_id'] == target_user]

# The Coach's Starting Strategy (Default Weights)
w_text = 0.40
w_mbti = 0.40
w_loc = 0.20
learning_rate = 0.1 # This is how fast the coach learns!

print(f"\n--- TRAINING CAMP FOR {target_user} ---")
print(f"Starting Weights -> Text: {w_text*100:.0f}%, MBTI: {w_mbti*100:.0f}%, Location: {w_loc*100:.0f}%")

# 4. Watch the tape and adjust! (The Gradient Descent Loop)
for _, row in user_feedback.iterrows():
    match_id = row['matched_user_id']
    actual_action = row['action'] # 1 (Accept) or 0 (Reject)
    
    # Find their index numbers in the roster
    idx1 = users_df.index[users_df['user_id'] == target_user][0]
    idx2 = users_df.index[users_df['user_id'] == match_id][0]
    
    # Get the raw scores (between 0.0 and 1.0)
    text_score = similarity_matrix[idx1][idx2]
    mbti_score = calculate_mbti_score(users_df.iloc[idx1]['mbti'], users_df.iloc[idx2]['mbti'])
    loc_score = 1.0 if users_df.iloc[idx1]['location'] == users_df.iloc[idx2]['location'] else 0.0
    
    # What did the coach predict?
    predicted_score = (w_text * text_score) + (w_mbti * mbti_score) + (w_loc * loc_score)
    
    # Calculate the Error
    error = actual_action - predicted_score
    
    # The Magic ML Step: Adjust weights based on the error
    w_text += learning_rate * error * text_score
    w_mbti += learning_rate * error * mbti_score
    w_loc  += learning_rate * error * loc_score
    
    # Keep weights above 0
    w_text, w_mbti, w_loc = max(0, w_text), max(0, w_mbti), max(0, w_loc)
    
    # Normalize weights so they always equal exactly 100%
    total_w = w_text + w_mbti + w_loc
    if total_w > 0:
        w_text /= total_w
        w_mbti /= total_w
        w_loc /= total_w

print("\n--- FINAL STRATEGY AFTER WATCHING TAPE ---")
print(f"New Text Weight:     {w_text * 100:.2f}%")
print(f"New MBTI Weight:     {w_mbti * 100:.2f}%")
print(f"New Location Weight: {w_loc * 100:.2f}%")