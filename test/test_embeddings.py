from utils.pdf_loader import load_pdf
from utils.chunking import create_chunks
from utils.embeddings import create_embeddings

text = load_pdf("data/Cancer.pdf")

chunks = create_chunks(text)

embeddings = create_embeddings(chunks)

print("Total Chunks:", len(chunks))

print("Embedding Shape:")
print(embeddings.shape)

print("\nFirst Embedding Length:")
print(len(embeddings[0]))