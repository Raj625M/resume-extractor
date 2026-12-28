import re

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


if __name__ == "__main__" :
    with open("data/resume/resume_13.txt") as f:
        text = f.read()
print(count_months(2017, 3, 2020, 8))   # 42
print(count_months(2020, 9, 2024, 2))   # 42
print(count_months(2021, 6, 2023, 6))   # 25
print(parse_month("jan 2025"))
print(parse_month("Jan 2019"))      # (2019, 1)
print(parse_month("August 2020"))   # (2020, 8)
print(parse_month("FEB 2016"))      # (2016, 2)
print(parse_month("Present"))       # (2026, 12)