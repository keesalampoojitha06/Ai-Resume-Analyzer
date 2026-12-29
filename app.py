from analyzer import (
    extract_text_from_pdf,
    extract_skills,
    compare_skills,
    calculate_match_percentage,
    generate_suggestions
)
# Step 1: Extract resume text
resume_text = extract_text_from_pdf("sample_resumes/POOJITHA_RESUME.pdf")

# Step 2: Extract resume skills
skills = extract_skills(resume_text)

print("RESUME SKILLS:")
print(skills)

# Step 3: Get job description from the user
job_description = input("\nEnter the job description: ")

# Step 4: Compare resume with job description
matching, missing = compare_skills(skills, job_description)

print("\nMATCHING SKILLS:")
print(matching)

print("\nMISSING SKILLS:")
print(missing)

# Step 5: Calculate match percentage
score = calculate_match_percentage(matching, missing)

print("\nRESUME MATCH SCORE:")
print(str(score) + "%")
# Generate improvement suggestions
suggestions = generate_suggestions(missing)

print("\nRESUME IMPROVEMENT SUGGESTIONS:")

for suggestion in suggestions:
    print("-", suggestion)
