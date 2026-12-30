from utils.pdf_loader import load_pdf
from utils.chunking import create_chunks

text = load_pdf("data/Cancer.pdf")

chunks = create_chunks(text)

print("Total Chunks:", len(chunks))

print("\nLength of First Chunk:")
print(len(chunks[0]))

print("\nFirst Chunk Preview:")
print(chunks[0][:500])