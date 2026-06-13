from sklearn.metrics.pairwise import cosine_similarity

from utils.embedding import get_embedding


SKILLS_DB = [

    "python",
    "java",
    "c++",
    "html",
    "css",
    "javascript",
    "react",
    "nodejs",
    "sql",
    "mongodb",
    "mysql",
    "machine learning",
    "deep learning",
    "nlp",
    "data science",
    "aws",
    "docker",
    "kubernetes",
    "git",
    "github",
    "flask",
    "django",
    "streamlit"

]


def extract_skills(text):

    text = text.lower()

    found = []

    for skill in SKILLS_DB:

        if skill in text:
            found.append(skill)

    return found


def calculate_score(
        jd_text,
        resume_text):

    jd_embedding = get_embedding(
        jd_text
    )

    resume_embedding = get_embedding(
        resume_text
    )

    similarity = cosine_similarity(
        [jd_embedding],
        [resume_embedding]
    )[0][0]

    return round(
        similarity * 100,
        2
    )


def compare_skills(
        jd_text,
        resume_text):

    jd_skills = set(
        extract_skills(jd_text)
    )

    resume_skills = set(
        extract_skills(resume_text)
    )

    matched = list(
        jd_skills.intersection(
            resume_skills
        )
    )

    missing = list(
        jd_skills - resume_skills
    )

    return matched, missing