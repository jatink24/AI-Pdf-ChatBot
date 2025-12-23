import streamlit as st
from chatbot import read_pdf, chunk_text, ask_pdf

st.set_page_config(page_title="AI PDF Chatbot", layout="centered")

st.title("📄 AI PDF Chatbot")
st.caption("Upload a PDF and ask questions")

uploaded_file = st.file_uploader("Upload PDF", type=["pdf"])

if uploaded_file:
    with st.spinner("Reading PDF..."):
        text = read_pdf(uploaded_file)
        chunks = chunk_text(text)

    st.success("PDF loaded successfully!")

    question = st.text_input("Ask a question from the PDF")

    if question:
        with st.spinner("Thinking..."):
            answer = ask_pdf(question, chunks)
        st.markdown("### 🤖 Answer")
        st.write(answer)
