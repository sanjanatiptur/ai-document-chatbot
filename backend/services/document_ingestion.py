import os
from langchain_community.document_loaders import PyPDFLoader, TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import OllamaEmbeddings
from langchain_community.vectorstores import Chroma

DOCUMENTS_PATH = "documents"

def ingest_documents():
    files = os.listdir(DOCUMENTS_PATH)
    documents = []

    for file in files:

        if file.endswith(".txt"):
            file_path = os.path.join(DOCUMENTS_PATH, file)
            loader = TextLoader(file_path)
            documents.extend(loader.load())
        
        elif file.endswith(".pdf"):
            file_path = os.path.join(DOCUMENTS_PATH, file)
            loader = PyPDFLoader(file_path)
            documents.extend(loader.load())
    
    text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=100
    )

    chunks = text_splitter.split_documents(documents)

    embeddings = OllamaEmbeddings(model="nomic-embed-text")

    vector_store = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory="chroma_db"
    )

    vector_store.persist()

    print("Documents successfully ingested into Chroma.")