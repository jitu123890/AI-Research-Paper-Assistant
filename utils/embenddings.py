
from sentence_transformers import SentenceTransformer


def load_embedding_model():
    return SentenceTransformer("all-MiniLM-L6-v2")


def create_embeddings(chunks):
    model = load_embedding_model()
    return model.encode(chunks)
