import streamlit as st

from utils.pdf_loader import load_pdf
from utils.chunking import create_chunks
from utils.embeddings import create_embeddings
from utils.faiss_store import create_faiss_index
from utils.research_assistant import ask_question

st.set_page_config(
    page_title="AI Research Paper Assistant",
    page_icon="📄",
    layout="wide"
)

st.title("📄 AI Research Paper Assistant")
st.write("Upload a research paper and chat with it using AI.")

uploaded_pdf = st.file_uploader(
    "Upload a Research Paper",
    type=["pdf"]
)

if uploaded_pdf:

    if (
        "current_pdf" not in st.session_state
        or st.session_state.current_pdf != uploaded_pdf.name
    ):

        with open("temp.pdf", "wb") as f:
            f.write(uploaded_pdf.read())

        with st.spinner("Processing Research Paper..."):

            text = load_pdf("temp.pdf")

            chunks = create_chunks(text)

            embeddings = create_embeddings(chunks)

            index = create_faiss_index(embeddings)

        st.session_state.index = index
        st.session_state.chunks = chunks
        st.session_state.current_pdf = uploaded_pdf.name
        st.session_state.messages = []

        st.success("Research Paper Processed Successfully!")

if "index" in st.session_state:

    for message in st.session_state.messages:

        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    question = st.chat_input("Ask anything about the paper...")

    if question:

        st.session_state.messages.append(
            {
                "role": "user",
                "content": question
            }
        )

        with st.chat_message("user"):
            st.markdown(question)

        with st.spinner("Generating Answer..."):

            answer = ask_question(
                question,
                st.session_state.index,
                st.session_state.chunks
            )

        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": answer
            }
        )

        with st.chat_message("assistant"):
            st.markdown(answer)