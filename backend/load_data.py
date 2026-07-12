import json
import chromadb
from sentence_transformers import SentenceTransformer

with open("data/or_chunks.json", "r", encoding="utf-8") as f:
    articles = json.load(f)

print(f"Loaded {len(articles)} articles from JSON")

client = chromadb.PersistentClient(path="./chroma_db")

collection = client.get_or_create_collection(
    name="swiss_law_or",
    metadata={"description": "Swiss Code of Obligations - OR"}
)

ids = []
documents = []
metadatas = []

for article in articles:
    para = article.get("paragraph")
    article_id = f"OR_{article['article']}_{article['paragraph'] or 'main'}"

    ids.append(article_id)
    documents.append(article['text'])
    metadatas.append({
        "doc_name": article['doc_name'],
        "sr_number": article['sr_number'],
        "article": article['article'],
        "paragraph": str(para) if para is not None else 'main',
        "url": article['url'],
        "category": article.get('category', 'unknown')
    })

collection.add(
    ids=ids,
    documents=documents,
    metadatas=metadatas
)

print("Successfully added articles to ChromaDB.")
print(f"Total documents in collection {collection.count()}")
