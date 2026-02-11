def resume_score(skills):
    score = len(skills) * 10
    return min(score, 100)
