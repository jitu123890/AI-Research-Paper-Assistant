from utils.pdf_loader import load_pdf
from utils.chunking import create_chunks
from utils.embeddings import create_embeddings
from utils.faiss_store import create_faiss_index
from utils.research_assistant import ask_question

text = load_pdf("data/Cancer.pdf")

chunks = create_chunks(text)

embeddings = create_embeddings(chunks)

index = create_faiss_index(embeddings)

question = "What are the causes of cancer?"

answer = ask_question(
    question,
    index,
    chunks
)

print(answer)