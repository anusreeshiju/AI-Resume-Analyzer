import fitz
import re

SKILLS = [
    "Python", "Java", "C", "C++", "HTML", "CSS", "JavaScript",
    "Django", "Flask", "SQL", "MySQL", "Git", "GitHub",
    "Machine Learning", "Data Science", "React", "Bootstrap"
]

def extract_resume_data(pdf_path):
    text = ""

    pdf = fitz.open(pdf_path)

    for page in pdf:
        text += page.get_text()

    pdf.close()

    # Email
    email = ""
    email_match = re.search(r'[\w\.-]+@[\w\.-]+\.\w+', text)
    if email_match:
        email = email_match.group()

    # Phone
    phone = ""
    phone_match = re.search(r'(\+91[-\s]?)?[6-9]\d{9}', text)
    if phone_match:
        phone = phone_match.group()

    # Name
    lines = text.split("\n")
    name = lines[0].strip() if lines else "Not Found"

    # Skills
    found_skills = []
    text_lower = text.lower()

    for skill in SKILLS:
        pattern = r"\b" + re.escape(skill.lower()) + r"\b"
        if re.search(pattern, text_lower):
            found_skills.append(skill)

    return {
        "name": name,
        "email": email,
        "phone": phone,
        "skills": found_skills,
        "text": text
    }