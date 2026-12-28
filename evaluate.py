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
    return abs(g,w) <= 0.5


def compare(got, wanted):
    result = {}
    result["name"] = got["name"] == wanted["name"]
    result["email"] = got["email"] == wanted["email"]
    result["years_experience"] = got["years_experience"] == wanted["years_experience"]
    return result

if __name__ == "__main__":
    ans = load_ans()
    for key, person in ans.items():
        print(key, person["name"], person["years_experience"])
    fake = {"name": "Arjun Mehta", "email": "wrong@example.com", "years_experience": 0.0}
    print(compare(fake, ans["resume_02"]))