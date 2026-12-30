# 📄 AI Research Paper Assistant

An AI-powered Research Paper Assistant that allows users to upload academic research papers in PDF format and interact with their content using Natural Language Processing and Retrieval-Augmented Generation (RAG).

Users can ask questions about uploaded research papers and receive context-aware answers generated using Large Language Models.

## 🚀 Live Demo

[Open AI Research Paper Assistant](YOUR_STREAMLIT_APP_URL)

## ✨ Features

- **PDF Upload:** Upload academic research papers in PDF format.
- **Text Extraction:** Extract textual information from PDF documents.
- **Text Chunking:** Divide large documents into smaller, manageable chunks.
- **Semantic Embeddings:** Convert text into numerical vector representations using Sentence Transformers.
- **Vector Search:** Retrieve relevant document sections using FAISS.
- **AI-Powered Chatbot:** Generate answers using an LLM.
- **Context-Aware Responses:** Answer questions based on the uploaded research paper.
- **Interactive Interface:** User-friendly chatbot interface built with Streamlit.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming |
| Streamlit | Web application |
| PyPDF | PDF text extraction |
| Sentence Transformers | Text embeddings |
| FAISS | Vector similarity search |
| Gemini API / Ollama | LLM-based answer generation |
| LangChain | LLM integration |

## 🏗️ Project Architecture

1. Upload research paper in PDF format.
2. Extract text from the uploaded document.
3. Split extracted text into smaller chunks.
4. Generate embeddings using Sentence Transformers.
5. Store embeddings in a FAISS vector index.
6. Convert the user's question into an embedding.
7. Retrieve the top 3 relevant chunks.
8. Pass retrieved context and the question to the LLM.
9. Generate and display the answer through Streamlit.

## 📂 Project Structure

```text
AI-Research-Paper-Assistant/
│
├── main.py
├── requirements.txt
├── README.md
├── .gitignore
│
└── utils/
    ├── __init__.py
    ├── pdf_loader.py
    ├── chunking.py
    ├── embeddings.py
    ├── faiss_store.py
    ├── prompts.py
    ├── llm.py
    └── research_assistant.py
```

## ⚙️ Installation and Setup

### 1. Clone Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd AI-Research-Paper-Assistant
```

### 2. Create Virtual Environment

```bash
python -m venv .venv
```

Activate environment on Windows:

```bash
.venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure API Key

For Gemini deployment, configure your API key using Streamlit secrets:

```toml
GEMINI_API_KEY = "your_api_key"
```

Never upload your API key to GitHub.

### 5. Run Application

```bash
streamlit run main.py
```

## 💬 Example Questions

- What is the main objective of this research paper?
- Explain the methodology used in the study.
- What are the major findings?
- What datasets were used?
- What are the limitations of the research?

## 🔮 Future Improvements

- Support multiple PDF uploads.
- Generate automatic research paper summaries.
- Extract important equations and tables.
- Provide page-wise source references.
- Enable conversation history.
- Support multilingual research paper interaction.

## 👨‍💻 Author

**Jitendra**

GitHub: [jitu123890](https://github.com/jitu123890)

---

⭐ If you find this project useful, consider giving the repository a star!
