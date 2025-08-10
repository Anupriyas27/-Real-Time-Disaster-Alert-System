# Tiny toy model that classifies severity using magnitude + keywords
import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.feature_extraction.text import TfidfVectorizer
import joblib
import os
from config import MODEL_PATH

# generate synthetic training data
def generate_training_data(n=1000):
    import random
    types = ["earthquake", "flood", "wildfire", "storm", "landslide"]
    texts = {
        "earthquake": ["severe shaking", "collapsed building", "aftershock"],
        "flood": ["water level rising", "inundated", "evacuate"],
        "wildfire": ["smoke", "spreading fire", "air quality poor"],
        "storm": ["high winds", "flooding", "damaged infrastructure"],
        "landslide": ["slope failure", "blocked road", "mudslide"]
    }
    rows = []
    for i in range(n):
        t = random.choice(types)
        mag = round(random.uniform(2.0, 8.5),1)
        text = random.choice(texts[t])
        if mag >= 7.0 or "collapsed" in text or "evacuate" in text:
            severity = "high"
        elif mag >= 5.0:
            severity = "medium"
        else:
            severity = "low"
        rows.append({"magnitude": mag, "text": text, "severity": severity})
    return pd.DataFrame(rows)

if __name__ == "__main__":
    df = generate_training_data(1500)
    X_text = df['text']
    tfidf = TfidfVectorizer()
    text_features = tfidf.fit_transform(X_text).toarray()
    X_mag = df[['magnitude']].values
    X_full = np.hstack([X_mag, text_features])
    y = df['severity']
    clf = RandomForestClassifier(n_estimators=50, random_state=42)
    clf.fit(X_full, y)
    os.makedirs("models", exist_ok=True)
    joblib.dump({'vectorizer': tfidf, 'classifier': clf}, MODEL_PATH)
    print("Model trained and saved to", MODEL_PATH)
