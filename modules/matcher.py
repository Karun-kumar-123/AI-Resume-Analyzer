def match_resume_to_jd(resume_text, jd_keywords):
    resume_text = resume_text.lower()
    matched = [kw for kw in jd_keywords if kw.lower() in resume_text]
    missing = list(set(jd_keywords) - set(matched))
    score = int(len(matched) / len(jd_keywords) * 100) if jd_keywords else 0
    return score, matched, missing
