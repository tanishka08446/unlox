import pandas as pd
import random

# --- Data Banks for Generation ---
names = ["Aarav", "Neha", "Rohan", "Priya", "Vikram", "Ananya", "Rahul", "Sneh", "Karan", "Meera"]
locations = ["Bangalore", "Mumbai", "Delhi", "Hyderabad", "Pune"]
professions = ["Data Analyst", "Software Engineer", "Product Manager", "UX Designer", "Marketing Specialist"]
interests_list = ["Data", "Fitness", "Teaching", "Photography", "Reading", "Gaming", "Traveling", "Music", "Cooking"]
mbti_types = ["INTJ", "INTP", "ENTJ", "ENTP", "INFJ", "INFP", "ENFJ", "ENFP", "ISTJ", "ISFJ", "ESTJ", "ESFJ", "ISTP", "ISFP", "ESTP", "ESFP"]

# --- Text Templates ---
prof_summaries = [
    "Data professional with experience in healthcare analytics, skilled in SQL, Python, and business reporting.",
    "Creative UX Designer passionate about building accessible and user-centric web applications.",
    "Software Engineer specializing in scalable backend systems and API development.",
    "Driven Product Manager focused on bridging the gap between engineering and user needs.",
    "Marketing specialist with a knack for data-driven campaign management and SEO."
]

about_mes = [
    "I enjoy solving real-world problems, mentoring juniors, and working in collaborative team environments.",
    "Love fitness, weekend trekking, and exploring new coffee shops in the city.",
    "Tech enthusiast who enjoys hackathons, reading sci-fi, and continuous learning.",
    "Introverted but highly collaborative. I value deep conversations and structured work routines.",
    "Always looking for the next big adventure. Big fan of team sports and community volunteering."
]

# --- Generate Users ---
users_data = []
for i in range(1, 51): # Generating 50 users
    user = {
        "user_id": f"U{i:03d}",
        "name": random.choice(names) + str(i), # Adding number to ensure unique names for this simple script
        "age": random.randint(20, 45),
        "location": random.choice(locations),
        "profession": random.choice(professions),
        "experience_years": random.randint(1, 15),
        "professional_summary": random.choice(prof_summaries),
        "about_me": random.choice(about_mes),
        "mbti": random.choice(mbti_types),
        "interests": ", ".join(random.sample(interests_list, 3))
    }
    users_data.append(user)

# --- Save to CSV ---
df = pd.DataFrame(users_data)
df.to_csv("users.csv", index=False)
print("Success! users.csv has been generated with 50 realistic profiles.")