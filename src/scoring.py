from .config import *

def hybrid_score(tfidf_sim, sbert_sim, skill_sim, exp_sim):
    return (
        TFIDF_WEIGHT * tfidf_sim +
        SBERT_WEIGHT * sbert_sim +
        SKILL_WEIGHT * skill_sim +
        EXPERIENCE_WEIGHT * exp_sim
    )