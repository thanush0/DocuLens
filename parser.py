import re

def clean_text(text):
    # Normalize spacing
    text = re.sub(r'\s+', ' ', text)

    # Fix common OCR email issues
    text = text.replace(" @ ", "@").replace(" .", ".")
    text = text.replace("gmail com", "gmail.com")

    # Normalize phone spacing
    text = re.sub(r'(\d)\s+(\d)', r'\1\2', text)

    return text


def extract_structured_data(text):
    text = clean_text(text)
    data = {}

    lines = [l.strip() for l in text.split("\n") if l.strip()]
    text_lower = text.lower()

    # -----------------------
    # 📧 EMAIL (robust)
    # -----------------------
    email_pattern = r'[a-zA-Z0-9_.+-]+\s*@\s*[a-zA-Z0-9-]+\s*\.\s*[a-zA-Z0-9-.]+'
    emails = re.findall(email_pattern, text)
    emails = [re.sub(r'\s+', '', e) for e in emails]
    data['emails'] = list(set(emails))

    # -----------------------
    # 📞 PHONE (flexible global)
    # -----------------------
    phone_pattern = r'(\+?\d{1,3}[\s-]?)?[6-9]\d{2}[\s-]?\d{3}[\s-]?\d{4}'
    phones = re.findall(phone_pattern, text)

    clean_phones = []
    for p in phones:
        if isinstance(p, tuple):
            p = "".join(p)
        p = re.sub(r'\D', '', p)
        if len(p) >= 10:
            clean_phones.append(p)

    data['phones'] = list(set(clean_phones))

    # -----------------------
    # 🌐 LINKS
    # -----------------------
    data['links'] = re.findall(r'https?://[^\s]+', text)

    # -----------------------
    # 🧑 NAME (context-based)
    # -----------------------
    name = None
    for line in lines[:10]:
        words = line.split()
        if 2 <= len(words) <= 4:
            if not any(char.isdigit() for char in line):
                if not any(x in line.lower() for x in ["email", "phone", "resume", "linkedin"]):
                    name = line
                    break

    data['name'] = name

    # -----------------------
    # 🧠 SKILLS (dynamic detection)
    # -----------------------
    skill_db = [
        "python","java","c++","sql","flask","django","fastapi",
        "machine learning","deep learning","ai","nlp",
        "html","css","javascript","react","node",
        "mongodb","postgresql","mysql",
        "pandas","numpy","opencv","tensorflow","pytorch"
    ]

    skills = []
    for skill in skill_db:
        if skill in text_lower:
            skills.append(skill)

    data['skills'] = list(set(skills))

    # -----------------------
    # 🎓 EDUCATION (pattern-based)
    # -----------------------
    education = []
    for line in lines:
        if re.search(r'(b\.?e|btech|mtech|degree|university|college|school)', line.lower()):
            education.append(line)

    data['education'] = education

    # -----------------------
    # 💼 EXPERIENCE (context + year)
    # -----------------------
    experience = []
    for line in lines:
        if re.search(r'(experience|intern|worked|project|company)', line.lower()) \
           or re.search(r'\b(20\d{2})\b', line):
            experience.append(line)

    data['experience'] = experience[:7]

    # -----------------------
    # 📍 LOCATION (improved)
    # -----------------------
    location_keywords = [
        "india","tamil nadu","chennai","trichy","salem",
        "bangalore","hyderabad","mumbai","delhi"
    ]

    location = []
    for line in lines:
        if any(loc in line.lower() for loc in location_keywords):
            location.append(line)

    data['location'] = location[:3]

    # -----------------------
    # 🏢 ORGANIZATION (basic)
    # -----------------------
    orgs = []
    for line in lines:
        if re.search(r'(pvt|ltd|company|solutions|technologies)', line.lower()):
            orgs.append(line)

    data['organizations'] = orgs[:5]

    # -----------------------
    # 📅 DATES
    # -----------------------
    dates = re.findall(r'\b(20\d{2})\b', text)
    data['years'] = list(set(dates))

    # -----------------------
    # 📄 RAW TEXT (optional)
    # -----------------------
    data['raw_text_preview'] = text[:300]

    return data