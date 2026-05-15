import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.svm import SVC
import pickle
import os

print("🔥 Creating Adaptive AI Phishing Model...")

# Auto folders
os.makedirs('models', exist_ok=True)

# Training data
emails = [
    "URGENT: Verify account immediately or suspended",
    "Your order #12345 has shipped - Amazon", 
    "Security alert: Unusual activity detected",
    "Monthly team sync - calendar invite",
    "CONGRATULATIONS! You won $5000 cash prize",
    "Receipt for recent purchase attached"
]
labels = [1, 0, 1, 0, 1, 0]  # 1=phishing

df = pd.DataFrame({'email': emails, 'label': labels})

# Model pipeline
vectorizer = TfidfVectorizer(max_features=150)
X = vectorizer.fit_transform(df['email'])
model = SVC(kernel='linear', probability=True)
model.fit(X, df['label'])

# Save
pickle.dump(model, open('models/phishing_model.pkl', 'wb'))
pickle.dump(vectorizer, open('models/vectorizer.pkl', 'wb'))

print("✅ SUCCESS!")
print("Files created:")
print("- models/phishing_model.pkl")
print("- models/vectorizer.pkl") 
print("Next: python app.py")
