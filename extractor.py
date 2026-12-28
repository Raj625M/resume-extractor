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


if __name__ == "__main__" :
    with open("data/resume/resume_13.txt") as f:
        text = f.read()
    print(extract_skills(text))