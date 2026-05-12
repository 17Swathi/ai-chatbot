import streamlit as st

st.title("My AI Chatbot")

question = st.text_input("Ask something")

if st.button("Answer"):

    if "hello" in question.lower():
        st.write("Hello User 👋")

    elif "ai" in question.lower():
        st.write("AI means Artificial Intelligence")

    elif "python" in question.lower():
        st.write("Python is a programming language")

    else:
        st.write("I am still learning...")
