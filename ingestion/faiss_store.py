import os

from langchain_community.vectorstores import FAISS

FAISS_PATH = "vector_store/faiss_index"


def create_vector_store(chunks, embeddings):

    vector_store = FAISS.from_documents(
        documents=chunks,
        embedding=embeddings
    )

    vector_store.save_local(FAISS_PATH)

    return vector_store


def load_vector_store(embeddings):

    if not os.path.exists(FAISS_PATH):

        raise FileNotFoundError(
            "FAISS index not found. Run ingestion first."
        )

    vector_store = FAISS.load_local(
        FAISS_PATH,
        embeddings,
        allow_dangerous_deserialization=True
    )

    return vector_store