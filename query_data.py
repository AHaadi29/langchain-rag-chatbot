from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os

load_dotenv()

CHROMA_PATH = "chroma"

def main():
    query_text = input("Ask a question: ")

    embedding_model = HuggingFaceEmbeddings(
        model_name="all-MiniLM-L6-v2"
    )

    db = Chroma(
        persist_directory=CHROMA_PATH,
        embedding_function=embedding_model
    )

    results = db.similarity_search(query_text, k=3)

    context_text = "\n\n---\n\n".join([doc.page_content for doc in results])

    prompt = f"""
Answer the question based only on the following context:

{context_text}

---

Question: {query_text}
"""

    llm = ChatGroq(
    model_name="llama-3.1-8b-instant",
    groq_api_key=os.getenv("GROQ_API_KEY")
)

    response = llm.invoke(prompt)

    print("\nAnswer:\n")
    print(response.content)


if __name__ == "__main__":
    main()