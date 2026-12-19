# 📊 Customer Churn Prediction App

An AI-powered web application that predicts whether a customer is likely to leave a service using Machine Learning.

## 🚀 Live Demo

https://customer-churn-hariprasath.streamlit.app/

## 🎯 Project Overview

This project uses a Random Forest Classification model to predict customer churn based on customer information.

Users can enter customer details and receive a churn prediction with a probability score.

## ✨ Features

- Customer age input
- Monthly charges input
- Customer tenure input
- Contract type selection
- Machine Learning prediction
- Churn probability display
- Interactive Streamlit interface

## 🛠️ Technologies Used

- Python
- Pandas
- Scikit-learn
- Random Forest Classifier
- Streamlit
- Joblib

## 📂 Project Structure

```text
Customer-Churn-Prediction-App/
│
├── app.py
├── churn_model.pkl
├── requirements.txt
└── README.md
```

## ⚙️ Installation

1. Clone the repository:

```bash
git clone https://github.com/hariprasath7-web/-Customer-Churn-Prediction-App.git
```

2. Open the project folder:

```bash
cd -Customer-Churn-Prediction-App
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Run the application:

```bash
python -m streamlit run app.py
```

## 🤖 Machine Learning Model

- Algorithm: Random Forest Classifier
- Task: Binary Classification
- Target: Customer Churn
- Model file: churn_model.pkl

## 📊 Dataset

Subscription Churn Sample Dataset.

The dataset contains customer information such as age, monthly charges, tenure, contract type and churn status.

## ⚠️ Limitations

This project uses a very small sample dataset. Predictions are intended for educational demonstration and should not be treated as reliable real-world customer decisions.

## 📸 Application Screenshots

### Homepage
![Homepage](Screenshot%202026-12-19%20195131.png)

### Prediction Result
![Prediction Result](Screenshot%202026-12-19%20195154.png)

## 🌐 Live Application
[Click here to try Customer Churn Prediction](https://customer-churn-hariprasath.streamlit.app/)

## 👨‍💻 Author

**Hariprasath R**

B.Tech – Artificial Intelligence and Data Science

GitHub: https://github.com/hariprasath7-web

## 📜 License

Created for educational and learning purposes.
