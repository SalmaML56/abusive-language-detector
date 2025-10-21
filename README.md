# Abusive Language Detection App

A powerful Streamlit app that detects abusive or offensive language in user comments using a machine learning model trained on real-world data. Built for recruiters, researchers, and educators who value ethical AI and clean UI.

 **Live Demo:**  
 [Click here to try the app](https://abusive-language-detector-3uuu3mwzvgz3utphwujo6p.streamlit.app/)

---

##Features

-  Detects abusive language in English comments
-  Trained on a balanced, manually curated dataset
-  Clean, branded UI with bold YES/NO feedback
-  Comment preview and clear messaging
-  Deployable via Streamlit Cloud

---

## Model Overview

- **Preprocessing:** Lowercasing, punctuation removal, stopword filtering, lemmatization  
- **Vectorization:** TF-IDF with n-gram support  
- **Model:** Calibrated SVM via `CalibratedClassifierCV`  
- **Balancing:** Minority class upsampling using `resample()`  
- **Evaluation:** Classification report, confusion matrix, train/test accuracy

---

##Tech Stack

- Python  
- Scikit-learn  
- Pandas  
- NLTK  
- Streamlit  
- Joblib

---

## Installation (Local)

```bash
git clone https://github.com/SalmaML56/abusive-language-detector.git
cd abusive-language-detector
pip install -r requirements.txt
streamlit run app.py
