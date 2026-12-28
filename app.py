
import os
import streamlit as st
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv(override=True)

client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)

st.title("AI HR ASSISTANT")
st.write("Welcome! How can I help you?")

st.write("1. Leave Policy")
st.write("2. Work From Home Policy")
st.write("3. Holiday Information")
st.write("4. Exit")

choice = st.selectbox(
    "Enter your choice (1-4):",
    ["1", "2", "3", "4"]
)

if st.button("Submit"):

    if choice == "1":
        question = "Explain the general employee leave policy."

    elif choice == "2":
        question = "Explain a general work from home policy."

    elif choice == "3":
        question = "Explain the importance of holiday policies for employees."

    elif choice == "4":
        st.success("Thank you for using HR Assistant!")
        st.stop()

    else:
        st.error("Invalid choice. Please try again.")
        st.stop()

    try:
        with st.spinner("Getting your answer..."):

            response = client.chat.completions.create(
                model="openai/gpt-oss-20b",
                messages=[
                    {"role": "user", "content": question}
                ]
            )

        st.subheader("AI Response")
        st.write(response.choices[0].message.content)

    except Exception as e:
        st.error(f"Error: {e}")
