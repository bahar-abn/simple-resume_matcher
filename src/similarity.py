from sklearn.metrics.pairwise import cosine_similarity
import numpy as np


def compute_similarity(vec1, vec2):
    """
    Works for both:
    - Sparse matrices (TF-IDF)
    - Dense numpy arrays (SBERT)
    """

    # If TF-IDF sparse matrix
    if hasattr(vec1, "toarray"):
        return cosine_similarity(vec1, vec2)[0]

    # If dense embeddings (SBERT)
    else:
        vec1 = np.array(vec1).reshape(1, -1)
        vec2 = np.array(vec2)
        return cosine_similarity(vec1, vec2)[0]