from utils.pdf_loader import load_pdf
from utils.chunking import create_chunks
from utils.embeddings import create_embeddings, load_embedding_model
from archieve.vector_store import create_vector_store
from archieve.retriever import retrieve_chunks

# Load paper
text = load_pdf("data/Cancer.pdf")

# Create chunks
chunks = create_chunks(text)

# Create embeddings
embeddings = create_embeddings(chunks)

# Create vector store
vector_store = create_vector_store(chunks, embeddings)

# Load embedding model
model = load_embedding_model()

# User Query
query = "What are the causes of cancer?"

# Query embedding
query_embedding = model.encode(query)

# Retrieve chunks
retrieved_chunks = retrieve_chunks(
    query_embedding,
    vector_store,
    top_k=3
)

print("\nRetrieved Chunks:\n")

for i, chunk in enumerate(retrieved_chunks, 1):
    print(f"\n--- Chunk {i} ---\n")
    print(chunk[:500])
