def create_vector_store(chunks, embeddings):

    vector_store = []

    for chunk, embedding in zip(chunks, embeddings):

        vector_store.append(
            {
                "text": chunk,
                "embedding": embedding
            }
        )

    return vector_store