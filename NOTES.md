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

## One thing that is unfinished

My tool can't find a skill that isn't on my list. That's why skills recall is only 0.51 on the test set.

## With another day

I would fix the dates first. I'd add a pattern for years only, and skip the dates under Education, because 4 of the 10 test resumes got the wrong years.

This took me longer than 3 hours, because I was learning as I went.

## AI help

I used Claude (an AI assistant) as a guide through the whole task.

- Resumes 01-16 were written by AI. Resumes 17-26 were made by a different AI from the same format, and I checked them. My commit message called them hand-written, which is wrong.
- AI suggested the skills list and the short names dictionary.
- AI gave me finished code for compare, find_year_ranges, the totals in evaluate.py and the command-line part of extractor.py. For most other functions it gave me an example or a skeleton, and I wrote my own version.
- AI pointed out some of my bugs, and I fixed them.
- AI first gave me the answers for resumes 08-16. I redid the years for 06-16 by hand.
- AI suggested the five failures, the README commands and some of the rules. It also shortened my explanations for these notes.

## What I did myself

- Wrote the answers for the test set, then corrected the mistakes AI found.
- Noticed that Daniel's "never worked in Java" would fool my tool, before I had any scores.
- Explained why each failure happened.
- Ran the "never/not" experiment and found why it missed Ritika: "Python" and "never" were on different lines.
- Wrote the approach and the two decisions, with small edits from AI.
- Broke the code on purpose to check that the tests catch it.