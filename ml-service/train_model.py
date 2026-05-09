"""
Script to pre-train the career recommendation model.
Run this before starting the ML service for the first time,
or after updating CAREERS_DATA in main.py.
"""
import os
import joblib
from datetime import datetime
from sklearn.feature_extraction.text import TfidfVectorizer

from main import CAREERS_DATA


def train_model():
    print("Training career recommendation model...")
    print(f"Total careers: {len(CAREERS_DATA)}")

    career_features = []
    for career in CAREERS_DATA:
        skills_lower = [s.lower() for s in career["skills"]]
        interests_lower = [i.lower() for i in career["interests"]]
        career_features.append(" ".join(skills_lower + interests_lower))

    vectorizer = TfidfVectorizer(lowercase=True, max_features=100, ngram_range=(1, 2))
    career_vectors = vectorizer.fit_transform(career_features)

    model = {
        "vectorizer": vectorizer,
        "career_vectors": career_vectors,
        "career_ids": [c["career_id"] for c in CAREERS_DATA],
        "version": "2.0.0",
        "trained_at": datetime.now().isoformat(),
    }

    os.makedirs("models", exist_ok=True)
    model_path = "models/career_model.pkl"
    joblib.dump(model, model_path)

    print(f"Model saved to {model_path}")
    print(f"  Version  : {model['version']}")
    print(f"  Careers  : {len(model['career_ids'])}")
    print(f"  Features : {career_vectors.shape[1]}")
    return model


if __name__ == "__main__":
    train_model()
