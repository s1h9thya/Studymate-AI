import streamlit as st
from pdf_parser import extract_chunks
from retriever import build_index, query_index
from generator import ask_llm

st.set_page_config(page_title="StudyMate", layout="wide")
st.title("📚 StudyMate - AI-Powered PDF Q&A System")

uploaded_files = st.file_uploader("Upload academic PDFs", accept_multiple_files=True)
question = st.text_input("Ask a question based on the PDFs")

if uploaded_files and question:
    chunks = extract_chunks(uploaded_files)
    index, metadata = build_index(chunks)
    top_chunks = query_index(index, metadata, question)
    answer = ask_llm(top_chunks, question)

    st.markdown(f"### 🧠 Answer:\n{answer}")
    with st.expander("📌 Referenced Paragraphs"):
        for chunk in top_chunks:
            st.text(chunk['text'])

