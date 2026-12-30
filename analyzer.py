
import pymupdf
import pytesseract
import re
from PIL import Image


import os

if os.name == "nt":
    pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"


# Our technical skills list
SKILLS_LIST =  [
    "Python",
    "C",
    "C++",
    "Java",
    "JavaScript",
    "HTML",
    "CSS",
    "SQL",
    "Machine Learning",
    "Deep Learning",
    "Data Science",
    "OpenCV",
    "NumPy",
    "Pandas",
    "Matplotlib",
    "Flask",
    "Django",
    "Streamlit",
    "React",
    "Node.js",
    "Git",
    "GitHub",
    "OOP",
    "Computer Vision",
    "Image Processing",
    "Web Development",
    "Problem Solving"
]



# Extract text from PDF using OCR
def extract_text_from_pdf(pdf_path):

    text = ""

    pdf = pymupdf.open(pdf_path)

    for page in pdf:

        pix = page.get_pixmap()

        image = Image.frombytes(
            "RGB",
            [pix.width, pix.height],
            pix.samples
        )

        page_text = pytesseract.image_to_string(image)

        text = text + page_text

    pdf.close()

    return text


# Find technical skills in text
def extract_skills(resume_text):

    found_skills = []

    for skill in SKILLS_LIST:

        pattern = (
            r"(?<!\w)"
            + re.escape(skill.lower())
            + r"(?!\w)"
        )

        if re.search(pattern, resume_text.lower()):

            found_skills.append(skill)

    return found_skills


# Compare resume skills with job description
def compare_skills(resume_skills, job_description):

    job_skills = extract_skills(job_description)

    matching_skills = []
    missing_skills = []

    for skill in job_skills:

        if skill in resume_skills:

            matching_skills.append(skill)

        else:

            missing_skills.append(skill)

    return matching_skills, missing_skills


# Calculate resume match percentage
def calculate_match_percentage(matching_skills, missing_skills):

    total_skills = len(matching_skills) + len(missing_skills)

    if total_skills == 0:

        return 0

    percentage = (
        len(matching_skills) / total_skills
    ) * 100

    return round(percentage, 2)


# Generate improvement suggestions
def generate_suggestions(missing_skills):

    suggestions = []

    for skill in missing_skills:

        suggestion = (
            "Learn " + skill
            + " to improve your technical skills."
        )

        suggestions.append(suggestion)

    return suggestions
