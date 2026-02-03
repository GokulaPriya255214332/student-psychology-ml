from flask import Flask, render_template, request
import joblib

app = Flask(__name__)
model = joblib.load("stress_model.pkl")

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    q1 = int(request.form["q1"])
    q2 = int(request.form["q2"])
    q3 = int(request.form["q3"])

    prediction = model.predict([[q1, q2, q3]])

    if prediction[0] == 0:
        result = "High Stress"
    elif prediction[0] == 1:
        result = "Medium Stress"
    else:
        result = "Low Stress"

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(host="0.0.0.0",port=10000)
