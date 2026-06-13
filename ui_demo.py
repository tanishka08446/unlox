import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# --- Helper Function ---
def calculate_mbti_score(mbti1, mbti2):
    return sum(1 for a, b in zip(mbti1, mbti2) if a == b) / 4.0

print("Booting up the Matchmaker Engine...")

# 1. Load the Roster
try:
    users_df = pd.read_csv("users.csv")
except FileNotFoundError:
    print("Error: Make sure users.csv is in the same folder!")
    exit()

# 2. Put on the Magic Glasses
users_df['combined_text'] = users_df['professional_summary'] + " " + users_df['about_me']
vectorizer = TfidfVectorizer(stop_words='english')
text_vectors = vectorizer.fit_transform(users_df['combined_text'])
similarity_matrix = cosine_similarity(text_vectors)

# Standard Coach Weights
w_text, w_mbti, w_loc = 0.40, 0.40, 0.20

# 3. The Matchmaking Function
def get_top_5_matches(target_id):
    # Check if the player exists
    if target_id not in users_df['user_id'].values:
        return None
    
    # Find the target player's exact row number
    idx1 = users_df.index[users_df['user_id'] == target_id][0]
    target_user = users_df.iloc[idx1]
    
    matches = []
    
    # Compare them against everyone else!
    for idx2 in range(len(users_df)):
        if idx1 == idx2:
            continue # Skip comparing them to themselves
        
        match_user = users_df.iloc[idx2]
        
        # Calculate the 3 scores
        text_score = similarity_matrix[idx1][idx2]
        mbti_score = calculate_mbti_score(target_user['mbti'], match_user['mbti'])
        loc_score = 1.0 if target_user['location'] == match_user['location'] else 0.0
        
        # Final calculation
        total_score = (w_text * text_score) + (w_mbti * mbti_score) + (w_loc * loc_score)
        
        matches.append({
            "name": match_user['name'],
            "mbti": match_user['mbti'],
            "location": match_user['location'],
            "score": total_score * 100
        })
        
    # Sort the list so the highest scores are at the top
    matches = sorted(matches, key=lambda x: x['score'], reverse=True)
    return matches[:5] # Return only the top 5

# 4. The Interactive User Interface
while True:
    print("\n" + "="*50)
    search_id = input("Enter a User ID (e.g., U001) or type 'quit' to exit: ")
    
    if search_id.lower() == 'quit':
        print("Shutting down the Matchmaker. Goodbye!")
        break
        
    top_5 = get_top_5_matches(search_id.upper())
    
    if top_5 is None:
        print("Player not found! Please try a valid ID like U001 to U050.")
    else:
        print(f"\n🏆 --- TOP 5 MATCHES FOR {search_id.upper()} --- 🏆")
        for i, match in enumerate(top_5, 1):
            print(f"{i}. {match['name']} | Match Score: {match['score']:.1f}%")
            print(f"   City: {match['location']} | Personality: {match['mbti']}\n")