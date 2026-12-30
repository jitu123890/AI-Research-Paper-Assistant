
from utils.embeddings import load_embedding_model
from utils.faiss_store import search_faiss
from utils.prompts import prompt
from utils.llm import llm

embedding_model = load_embedding_model()


def ask_question(question, index, chunks):

    try:
        # Step 1: Convert query to embedding
        query_embedding = embedding_model.encode(
            question,
            convert_to_numpy=True
        )

        # Step 2: Retrieve relevant chunks
        retrieved_chunks = search_faiss(
            query_embedding,
            index,
            chunks,
            top_k=3
        )

        if not retrieved_chunks:
            return "I could not find relevant information in the research paper."

        # Step 3: Merge retrieved chunks
        context = "\n\n".join(retrieved_chunks)

        # Step 4: Create final prompt
        final_prompt = prompt.format(
            context=context,
            question=question
        )

        # Step 5: Generate response
        response = llm.invoke(final_prompt)

        return response.content

    except Exception as e:
        return f"Error generating answer: {str(e)}"
