import os

from langchain_community.document_loaders import Docx2txtLoader

DOCUMENTS_PATH = "documents"


def load_documents():

    documents = []

    for file in os.listdir(DOCUMENTS_PATH):

        if file.endswith(".docx"):

            file_path = os.path.join(
                DOCUMENTS_PATH,
                file
            )

            loader = Docx2txtLoader(file_path)

            loaded_docs = loader.load()

            for doc in loaded_docs:
                doc.metadata["source"] = file

            documents.extend(loaded_docs)

    return documents