from sklearn.feature_extraction.text import TfidfVectorizer

def get_tfidf_vectors(texts):
    vectorizer = TfidfVectorizer(max_features=5000, ngram_range=(1,2))
    vectors = vectorizer.fit_transform(texts)
    return vectors