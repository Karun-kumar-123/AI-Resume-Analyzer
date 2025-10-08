def extract_jd_keywords(jd_text):
    # simple keyword extraction by splitting text into words
    keywords = set(jd_text.lower().replace(",", " ").split())
    return keywords
