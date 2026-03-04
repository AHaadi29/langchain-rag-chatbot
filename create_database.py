from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from dotenv import load_dotenv
import os
import shutil

print("Script started...")

load_dotenv()

CHROMA_PATH = "chroma"
DATA_PATH = "data"

def main():
    documents = load_documents()
    chunks = split_text(documents)
    save_to_chroma(chunks)

def load_documents():
    documents = []
    for file in os.listdir(DATA_PATH):
        if file.endswith(".md"):
            loader = TextLoader(
                os.path.join(DATA_PATH, file),
                encoding="utf-8"
            )
            documents.extend(loader.load())
    print(f"Loaded {len(documents)} documents.")
    return documents

def split_text(documents):
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=500,
        length_function=len,
        add_start_index=True,
    )
    chunks = text_splitter.split_documents(documents)
    print(f"Split into {len(chunks)} chunks.")

    documents = chunks[10]
    print(documents.page_content)
    print(documents.metadata)


    return chunks

def save_to_chroma(chunks):
    if os.path.exists(CHROMA_PATH):
        shutil.rmtree(CHROMA_PATH)

    def save_to_chroma(chunks):
     if os.path.exists(CHROMA_PATH):
        shutil.rmtree(CHROMA_PATH)

    embedding_model = HuggingFaceEmbeddings(
        model_name="all-MiniLM-L6-v2"
    )

    db = Chroma.from_documents(
        chunks,
        embedding_model,
        persist_directory=CHROMA_PATH
    )

    db.persist()
    print("Database created successfully.")
    print("Database created successfully.")

if __name__ == "__main__":
    main()