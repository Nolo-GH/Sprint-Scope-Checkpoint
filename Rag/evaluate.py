from llama_index.core import VectorStoreIndex
from llama_index.vector_stores.chroma import ChromaVectorStore

import chromadb

# Connect database
db = chromadb.PersistentClient(path="./chroma_db")

collection = db.get_collection("intimacyai")

vector_store = ChromaVectorStore(
    chroma_collection=collection
)

index = VectorStoreIndex.from_vector_store(
    vector_store
)

retriever = index.as_retriever(
    similarity_top_k=5
)

test_queries = [
    "How do I communicate boundaries?",
    "How can couples improve intimacy?",
    "How do I rebuild trust?",
    "How do I discuss fantasies safely?",
    "How can long-distance couples stay connected?"
]

hits = 0

for query in test_queries:

    results = retriever.retrieve(query)

    if len(results) > 0:
        hits += 1

    print(f"\nQuery: {query}")

    for result in results:
        print(result.text[:150])

hit_rate = hits / len(test_queries)

print("\nEvaluation Summary")
print(f"Hit Rate: {hit_rate:.2f}")