def load_skills(path="data/skills_dictionary.txt"):
    with open(path, "r") as f:
        skills = [line.strip().lower() for line in f.readlines()]
    return skills


def extract_skills(text, skills_list):
    found = []
    for skill in skills_list:
        if skill in text.lower():
            found.append(skill)
    return set(found)


def skill_overlap(job_skills, resume_skills):
    if len(job_skills) == 0:
        return 0
    return len(job_skills.intersection(resume_skills)) / len(job_skills)