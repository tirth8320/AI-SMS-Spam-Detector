
import streamlit as st
import joblib
import re
from pathlib import Path

st.set_page_config(
    page_title="AI Spam Detector",
    page_icon="🛡️"
)

model_path = Path(__file__).parent / "models/spam_detector.pkl"
model = joblib.load(model_path)

def clean_text(text):
    text = text.lower()
    text = re.sub(r'\s+', ' ', text)
    return text.strip()

st.title("🛡️ AI Spam Detector")

message = st.text_area("Enter your SMS message")

if st.button("Detect Spam"):
    if not message.strip():
        st.warning("Please enter a message.")
    else:
        prediction = model.predict([clean_text(message)])[0]

        if prediction == 1:
            st.error("⚠️ Spam Detected!")
        else:
            st.success("✅ Not Spam")
