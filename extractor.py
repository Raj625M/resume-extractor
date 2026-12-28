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

if __name__ == "__main__" :
    with open("data/resume/resume_08.txt") as f:
        text = f.read()
    print(extract_name(text))