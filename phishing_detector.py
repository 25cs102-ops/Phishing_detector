# phishing_detector.py

import pandas as pd
import re
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix

# Sample dataset (you can replace with real dataset)
data = {
    "email": [
        "Congratulations! You won a free prize click here",
        "Your account has been suspended verify now",
        "Meeting scheduled for tomorrow",
        "Please find the attached report",
        "Urgent! Update your bank details now",
        "Let's catch up for lunch",
    ],
    "label": [1, 1, 0, 0, 1, 0]  # 1 = phishing, 0 = safe
}

df = pd.DataFrame(data)

# Preprocessing function
def clean_text(text):
    text = text.lower()
    text = re.sub(r"http\S+", "", text)  # remove URLs
    text = re.sub(r"[^a-z\s]", "", text)
    return text

df["email"] = df["email"].apply(clean_text)

# Split data
X_train, X_test, y_train, y_test = train_test_split(
    df["email"], df["label"], test_size=0.3, random_state=42
)

# Feature extraction
vectorizer = TfidfVectorizer()
X_train_vec = vectorizer.fit_transform(X_train)
X_test_vec = vectorizer.transform(X_test)

# Model training
model = LogisticRegression()
model.fit(X_train_vec, y_train)

# Predictions
y_pred = model.predict(X_test_vec)

# Evaluation
print("Accuracy:", accuracy_score(y_test, y_pred))
print("Confusion Matrix:\n", confusion_matrix(y_test, y_pred))

# Test custom email
def predict_email(text):
    text = clean_text(text)
    vec = vectorizer.transform([text])
    result = model.predict(vec)[0]
    return "Phishing" if result == 1 else "Safe"

# Example
sample = input("\nEnter an email message: ")
print("Prediction:", predict_email(sample))