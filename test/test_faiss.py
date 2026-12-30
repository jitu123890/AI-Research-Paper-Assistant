from utils.pdf_loader import load_pdf
from utils.chunking import create_chunks
from utils.embeddings import create_embeddings
from utils.faiss_store import create_faiss_index

text = load_pdf("data/Cancer.pdf")

chunks = create_chunks(text)

embeddings = create_embeddings(chunks)

index = create_faiss_index(embeddings)

print("Total vectors stored:", index.ntotal)