from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def rank_resumes(resumes, job_description):
    documents = resumes + [job_description]

    vectorizer = TfidfVectorizer()
    tfidf_matrix = vectorizer.fit_transform(documents)

    similarity_scores = cosine_similarity(
        tfidf_matrix[-1],
        tfidf_matrix[:-1]
    )

    scores = similarity_scores.flatten()

    ranked_results = sorted(
        list(enumerate(scores)),
        key=lambda x: x[1],
        reverse=True
    )

    return ranked_results