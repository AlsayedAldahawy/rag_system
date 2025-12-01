from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import SentenceTransformerEmbeddings
import uuid
import os

# Load local embedding model
embedding_model = SentenceTransformerEmbeddings(model_name="all-MiniLM-L6-v2")

# Create / load vector DB
vector_db = Chroma(
    collection_name="pdf_chunks",
    persist_directory="./chroma_db",
    embedding_function=embedding_model,
)


def add_chunks_to_db(chunks):
    ids = [str(uuid.uuid4()) for _ in chunks]
    vector_db.add_texts(texts=chunks, ids=ids)
    vector_db.persist()


def search_similar(question, k=5):
    results = vector_db.similarity_search(question, k=k)
    return [r.page_content for r in results]
