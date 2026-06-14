import streamlit as st
import google.generativeai as genai

# Configure Gemini API
genai.configure(api_key="YOUR_GEMINI_API_KEY")

# Load Model
model = genai.GenerativeModel("gemini-2.5-flash")

# Title
st.title("🤖 AI Interview Question Generator")

# Input
role = st.text_input("Enter Job Role")

# Button
if st.button("Generate Questions"):

    prompt = f"""
    You are an expert technical interviewer.

    Generate:
    1. 10 Technical Interview Questions
    2. 5 HR Interview Questions
    3. Short Sample Answers

    Job Role: {role}
    """

    response = model.generate_content(prompt)

    st.subheader("Interview Questions")
    st.write(response.text)