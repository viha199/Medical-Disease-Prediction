from flask import Flask, render_template, request
import joblib
import numpy as np

app = Flask(__name__)

heart_model = joblib.load("models/heart_model.pkl")
diabetes_model = joblib.load("models/diabetes_model.pkl")

@app.route("/")
def home():
    return render_template("index.html")


# ---------------- HEART DISEASE ----------------
@app.route("/heart", methods=["GET", "POST"])
def heart():
    if request.method == "POST":

        features = [
            float(request.form["age"]),
            float(request.form["sex"]),
            float(request.form["cp"]),
            float(request.form["trestbps"]),
            float(request.form["chol"]),
            float(request.form["fbs"]),
            float(request.form["restecg"]),
            float(request.form["thalach"]),
            float(request.form["exang"]),
            float(request.form["oldpeak"]),
            float(request.form["slope"]),
            float(request.form["ca"]),
            float(request.form["thal"])
        ]

        prediction = heart_model.predict([features])[0]

        result = "⚠️ High Risk of Heart Disease" if prediction == 1 else "✅ Low Risk of Heart Disease"

        return render_template("heart.html", prediction_text=result)

    return render_template("heart.html")


# ---------------- DIABETES (unchanged logic) ----------------
@app.route("/diabetes", methods=["GET", "POST"])
def diabetes():
    if request.method == "POST":

        # ✅ FIXED: 8 features (matches model training)
        features = [
            float(request.form["f1"]),  # Pregnancies
            float(request.form["f2"]),  # Glucose
            float(request.form["f3"]),  # Blood Pressure
            float(request.form["f4"]),  # Skin Thickness
            float(request.form["f5"]),  # Insulin
            float(request.form["f6"]),  # BMI
            float(request.form["f7"]),  # Diabetes Pedigree Function
            float(request.form["f8"])   # Age
        ]

        prediction = diabetes_model.predict([features])[0]

        result = "⚠️ Diabetes Detected" if prediction == 1 else "✅ No Diabetes"

        return render_template("diabetes.html", prediction_text=result)

    return render_template("diabetes.html")

if __name__ == "__main__":
    app.run(debug=True)