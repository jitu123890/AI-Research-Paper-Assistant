from utils.pdf_loader import load_pdf
from utils.chunking import create_chunks
from utils.embeddings import create_embeddings, load_embedding_model
from utils.faiss_store import create_faiss_index, search_faiss

text = load_pdf("data/Cancer.pdf")

chunks = create_chunks(text)

embeddings = create_embeddings(chunks)

index = create_faiss_index(embeddings)

model = load_embedding_model()

query = "What are the causes of cancer?"

query_embedding = model.encode(query)

retrieved_chunks = search_faiss(
    query_embedding,
    index,
    chunks,
    top_k=3
)

for i, chunk in enumerate(retrieved_chunks, 1):

    print(f"\n----- Chunk {i} -----\n")

    print(chunk[:500])