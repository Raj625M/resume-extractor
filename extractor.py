import re

def extract_email(text):
    emails = re.findall(r"[\w.+-]+@[\w-]+\.[\w.]+", text)
    if not emails:
        return None
    for e in emails:
        if not (e.endswith(".edu") or e.endswith(".ac.in")):
            return e
    return emails[0]


if __name__ == "__main__" :
    with open("data/resume/resume_05.txt") as f:
        text = f.read()
    print(extract_email(text))