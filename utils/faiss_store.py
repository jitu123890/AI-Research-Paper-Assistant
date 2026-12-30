import faiss
import numpy as np


def create_faiss_index(embeddings):

    embeddings = np.array(embeddings).astype("float32")

    dimension = embeddings.shape[1]

    index = faiss.IndexFlatL2(dimension)

    index.add(embeddings)

    return index


def search_faiss(query_embedding, index, chunks, top_k=3):

    query_embedding = np.array([query_embedding]).astype("float32")

    distances, indices = index.search(query_embedding, top_k)

    retrieved_chunks = [
        chunks[idx]
        for idx in indices[0]
    ]

    return retrieved_chunks