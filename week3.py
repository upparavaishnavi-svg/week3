# Week 3 - AI Recommendation Logic
# DecodeLabs AI Internship

print("=" * 60)
print("      AI TECH STACK RECOMMENDATION SYSTEM")
print("=" * 60)

# Dataset
jobs = {
    "Data Scientist": [
        "python",
        "machine learning",
        "sql",
        "data analysis",
        "statistics"
    ],

    "Web Developer": [
        "html",
        "css",
        "javascript",
        "react",
        "nodejs"
    ],

    "Backend Developer": [
        "python",
        "java",
        "sql",
        "api",
        "django"
    ],

    "DevOps Engineer": [
        "linux",
        "docker",
        "kubernetes",
        "aws",
        "cloud"
    ],

    "AI Engineer": [
        "python",
        "machine learning",
        "deep learning",
        "tensorflow",
        "pytorch"
    ],

    "Cyber Security Analyst": [
        "networking",
        "linux",
        "security",
        "ethical hacking",
        "python"
    ]
}

print("\nEnter at least THREE skills.")
print("Example: python, sql, machine learning\n")

user_input = input("Your Skills : ")

user_skills = [skill.strip().lower() for skill in user_input.split(",")]

print("\nMatching Skills...\n")

scores = {}

for job, skills in jobs.items():

    match = 0

    for skill in user_skills:
        if skill in skills:
            match += 1

    scores[job] = match

sorted_jobs = sorted(scores.items(), key=lambda x: x[1], reverse=True)

print("=" * 60)
print("Top Career Recommendations")
print("=" * 60)

for job, score in sorted_jobs[:3]:

    percentage = (score / len(user_skills)) * 100

    print(f"\n{job}")
    print(f"Match Score : {percentage:.0f}%")

print("\nThank you for using the AI Recommendation System!")