
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# -----------------------------
# Step 1: Simulated Resume Text
# -----------------------------
print("Step 1: Resume Parsing (Simulated)")
resume_text = """
John Doe
Python Developer with 3 years experience
Skills: Python, Flask, SQL, APIs, Docker
Worked on web applications, database management, and REST APIs
"""
print("Resume Text Loaded:")
print(resume_text)
print("\n--------------------------------\n")

# -----------------------------
# Step 2: Input Job Description
# -----------------------------
print("Step 2: Job Description Input")
print("Enter Job Description (press Enter twice to finish):")
job_desc_lines = []
while True:
    line = input()
    if line == "":
        break
    job_desc_lines.append(line)
job_desc = " ".join(job_desc_lines)
print("\nJob Description:")
print(job_desc)
print("\n--------------------------------\n")

# -----------------------------
# Step 3: Keyword Extraction (Resume & Job)
# -----------------------------
print("Step 3: Keyword Extraction")
resume_words = set(resume_text.lower().replace("\n"," ").split())
job_words = set(job_desc.lower().replace("\n"," ").split())
print("Resume Keywords:", list(resume_words)[:15], "...")
print("Job Keywords:", list(job_words)[:15], "...")
print("\n--------------------------------\n")

# -----------------------------
# Step 4: Similarity Scoring
# -----------------------------
print("Step 4: Resume-Job Similarity Score")
vectorizer = TfidfVectorizer(stop_words='english')
tfidf = vectorizer.fit_transform([resume_text, job_desc])
score = cosine_similarity(tfidf[0:1], tfidf[1:2])[0][0]
print(f"Resume Match Score: {round(score*100,2)}%")
print("\n--------------------------------\n")

# -----------------------------
# Step 5: Improvement Suggestions
# -----------------------------
print("Step 5: Improvement Suggestions")
missing_keywords = job_words - resume_words
if missing_keywords:
    print("Add or highlight these keywords in your resume:")
    for word in list(missing_keywords)[:20]:  # show top 20 missing
        print("-", word)
else:
    print("Your resume already covers all keywords from the job description!")

print("\n--------------------------------")
print("✅ Resume Evaluation Completed")
