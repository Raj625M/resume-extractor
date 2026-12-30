import re
import json

def extract_email(text):
    emails = re.findall(r"[\w.+-]+@[\w-]+\.[\w.]+", text)
    if not emails:
        return None
    for e in emails:
        if not (e.endswith(".edu") or e.endswith(".ac.in")):
            return e
    return emails[0]

def extract_name(text):
    skip = ["curriculum vitae", "resume"]
    lines = text.splitlines()
    for line in lines:
        if line.lower().startswith("name:"):
            return line.split(":", 1)[1].strip()
    for line in lines:
        line = line.strip()
        if line and line.lower() not in skip:
            return line
    return None

def remove_negative_sentences(text):
    sentences = re.split(r"[.\n]", text)
    kept = []
    for sentence in sentences:
        lower = sentence.lower()
        if "never" in lower.split() or "not" in lower.split():
            continue
        kept.append(sentence)
    return " ".join(kept)

Short_names = {
    "JS": "JavaScript","TS": "TypeScript","ReactJS": "React","NodeJS": "Node.js","Postgres": "PostgreSQL","K8s": "Kubernetes","sklearn": "Scikit-learn"}


Set_skills = [ "Python", "SQL", "Pandas", "Excel", "Tableau",
    "Scikit-learn", "Power BI", "Git", "Java", "Spring Boot",
    "MySQL", "HTML", "CSS", "JavaScript", "REST API",
    "SAP", "Airflow", "Docker", "AWS",    "XGBoost", "FastAPI", "PostgreSQL", "MLflow",
    "Selenium", "TestNG", "Postman", "Jira",
    "Terraform", "Kubernetes", "Jenkins", "Linux", "Bash",
    "TypeScript", "React", "Figma",
    "Oracle", "PL/SQL", "SQL Server", "Shell Scripting",
    "NumPy", "Matplotlib", "Node.js", "Express", "MongoDB",
    "PyTorch", "Hugging Face Transformers", "spaCy", "LaTeX",
    "Spark", "dbt", "Financial Modelling", "VBA", "Tally", "R", "Go", "C++", "C#"]
def extract_skills(text):
    text = remove_negative_sentences(text)
    skills_found = []
    for skills in Set_skills:
        skills_pattern = r"s?(?<!\w)" + re.escape(skills) + r"s?(?!\w)"
        if re.search(skills_pattern, text, re.IGNORECASE):
            skills_found.append(skills)
    for shrot, full in Short_names.items():
        short_pattern = r"(?<!\w)" + re.escape(shrot) + r"(?!\w)"
        if re.search(short_pattern,text, re.IGNORECASE) and full not in skills_found:
            skills_found.append(full)
    return skills_found

Months = {"jan" : 1, "feb" : 2, "mar" : 3, "apr" : 4, "may" : 5, "jun" : 6, "jul" : 7, "aug" : 8, "sep" : 9, "oct" : 10, "nov" : 11, "dec" : 12}
def parse_month(date):
    date = date.strip().lower()
    if date == "present":
        return (2026,12)
    word, number = date.split()
    return (int(number), Months[word[:3]])

def count_months(start_year , start_month, end_year ,end_month):
    return (end_year - start_year ) * 12 + (end_month - start_month) + 1

def find_year_ranges(text):
    date = r"[a-z]+ \d{4}"
    year_pattern = r"(" + date + r")\s*(?:-|to)\s*(" + date + r"|present)"
    return re.findall(year_pattern, text, re.IGNORECASE)

def extract_years(text):
    years_range = find_year_ranges(text)
    months = set()
    for start, end in years_range:
        start_year, start_month = parse_month(start)
        end_year, end_month = parse_month(end)
        first = start_year * 12 + start_month
        last = end_year *12 + end_month
        for m in range(first, last + 1):
            months.add(m)
    return round(len(months) / 12,1)

def extract(text):
    return{
        "name" : extract_name(text),
        "email" : extract_email(text),
        "years_experience" : extract_years(text),
        "skills" : extract_skills(text)
    }

if __name__ == "__main__" :
    with open("data/resume/resume_03.txt") as f:
        text = f.read()
    print(json.dumps(extract(text), indent=2))