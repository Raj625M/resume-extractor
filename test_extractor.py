from extractor import extract_email, extract_years, extract_skills

def test_personal_email_preffered():
    text = "a@college.edu b@example.com"
    assert extract_email(text) == "b@example.com"

def test_overlap_counts_once():
    text = "Jan 2019 - Dec 2022\nJun 2021 - Jun 2023"
    assert extract_years(text) == 4.5

def test_sql_not_found_in_mysql():
    text = "MySQL"
    assert extract_skills(text) == ["MySQL"]