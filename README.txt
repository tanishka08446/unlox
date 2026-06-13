=============================================================================
INTELLIGENT HYBRID RECOMMENDATION SYSTEM
Machine Learning Major Project
=============================================================================

Name: Tanishka Giri
Institution: CMR Institute of Technology,Banglore.

PROJECT OVERVIEW
-----------------------------------------------------------------------------
This project is an intelligent compatibility ecosystem designed to transform 
how individuals discover professional and personal connections. Instead of 
relying solely on rigid static filters, this Python-based matching algorithm 
calculates compatibility scores by combining:
1. Semantic Text Analysis (NLP using TF-IDF and Cosine Similarity)
2. Personality Profiling (MBTI logic matching)
3. Demographic Weights (Location-based scoring)

The system features an adaptive Machine Learning feedback loop that learns 
from user behavior (Accept/Reject actions) to dynamically adjust recommendation 
weights over time using Gradient Descent.

FILES INCLUDED
-----------------------------------------------------------------------------
1. users.csv            - The generated user profile dataset.
2. feedback.csv         - The simulated user interaction history.
3. generate_feedback.py - Data pipeline script to generate the interaction data.
4. ml_layer.py          - The core scoring engine and adaptive ML feedback loop.
5. ui_demo.py           - Interactive terminal UI to view the top 5 matches.
6. nlp_test.py          - Development script for testing text vectorization.
7. README.txt           - Project documentation and performance analysis.

DATASET EXPLANATION
-----------------------------------------------------------------------------
This dataset was synthetically generated to simulate real-world user profiles 
for an intelligent hybrid recommendation system. 

To ensure realistic testing, a custom Python script was utilized to combine 
valid MBTI types, contextual career goals, and personal traits into coherent 
user records representing 50 unique individuals. The feedback dataset contains 
simulated acceptance and rejection behavior to provide a foundation for the 
machine learning training layer.

PERFORMANCE ANALYSIS: THE ADAPTIVE FEEDBACK LOOP
-----------------------------------------------------------------------------
Initial State: 
The system began with static baseline weights applied uniformly to all users: 
- Text Similarity: 40%
- MBTI Match: 40%
- Location: 20%

The Learning Process: 
A Gradient Descent logic loop was implemented to analyze the synthetic user 
behavior contained within `feedback.csv`. By comparing the system's predicted 
compatibility score against the user's actual documented action (1 for Accept, 
0 for Reject), the model successfully calculated an error margin for each interaction.

Results: 
After training on the feedback dataset, the system successfully adjusted its 
scoring weights dynamically on a per-user basis. For example, when observing 
User U001, the system detected a strong preference for personality matches 
despite geographical differences. The algorithm automatically updated the 
weights for U001 to heavily favor MBTI scoring (approx. 49.8%) while lowering 
the importance of Location (approx. 9.4%). This proves that the system can 
successfully learn and adapt to individual human preferences over time, 
dramatically improving recommendation accuracy and personalization.