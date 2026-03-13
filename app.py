from flask import Flask, render_template, request
import pickle

app = Flask(__name__)

model = pickle.load(open("model.pkl","rb"))
vectorizer = pickle.load(open("vectorizer.pkl","rb"))

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/predict',methods=['POST'])
def predict():

    news = request.form['news']

    vec = vectorizer.transform([news])

    result = model.predict(vec)

    return render_template("result.html",prediction=result[0])

if __name__ == "__main__":
    app.run(debug=True)