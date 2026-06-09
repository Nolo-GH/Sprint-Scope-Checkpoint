from llama_index.core import VectorStoreIndex
from llama_index.core import StorageContext
from llama_index.vector_stores.chroma import ChromaVectorStore

import chromadb

# Load database
db = chromadb.PersistentClient(path="./chroma_db")

collection = db.get_collection("intimacyai")

vector_store = ChromaVectorStore(
    chroma_collection=collection
)

storage_context = StorageContext.from_defaults(
    vector_store=vector_store
)

index = VectorStoreIndex.from_vector_store(
    vector_store
)

retriever = index.as_retriever(
    similarity_top_k=3
)

query = input("Enter a question: ")

results = retriever.retrieve(query)

print("\nRetrieved Documents:\n")

for result in results:
    print(result.text)
    print("-" * 50)