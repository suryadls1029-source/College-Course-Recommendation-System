import pandas as pd

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def load_data():
    df = pd.read_csv("courses.csv")

    required_columns = [
        "Course", "Category", "Skills", "Description"
    ]

    for column in required_columns:
        if column not in df.columns:
            raise ValueError(f"Missing column: {column}")

    df = df.dropna(subset=["Course", "Description"])
    df["Skills"] = df["Skills"].fillna("")
    df["Description"] = df["Description"].fillna("")

    return df


def recommend_courses(query, top_n=3):

    df = load_data()

    # Combine skills and descriptions
    course_text = (
        df["Description"] + " " + df["Skills"]
    )

    # TF-IDF Vectorization
    tfidf = TfidfVectorizer(stop_words="english")

    tfidf_matrix = tfidf.fit_transform(course_text)

    # Convert student query into vector
    query_vector = tfidf.transform([query])

    # Calculate cosine similarity
    similarity_scores = cosine_similarity(
        query_vector, tfidf_matrix
    ).flatten()

    # Rank courses
    top_indices = similarity_scores.argsort()[::-1][:top_n]

    # Prepare results
    results = df.iloc[top_indices].copy()

    results["Similarity Score"] = [
        similarity_scores[i] for i in top_indices
    ]

    return results