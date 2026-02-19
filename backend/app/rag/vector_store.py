from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings

_vector_store = None

def get_vector_store():
    global _vector_store

    if _vector_store is not None:
        return _vector_store

    print("🔵 Building vector store (lazy init)")

    try:
        with open("app/rag/data/company_docs.txt") as f:
            text = f.read()

        splitter = RecursiveCharacterTextSplitter(
            chunk_size=300,
            chunk_overlap=50
        )
        docs = splitter.create_documents([text])

        embeddings = OpenAIEmbeddings()

        _vector_store = FAISS.from_documents(docs, embeddings)
        return _vector_store

    except Exception as e:
        # 🔥 CRITICAL: never crash the server
        print("❌ Vector store build failed:", e)
        return None
