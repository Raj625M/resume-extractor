# Resume Extractor

Reads a plain-text resume and returns JSON with name, email, years of experience and skills. It uses rules and regex, no libraries.

## Setup

Needs Python 3.12.

```
git clone https://github.com/Raj625M/resume-extractor.git
cd resume-extractor
pip install pytest
```

## Run

Extract one resume:

```
python extractor.py data/resume/resume_01.txt
```

Reproduce the evaluation numbers:

```
python evaluate.py
```

Run the tests:

```
python -m pytest
```

## Results

| Field | Building set (16 resumes) | Test set (10 resumes) |
|---|---|---|
| Name | 14/16 | 9/10 |
| Email | 16/16 | 10/10 |
| Years of experience | 12/16 | 6/10 |
| Skills recall | 1.0 | 0.51 |
| Skills precision | 0.95 | 0.88 |

The building set is the 16 resumes I looked at while writing the code, and I built my skills list from them. The test set is 10 resumes the tool never saw until the end, so the test set shows how it really does on new resumes. Skills recall dropping from 1.0 to 0.51 shows my skills list only knew the skills it had already seen.

# Labelling rules: 

1. Internships will count as Experience because, Interns do real work at a real company and learn the job, so that time counts.
2. Overlapping Jobs will only count once, any gig that's being done along side the regular job(fulltime/intern) will count only once, but doing a gig alone will count separately, only the overlapping ones are counted once because, doing two jobs in the same month is still one month, if we are to count that as an experience then the overall experience will inflate.
3. Both start and end months count, Mar 2025 - Jan 2026 will be 11 months of experience 
4. Present means 31 Dec 2026
5. Year Only dates will start from January and will end in December 
6. Total months will be Divided by 12 and will be rounded to one decimal
7. No Job means 0 years of experience, and Jobs with no readable dates mean null, and will return null.
8. Education and career breaks will add no months.
9. Missing Names, Email will return null, also missing skills mean a empty list.
10. Skills can come from anywhere from the resume not only from the skills section, We'll scan the whole resume and match them with our own fixed list of known skills and count them as skills because, people often mention skills in the skills list and skills such as Power BI which is written in a project line will be completely ignored, and only checking the skills section will completely ignore these skills. Also if a skills appear twice then those skills be only be counted once.
11. skills names are only written in one way(JS = JavaScript) and capitals are ignored.
12. When encountered with two or more emails, always the personal Email will be picked and the college or the Education related emails Such as (.edu, .ac.in) will be ignored only when two or more emails have encountered. when there is only one email in the resume and that is the Education one then only that one will be picked. when there are two personal emails first one will be picked. For a graduated Student the College Email will stop working so a recruiter can't reach the candidate, but a personal email will.
13. Years count as correct if the tool is within 0.5 years of the answer. A one-month slip, like counting 41 months instead of 42, shouldn't mark the whole field wrong.
14. If both the tool and the answer say null for years, that's correct, because the tool rightly said it couldn't tell. If only one says null, it's wrong.
15. Skills are scored as found, missed and extra, because finding 4 of 5 skills is mostly right, not fully wrong. Capitals are ignored.
16. Emails are compared ignoring capitals, because they dont care about the case.
17. A skill only counts if the person says they have it or used it (Daniel's Java, Ritika's Python).
18. Titles like "Dr." and "Ph.D." aren't part of the name.


## AI help

I used Claude (an AI assistant) for guidance throughout. I wrote and tested the code myself, but some parts came from AI:

- Resumes 02–16 (building set) were written by AI.
- Resumes 17–26 (test set) were made by a different AI, using the format of my earlier resumes. I checked each one for format, names, dates and overlaps, and rejected the ones I didn't like. My commit message called these hand-written, but they were AI-made and checked by me.
- AI suggested the skills list and the short names dictionary.
- I wrote first versions of the date code and the compare function, but got stuck for a long time. AI found my mistakes and explained them. For find_year_ranges it gave me the date pattern, and for compare it gave me the finished function, which I then studied and fitted into my code.
- AI first gave me the answers for resumes 08–16. I redid the years for 06–16 by hand.
- Rules 13–15 started as AI's wording.
- AI shortened my spoken explanations into the NOTES.md text. It also wrote the summary under the scores table, after explaining the two sets to me.
- AI gave me the README run commands, and the examples and skeletons for the tests. I filled in the expected answers and checked the tests fail when the code breaks. I also tried my own examples to break the code and check the tests caught it.

## What I did myself

- Wrote the code for extractor.py and evaluate.py, line by line.
- Labelled and checked all the answer files, and wrote the labelling rules with a reason for each.
- Debugged my own bugs: a return inside the loop in extract_email, "Name:" with a capital after lower(), quotes turning a folder variable into text, skills totals counting only the last resume, SQL matching inside MySQL, and reusing a variable name that caused a KeyError.
- Picked the five worst failures and explained what happened, why, and how to fix them.
- Ran the "never/not" experiment and found why it failed: Python and "never" were on two lines, and the full stop in Node.js split it.
- Wrote the approach and the two decisions myself, with small edits from AI.
- Made the extractor take a resume path from the command line, and checked everything runs from a fresh clone.