import pickle
import os
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics import classification_report, confusion_matrix
from sklearn.feature_extraction.text import TfidfVectorizer

# Expanded dataset (15 samples)
data = [
    # Legitimate URLs (label: 0)
    ("http://example.com", 0),
    ("https://google.com", 0),
    ("http://paypal.com", 0),
    ("https://microsoft.com", 0),
    ("https://amazon.com", 0),
    ("https://apple.com", 0),
    ("https://github.com", 0),
    ("https://facebook.com", 0),
    ("https://twitter.com", 0),
    ("https://netflix.com", 0),
    ("https://linkedin.com", 0),
    ("https://dropbox.com", 0),
    ("https://bankofamerica.com", 0),
    ("https://wellsfargo.com", 0),
    ("https://chase.com", 0),

    # Phishing URLs (label: 1)
    ("http://secure-login.com", 1),
    ("http://login-paypal.com", 1),
    ("http://bank-verify-info.com", 1),
    ("http://update-your-account.com", 1),
    ("http://security-alert-login.com", 1),
    ("http://confirm-banking-info.com", 1),
    ("http://free-money.win", 1),
    ("http://reset-password-login.com", 1),
    ("http://secure-verification-login.net", 1),
    ("http://apple-login-fraud.com", 1),
    ("http://signin-amazon.com-update.info", 1),
    ("http://verify-facebook-security.com", 1),
    ("http://dropbox-login-warning.net", 1),
    ("http://chase-bank-update.com", 1),
    ("http://netflix-security-check.org", 1)
]
vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform([url for url, _ in data])
y = [label for _, label in data]

# Train model
texts, labels = zip(*data)

vectorizer = CountVectorizer()
X = vectorizer.fit_transform(texts)

# Use stratified split
X_train, X_test, y_train, y_test = train_test_split(
    X, labels, test_size=0.2, stratify=labels, random_state=42
)

model = RandomForestClassifier(random_state=42)
model.fit(X_train, y_train)

# Evaluate model
y_pred = model.predict(X_test)
print("Classification Report:\n", classification_report(y_test, y_pred))
print("Confusion Matrix:\n", confusion_matrix(y_test, y_pred))

# Save model and vectorizer
os.makedirs("model", exist_ok=True)
with open("model/phishing_model.pkl", "wb") as f:
    pickle.dump(model, f)
with open("model/vectorizer.pkl", "wb") as f:
    pickle.dump(vectorizer, f)

print("✅ Model and vectorizer saved in /model")
