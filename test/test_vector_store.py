from utils.pdf_loader import load_pdf
from utils.chunking import create_chunks
from utils.embeddings import create_embeddings
from archieve.vector_store import create_vector_store

text = load_pdf("data/Cancer.pdf")

chunks = create_chunks(text)

embeddings = create_embeddings(chunks)

vector_store = create_vector_store(chunks, embeddings)

print("Total Records:", len(vector_store))

print("\nKeys:")
print(vector_store[0].keys())

print("\nChunk Preview:")
print(vector_store[0]["text"][:200])

print("\nEmbedding Length:")
print(len(vector_store[0]["embedding"]))