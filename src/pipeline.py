import os
from .preprocessing import clean_text
from .embeddings import get_embeddings
from .tfidf_model import get_tfidf_vectors
from .skill_extractor import load_skills, extract_skills, skill_overlap
from .experience_matcher import extract_experience, experience_score
from .similarity import compute_similarity
from .scoring import hybrid_score
from .ranking import rank_results
from .file_loader import load_resumes


def match_resumes(job_desc, resume_folder):
    # Load resumes (TXT + PDF)
    resume_names, resume_texts = load_resumes(resume_folder)

    # Clean job description
    job_clean = clean_text(job_desc)

    # Clean resumes
    resumes_clean = [clean_text(r) for r in resume_texts]

    # --- TF-IDF Similarity ---
    tfidf_vectors = get_tfidf_vectors([job_clean] + resumes_clean)
    job_tfidf = tfidf_vectors[0]
    resume_tfidf = tfidf_vectors[1:]
    tfidf_sim = compute_similarity(job_tfidf, resume_tfidf)

    # --- SBERT Embeddings Similarity ---
    embeddings = get_embeddings([job_desc] + resume_texts)
    job_emb = embeddings[0]
    resume_emb = embeddings[1:]
    sbert_sim = compute_similarity(job_emb, resume_emb)

    # --- Skill Matching ---
    skills_list = load_skills()
    job_skills = extract_skills(job_desc, skills_list)
    job_exp = extract_experience(job_desc)

    final_scores = []

    # --- Calculate hybrid score for each resume ---
    for i, resume in enumerate(resume_texts):
        resume_skills = extract_skills(resume, skills_list)
        skill_sim = skill_overlap(job_skills, resume_skills)

        resume_exp = extract_experience(resume)
        exp_sim = experience_score(job_exp, resume_exp)

        score = hybrid_score(
            tfidf_sim[i],
            sbert_sim[i],
            skill_sim,
            exp_sim
        )
        final_scores.append(score)

    # --- Rank resumes ---
    ranking_df = rank_results(resume_names, final_scores)

    return ranking_df