import chromadb
from config import CHROMA_DB_PATH, COLLECTION_NAME

_client = None
_collection = None

def get_collection():
    global _client, _collection
    if _collection is None:
        _client = chromadb.PersistentClient(CHROMA_DB_PATH)
        _collection = _client.get_collection(COLLECTION_NAME)
    return _collection

def search_articles(question: str, category: str = None, n_results: int = 5):
    collection = get_collection()

    where_filter = {"category": category} if category else None

    results = collection.query(
        query_texts=[question],
        n_results=n_results,
        where=where_filter
    )

    return results

