from ingestion.embedding_generator import get_embedding_model
from ingestion.faiss_store import load_vector_store


class RetrievalAgent:

    def __init__(self):

        self.embeddings = get_embedding_model()

        self.vector_store = load_vector_store(
            self.embeddings
        )

    def retrieve(self, query, k=4):

        docs = self.vector_store.similarity_search(
            query,
            k=k
        )

        if not docs:

            return {
                "status": "insufficient",
                "documents": [],
                "context": ""
            }

        context = "\n\n".join(
            [doc.page_content for doc in docs]
        )

        return {
            "status": "success",
            "documents": docs,
            "context": context
        }