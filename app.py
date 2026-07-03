import streamlit as st
import google.generativeai as genai
from dotenv import load_dotenv
import os
load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-2.5-flash")

st.set_page_config(page_title="AI Interview Assistant")

st.title("🤖 AI Interview Assistant")

question = st.text_input("Enter your interview question")

if question:
    with st.spinner("Thinking..."):
       prompt = f"""
You are an AI Interview Assistant.

Your job is ONLY to answer interview-related questions.

If the user asks anything unrelated to interviews, politely reply:
"I can only answer interview-related questions."

User Question:
{question}
"""

    response = model.generate_content(prompt)
    st.write(response.text)