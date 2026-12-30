# Notes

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