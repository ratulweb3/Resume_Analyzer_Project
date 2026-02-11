import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from nlp_utils import clean_text

jobs = pd.read_csv("jobs.csv")
jobs['clean_desc'] = jobs['job_description'].apply(clean_text)

vectorizer = TfidfVectorizer()
job_vectors = vectorizer.fit_transform(jobs['clean_desc'])

def recommend(resume_text):
    resume_vector = vectorizer.transform([resume_text])
    similarity = cosine_similarity(resume_vector, job_vectors)
    jobs['match_score'] = similarity[0]
    return jobs.sort_values(by='match_score', ascending=False).head(5)
