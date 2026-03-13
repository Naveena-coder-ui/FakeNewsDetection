import pandas as pd
import pickle
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import SGDClassifier

# Load datasets
fake = pd.read_csv("Fake.csv")
real = pd.read_csv("True.csv")

fake["label"] = "fake"
real["label"] = "real"

data = pd.concat([fake, real])

x = data["text"]
y = data["label"]

# Split dataset
x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.2)

# Convert text to numbers
vectorizer = TfidfVectorizer(stop_words="english")

x_train_vec = vectorizer.fit_transform(x_train)

# Train model
model = SGDClassifier(loss="hinge")

model.fit(x_train_vec, y_train)

# Save model
pickle.dump(model, open("model.pkl", "wb"))
pickle.dump(vectorizer, open("vectorizer.pkl", "wb"))

print("Model trained and saved successfully")