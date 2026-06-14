# 🏥 Medical Disease Prediction Platform (ML + Flask)

A Machine Learning based web application that predicts the risk of **Heart Disease** and **Diabetes** using user medical inputs. Built using **Python, Flask, and Scikit-learn**, this project demonstrates end-to-end ML deployment in a web app.

---

# 🚀 Features

- 🫀 Heart Disease Prediction using ML model
- 🩸 Diabetes Prediction using ML model
- 🌐 Flask-based web interface
- 📊 Trained on real-world medical datasets
- ⚡ Fast and lightweight predictions
- 🎯 Beginner-friendly ML + Web project

---

# 🧠 Machine Learning Models

- Random Forest Classifier
- Supervised Learning (Classification)
- Scikit-learn framework

---

# 📁 Project Structure

medical-disease-prediction-platform/
│
├── app.py
├── requirements.txt
├── README.md
│
├── models/
│   ├── heart_model.pkl
│   ├── diabetes_model.pkl
│
├── data/
│   ├── heart.csv
│   ├── diabetes.csv
│
├── training/
│   ├── train_heart.py
│   ├── train_diabetes.py
│
├── templates/
│   ├── index.html
│   ├── heart.html
│   ├── diabetes.html
│
├── static/
│   ├── style.css

---

# 📊 Datasets Used

## 🫀 Heart Disease Dataset (UCI)

- Source: UCI Machine Learning Repository  
- Description: Medical attributes like chest pain, cholesterol, ECG, etc.

Dataset Link:
https://archive.ics.uci.edu/ml/datasets/heart+disease

---

## 🩸 Diabetes Dataset (Pima Indians)

- Source: UCI / Kaggle  
- Description: Medical diagnostic features for diabetes prediction

UCI Dataset Link:
https://archive.ics.uci.edu/ml/datasets/pima+indians+diabetes

Kaggle Dataset Link:
https://www.kaggle.com/datasets/uciml/pima-indians-diabetes-database

---

# ⚙️ Installation & Setup

## 1. Clone repository
git clone https://github.com/your-username/medical-disease-prediction-platform.git
cd medical-disease-prediction-platform

---

## 2. Install dependencies
pip install -r requirements.txt

---

## 3. Train models
python training/train_heart.py
python training/train_diabetes.py

---

## 4. Run application
python app.py

---

## 5. Open in browser
http://127.0.0.1:5000/

---

# 🧪 Input Features

## 🫀 Heart Disease (13 features)
- Age
- Sex
- Chest Pain Type
- Resting Blood Pressure
- Cholesterol
- Fasting Blood Sugar
- Rest ECG
- Max Heart Rate
- Exercise Angina
- Oldpeak
- Slope
- Major Vessels
- Thal

---

## 🩸 Diabetes (8 features)
- Pregnancies
- Glucose
- Blood Pressure
- Skin Thickness
- Insulin
- BMI
- Diabetes Pedigree Function
- Age

---

# 📌 Important Notes

- This project is for educational purposes only
- Not intended for real medical diagnosis
- Accuracy depends on dataset quality and model training

---

# 📈 Future Improvements

- Add more diseases (Liver, Kidney, Cancer)
- Show prediction probability (risk %)
- Improve UI with sliders and dropdowns
- Add database for patient history
- Deploy on cloud (Render / HuggingFace)

---

# 👨‍💻 Tech Stack

- Python
- Flask
- Scikit-learn
- Pandas
- HTML / CSS

---

# ⭐ Goal of the Project

To build a simple but scalable AI-powered healthcare prediction system demonstrating ML + web integration skills.