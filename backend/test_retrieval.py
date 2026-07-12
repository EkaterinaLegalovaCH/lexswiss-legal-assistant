import chromadb


client = chromadb.PersistentClient(path="./chroma_db")
collection = client.get_collection("swiss_law_or")

print("Connected to CromaDB")
print(f"Total articles in Data BAse {collection.count()}")
print("-" * 60)

#Test question n1
query1 = "How can I terminate my rental contract?"

print(f"User's question: {query1}\n")

results1 = collection.query(
    query_texts=[query1],
    n_results=3,
    where={"category": "tenancy"}
)

for i, (document, metadata) in enumerate(zip(results1["documents"][0], results1["metadatas"][0]), 1):
    print(f"Result #{i}")
    print(f"Category: {metadata['category']}")
    print(f"Article: {metadata['article']}")
    print(f"Paragraph: {metadata['paragraph']}")
    print(f"Text: {document}")
    print(f"Source: {metadata['url']}")
    print("-" * 60)

print("\n" + "-" * 80 + "\n")

#Test question n2
query2 = "What is the notice period to terminate an employment contract?"

print(f"User's question: {query2}\n")

results2 = collection.query(
    query_texts=[query2],
    n_results=3,
    where={"category": "employment"}
)

for i, (document, metadata) in enumerate(zip(results2["documents"][0], results2["metadatas"][0]), 1):
    print(f"Result #{i}")
    print(f"Category: {metadata['category']}")
    print(f"Article: {metadata['article']}")
    print(f"Paragraph: {metadata['paragraph']}")
    print(f"Text: {document}")
    print(f"Source: {metadata['url']}")
    print("-" * 60)
