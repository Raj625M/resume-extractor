import json
from pathlib import Path

Answers_dir = Path("data/answers")

def load_ans():
    person = {}
    for p in Answers_dir.glob("*.json"):
        with open(p) as f:
            data = json.load(f)
        person[p.stem] = data
    return person

def years_match(g,w):
    if g is None and w is None:
        return True
    if g is None or w is None:
        return False
    return abs(g-w) <= 0.5

def skills_matched(g,w):
    g = set(s.lower() for s in g)
    w = set(s.lower() for s in w)
    found = g & w
    missed = w - g
    extra = g - w
    return {"found" : len(found), "missed" : len(missed), "extra" : len(extra)} 


def compare(g, w):
    result = {}
    result["name"] = g["name"] == w["name"]
    result["email"] = g["email"] == w["email"]
    result["years_experience"] = years_match(g["years_experience"], w["years_experience"])
    result["skills"] = skills_matched(g["skills"], w["skills"])
    return result

if __name__ == "__main__":
    ans = load_ans()
    for key, person in ans.items():
        print(key, person["name"], person["years_experience"])
    fake = {"name": "Arjun Mehta", "email": "wrong@example.com", "years_experience": 0.5, "skills" : ["Python", "SQL", "Git", "Excel"]}
    print(compare(fake, ans["resume_02"]))
