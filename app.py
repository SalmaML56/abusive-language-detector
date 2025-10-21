import streamlit as st
import joblib

# Load model pipeline
pipeline = joblib.load("models/abuse_detection_pipeline.pkl")

# Custom CSS for styling
st.markdown("""
    <style>
    body {
        background-color: #1c1c1c;
        font-family: 'Segoe UI', sans-serif;
    }
    .main-title {
        font-size: 36px;
        font-weight: 600;
        color: white;
        text-align: center;
        margin-bottom: 30px;
    }
    .input-label {
        font-size: 18px;
        font-weight: 500;
        color: white;
        margin-bottom: 10px;
    }
    .result-box {
        background-color: #ecf0f1;
        padding: 25px;
        border-radius: 10px;
        margin-top: 25px;
        font-size: 18px;
        color: #34495e;
        text-align: center;
    }
    .yes {
        color: #c0392b;
        font-size: 24px;
        font-weight: bold;
    }
    .no {
        color: #2ecc71;
        font-size: 24px;
        font-weight: bold;
    }
    .message {
        margin-top: 10px;
        font-size: 16px;
        font-weight: 500;
        color: #2c3e50;
    }
    .comment-preview {
        margin-top: 15px;
        font-style: italic;
        color: #7f8c8d;
    }
    </style>
""", unsafe_allow_html=True)

# App title
st.markdown('<div class="main-title">Abusive Language Detection Tool</div>', unsafe_allow_html=True)

# Input box
st.markdown('<div class="input-label">Enter a comment below:</div>', unsafe_allow_html=True)
user_input = st.text_area("", height=150)

# Predict button
if st.button("Analyze"):
    if user_input.strip() == "":
        st.warning("Please enter a comment to analyze.")
    else:
        # Predict
        raw_pred = pipeline.predict([user_input])[0]

        # Normalize prediction
        prediction = "YES" if raw_pred in ["YES", 1, '1'] else "NO"

        # Style and message
        if prediction == "YES":
            label = "YES"
            style = "yes"
            message = "This comment contains abusive language."
        else:
            label = "NO"
            style = "no"
            message = "This comment does not contain abusive language."

        # Display result
        st.markdown(f"""
            <div class="result-box">
                <div class="{style}">{label}</div>
                <div class="message">{message}</div>
                <div class="comment-preview">"{user_input.strip()}"</div>
            </div>
        """, unsafe_allow_html=True)