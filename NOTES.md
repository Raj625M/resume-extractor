# Notes

## Approach and Two Decisions


### 1. Rules Instead of an AI Model
I Chose to go ahead with rules because, 
it's just simple and not complicated compared to an AI model. Rules shows what does my Code can and cannot do in simpler terms, its just simple regex code to find patterns so it's easy to edit or spot on errors and deal with things one at a time, and using separate functions makes it easier for me to understand which part of the code is failing and why. 

But it Costs Context.
Many AI Models would spot the context quickly, but my code misses that, it works for most of the cases but, sometimes due to the lack of the context it misses.
If this is a real case scenario then a real person with real skills may lose or have a disadvantage. Also the skills are matched from a separate set, so it can't find a skill that it doesn't know, so this is the main reason for the recall's 0.51

### 2. Searching the whole resume for skills

I chose to search the whole resume for skills, instead of only reading the Skills section.
In some resumes, people have skills outside the Skills section. For example, Neha (03) wrote "Built REST APIs" in her job, but she didn't put it in her Skills section. Daniel (06) and Ritika (19) don't have a Skills section at all, so if the tool only read that section, it would find 0 skills for them.

But the problem with that is context. Ritika said she could read Python but never wrote it, and my tool still added Python to her skills, because my tool scans the whole resume for words not context.
I still think it was worth it because missing someone's real skills is worse than adding one wrong skill for a person. I wanted the tool to be fair.


## Five worst failures

| Resume | Field  | Tool said               | Correct              |
|--------|--------|-------------------------|----------------------|
| 24     | Years  | 17.2                    | 11.4                 |
| 22     | Years  | 0.0                     | 14.0                 |
| 23     | Name   | Full contact line       | gurpreet singh       |
| 19     | Skills | Added Python            | Never wrote Python   |
| 25     | Skills | Found 1 of 5, added SAP | 5 SAP and SQL skills |

1. **Resume 24** (year):
- Problem : The tool said 17.2 years. Raghav's actual experience is 11.4 years.
- Reason : My tool doesn't understand the sections in a resume. It scans the whole resume for dates, so it also added his education dates.
- Fix : Skip dates under an Education heading, or next to words like BTech, college, degree or PhD. Count all the other dates.

---

2. **Resume 22** (year):
- Problem : The tool said 0.0 years. Sunita has 14 years of experience. 0.0 means a person with no experience, so it should have said null.
- Reason :  My tool only looks for dates with a month and a year. Sunita's resume had years only, so it couldn't find a pattern and skipped them.
- Fix : Add a second pattern that also checks for years only. If a person has jobs but the dates can't be read, return null.

---

3. **Resume 23** (Name):
- Problem : The tool returned Gurpreet's whole first line, with his name, email, phone and city, instead of just "gurpreet singh".
- Reason : My code checks the resume line by line and returns the first line that isn't empty or a heading. It assumes the name is alone on its line, but Gurpreet put all his contact details on the same line.
- Fix : Look for symbols like the pipe (|) that separate the name, email and phone, and return only the first part.

---

4. **Resume 19** (Skills):
- Problem :  The tool listed Python, but Ritika wrote that she could read Python and never wrote it. So Python shouldn't be in her skills.
- Reason : My tool checks the whole resume for skill words, not just the Skills section. It only searches for the words, so it can't understand the context of the line.
- Fix : A quick fix is to skip a skill when the same sentence says "never" or "not". That would also drop real skills, like "never missed a deadline using Python". A proper fix needs a model that understands language, like an LLM.

---

5. **Resume 25** (Skills) :
- Problem : Irfan's skills are SAP ABAP, SAP HANA, SAP Fiori, OData and SQL. The tool only found SQL, and added plain "SAP" as an extra.
- Reason : My tool compares the resume against a fixed list of skills. SAP ABAP, SAP HANA, SAP Fiori and OData aren't on the list, so they were skipped. "SAP" is on the list, so it matched the first word of "SAP ABAP".
- Fix : Adding these skills to the list fixes Irfan, but the next resume will have others. A better fix is to also read whatever is written under the Skills heading, even if it's not on my list.

## One change that didn't help

**What I tried:** My tool checks for skill words, not context. So Ritika's "could read Python but never wrote it" still gave Python. I tried skipping any sentence with "never" or "not" in it, cutting sentences at full stops and new lines.

| Set| Before | After |
|---|---|---|
| Building set recall | 1.0 | 0.99 |
| Building set precision | 0.95 | 0.96 |
| Test set recall | 0.51 | 0.51 |
| Test set precision | 0.88 | 0.88 |

**What happened:**
- Resume 06 (Daniel) got better. "Though I never worked in Java myself" was on one line, so Java was skipped.
- Resume 12 (Rohit) got worse. The full stop in "Node.js" cut it into two sentences, so Node.js went missing.
- Resume 19 (Ritika) didn't change. "Python, which I could" and "read but never wrote it" were on two lines, so "never" and Python were never in the same sentence.

**Why I didn't keep it:** It fixed one case, broke one and changed nothing on the test set. It's saved on the try-negation branch.

## AI help

I used Claude (an AI assistant) as a guide through the whole task. I wrote and tested the code myself, but some parts came from AI:

- I wrote resume 01 myself, using a format and skills AI suggested. Resumes 02–16 (building set) were written by AI.
- Resumes 17–26 (test set) were made by a different AI, using the format of my earlier resumes. I checked each one for format, names, dates and overlaps, and rejected the ones I didn't like. My commit message called these hand-written, but they were AI-made and checked by me.
- AI suggested the skills list and the short names dictionary.
- I wrote first versions of the date code and the compare function, but got stuck for a long time. AI found my mistakes and explained them. For find_year_ranges it gave me the date pattern, and for compare it gave me the finished function, which I then studied and fitted into my code. AI also gave me the command-line part at the bottom of extractor.py.
- AI first gave me the answers for resumes 08–16. I redid the years for 06–16 by hand.
- Rules 13–15 started as AI's wording.
- AI shortened my spoken explanations into the NOTES.md text. It also wrote the summary under the scores table, after explaining the two sets to me.
- AI gave me the README run commands, and the examples and skeletons for the tests. I filled in the expected answers and checked the tests fail when the code breaks. I also tried my own examples to break the code and check the tests caught it.

## What I did myself

- Wrote extractor.py and evaluate.py line by line. For most functions, AI gave me hints or an example function doing something similar, and I wrote my own version.
- Labelled and checked all the answer files, and wrote the labelling rules with a reason for each.
- Tested each function on its own and fixed most bugs myself. AI helped me find a few, mostly in the helper functions. My bugs included a return inside the loop in extract_email, "Name:" with a capital after lower(), quotes turning a folder variable into text, skills totals counting only the last resume, SQL matching inside MySQL, and reusing a variable name that caused a KeyError.
- Spotted the five worst failures while testing, and explained what happened, why, and how to fix them.
- Ran the "never/not" experiment and found why it failed: Python and "never" were on two lines, and the full stop in Node.js split it.
- Wrote the approach and the two decisions myself, with small edits from AI.
- Checked everything runs from a fresh clone.