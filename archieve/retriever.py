from sklearn.metrics.pairwise import cosine_similarity
import numpy as np


def retrieve_chunks(query_embedding, vector_store, top_k=3):

    stored_embeddings = np.array(
        [record["embedding"] for record in vector_store]
    )

    similarities = cosine_similarity(
        [query_embedding],
        stored_embeddings
    )[0]

    top_indices = similarities.argsort()[-top_k:][::-1]

    retrieved_chunks = [
        vector_store[idx]["text"]
        for idx in top_indices
    ]

    return retrieved_chunks