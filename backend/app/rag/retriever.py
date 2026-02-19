from app.rag.vector_store import get_vector_store

def retrieve_context(query: str, k: int = 3) -> str:
    vector_store = get_vector_store()

    if vector_store is None:
        return ""

    docs = vector_store.similarity_search(query, k=k)
    return "\n".join(doc.page_content for doc in docs)
