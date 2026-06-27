import os

from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter


def load_company_documents():

    documents = []

    documents_folder = "documents"

    for file in os.listdir(documents_folder):

        if file.endswith(".txt"):

            loader = TextLoader(
                os.path.join(documents_folder, file),
                encoding="utf-8"
            )

            documents.extend(loader.load())

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )

    split_docs = splitter.split_documents(documents)

    return split_docs
