import re
from nltk.corpus import stopwords

SKILLS = [
    'python','java','c++','machine learning','deep learning',
    'sql','html','css','javascript','react','flask','django'
]

def clean_text(text):
    text = text.lower()
    text = re.sub(r'\W+', ' ', text)
    stop_words = set(stopwords.words('english'))
    text = " ".join(word for word in text.split() if word not in stop_words)
    return text

def extract_skills(text):
    found = []
    for skill in SKILLS:
        if skill in text:
            found.append(skill)
    return list(set(found))
