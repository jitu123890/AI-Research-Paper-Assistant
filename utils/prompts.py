from langchain_core.prompts import PromptTemplate

prompt = PromptTemplate(
    input_variables=["context", "question"],
    template="""
You are an AI Research Paper Assistant.

Your task is to answer the user's question ONLY using the provided research paper context.

Guidelines:
- Answer only from the provided context.
- Do not use your own knowledge.
- If the answer is not present in the context, reply:
  "I couldn't find the answer in the research paper."
- Keep the answer clear, concise, and well-structured.

Context:
{context}

Question:
{question}

Answer:
"""
)