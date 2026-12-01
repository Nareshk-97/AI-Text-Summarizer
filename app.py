
import streamlit as st
from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")

st.title("AI Text Summarizer")

st.write("Enter your text below to generate a summary.")

user_text = st.text_area(
    "Enter your paragraph:",
    height=250,
    placeholder="Paste your long text here..."
)

if st.button("Summarize"):

    if not user_text.strip():
        st.warning("Please enter some text!")

    elif not api_key:
        st.error("OpenAI API key not found!")

    else:
        try:
            client = OpenAI(api_key=api_key)

            with st.spinner("Generating summary..."):

                response = client.responses.create(
                    model="gpt-4.1-mini",
                    instructions="You are an AI text summarizer. Summarize the given text clearly and preserve important information.",
                    input=user_text
                )

                summary = response.output_text

            st.subheader("Generated Summary")
            st.write(summary)

        except Exception as e:
            st.error(f"Error: {e}")
