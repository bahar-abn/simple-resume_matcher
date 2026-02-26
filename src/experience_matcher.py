import re

def extract_experience(text):
    matches = re.findall(r'(\d+)\s+years', text.lower())
    if matches:
        return max([int(x) for x in matches])
    return 0


def experience_score(job_exp, resume_exp):
    if job_exp == 0:
        return 1
    return min(resume_exp / job_exp, 1)