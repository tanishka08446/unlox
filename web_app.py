import streamlit as st
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# --- Page Configuration ---
st.set_page_config(page_title="UNLOX Matchmaker", page_icon="🤝", layout="centered")

# --- Helper Function ---
def calculate_mbti_score(mbti1, mbti2):
    return sum(1 for a, b in zip(mbti1, mbti2) if a == b) / 4.0

# --- Load Data and Initialize Engine ---
# @st.cache_data is a Streamlit trick that makes the data load instantly after the first run!
@st.cache_data 
def load_engine():
    users_df = pd.read_csv("users.csv")
    
    # Put on the Magic Glasses
    users_df['combined_text'] = users_df['professional_summary'] + " " + users_df['about_me']
    vectorizer = TfidfVectorizer(stop_words='english')
    text_vectors = vectorizer.fit_transform(users_df['combined_text'])
    similarity_matrix = cosine_similarity(text_vectors)
    
    return users_df, similarity_matrix

# Try loading the data
try:
    users_df, similarity_matrix = load_engine()
except FileNotFoundError:
    st.error("Error: Make sure 'users.csv' is in the same folder as this script!")
    st.stop()

# Standard Coach Weights
w_text, w_mbti, w_loc = 0.40, 0.40, 0.20

# --- The Matchmaking Function ---
def get_top_5_matches(target_id):
    if target_id not in users_df['user_id'].values:
        return None
    
    idx1 = users_df.index[users_df['user_id'] == target_id][0]
    target_user = users_df.iloc[idx1]
    matches = []
    
    for idx2 in range(len(users_df)):
        if idx1 == idx2:
            continue
        
        match_user = users_df.iloc[idx2]
        
        text_score = similarity_matrix[idx1][idx2]
        mbti_score = calculate_mbti_score(target_user['mbti'], match_user['mbti'])
        loc_score = 1.0 if target_user['location'] == match_user['location'] else 0.0
        
        total_score = (w_text * text_score) + (w_mbti * mbti_score) + (w_loc * loc_score)
        
        matches.append({
            "name": match_user['name'],
            "mbti": match_user['mbti'],
            "location": match_user['location'],
            "profession": match_user['profession'],
            "score": total_score * 100
        })
        
    matches = sorted(matches, key=lambda x: x['score'], reverse=True)
    return target_user, matches[:5]

# ==========================================
# --- THE FRONT-END WEB USER INTERFACE ---
# ==========================================

st.title("🤝 UNLOX Intelligent Matchmaker")
st.write("Discover your perfect professional and personal connections using our Hybrid Recommendation Engine.")
st.markdown("---")

with st.sidebar:
    st.header("🔍 Scout a Player")
    
    # --- WE REMOVED THE OLD search_id LINE AND ADDED THIS INSTEAD ---
    search_id = st.text_input(
        label="Enter User ID:", 
        max_chars=4, 
        placeholder="e.g., U001",
        help="Type a specific ID to see their matches."
    ).upper()
    
    st.caption("Valid range: U001 to U050")
    # -----------------------------------------------------------------
    
    search_clicked = st.button("Find Dream Team", type="primary")

if search_clicked:
    if search_id:
        result = get_top_5_matches(search_id)
        
        if result is None:
            st.error("Player not found! Please try a valid ID.")
        else:
            target_user, top_5 = result
            st.success(f"Matches generated for {target_user['name']}!")
            
            # Show the user who is currently searching
            st.info(f"**Your Profile:** {target_user['mbti']} | {target_user['location']} | {target_user['profession']}")
            
            st.markdown("### 🏆 Top 5 Matches")
            
            # Display matches in neat visual layout
            for i, match in enumerate(top_5, 1):
                st.markdown(f"#### {i}. {match['name']}")
                st.progress(int(match['score'])) 
                st.write(f"**{match['score']:.1f}% Match** | 📍 {match['location']} | 🧠 {match['mbti']} | 💼 {match['profession']}")
                st.markdown("---")
    else:
        st.warning("Please enter an ID in the box in the sidebar first!")