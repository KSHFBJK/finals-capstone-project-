from flask import Flask, request, render_template, send_file
import pandas as pd
import os
from sklearn.ensemble import RandomForestClassifier
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.pipeline import make_pipeline

app = Flask(__name__)

# === LOGGING CONFIG ===
log_file = os.path.join(os.getcwd(), 'logs.csv')

# Initialize log file if it doesn't exist
if not os.path.exists(log_file):
    with open(log_file, 'w') as f:
        f.write('URL,Prediction\n')

# === TRAINING PHASE ===
data = [
    ("http://example.com", 0),
    ("https://secure.bank.com", 0),
    ("http://verify-paypal-login.com", 1),
    ("http://paypal-update-account.com", 1),
    ("https://github.com", 0),
    ("http://login-facebook-security-alert.com", 1),
]

# Convert to DataFrame
df = pd.DataFrame(data, columns=["url", "label"])
X = df["url"]
y = df["label"]

# Create and train model
model = make_pipeline(CountVectorizer(), RandomForestClassifier())
model.fit(X, y)

# === FLASK ROUTES ===

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    url = request.form['url']
    prediction = model.predict([url])[0]
    result = "Phishing" if prediction == 1 else "Legitimate"

    # Log to CSV
    new_log = pd.DataFrame([{'URL': url, 'Prediction': result}])
    new_log.to_csv(log_file, mode='a', header=False, index=False)

    return render_template('index.html', url=url, result=result)

@app.route('/download')
def download():
    if os.path.exists(log_file):
        return send_file(log_file, as_attachment=True, mimetype='text/csv')
    return "No log file found.", 404

# === MAIN ENTRY POINT ===
if __name__ == '__main__':
    app.run(debug=True)

# === END OF FILE ===