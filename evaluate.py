import json
from pathlib import Path
from extractor import extract

def load_ans(folder):
    person = {}
    for p in sorted(Path(folder).glob("*.json")):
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

def email_match(g,w):
    if g is None and w is None:
        return True
    if g is None or w is None:
        return False
    return g.lower() == w.lower()


def compare(g, w):
    result = {}
    result["name"] = g["name"] == w["name"]
    result["email"] = email_match(g["email"], w["email"])
    result["years_experience"] = years_match(g["years_experience"], w["years_experience"])
    result["skills"] = skills_matched(g["skills"], w["skills"])
    return result

def score_set(title, answer_folder, resume_folder):
    print(title)
    ans = load_ans(answer_folder)
    total = {"name" : 0, "email" : 0, "years_experience" : 0}
    skill_total = {"found" : 0, "missed" : 0, "extra" : 0}
    for file_name, answer in ans.items():
        with open(f"{resume_folder}/{file_name}.txt") as f:
            resume = f.read()
        got = extract(resume)
        result = compare(got, answer)
        print(file_name, result)
        for field in total:
            total[field] += result[field]
        for part in skill_total:
            skill_total[part] += result["skills"][part]
    for field in total:
        print(field, total[field], "out of", len(ans))
    found = skill_total["found"]
    recall = found / (found + skill_total["missed"])
    precision = found / (found + skill_total["extra"])
    print("skills recall", round(recall,2))
    print("skills precision", round(precision,2))

if __name__ == "__main__":
    score_set("Building set", "data/answers", "data/resume")
    score_set("Test set", "data/test_answers", "data/test_resume")
