from llama_index.core import VectorStoreIndex
from llama_index.core import StorageContext
from llama_index.vector_stores.chroma import ChromaVectorStore
from dotenv import load_dotenv
import os
import chromadb

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")


# Connect database
db = chromadb.PersistentClient(path="./chroma_db")

collection = db.get_collection("intimacyai")

vector_store = ChromaVectorStore(
    chroma_collection=collection
)

index = VectorStoreIndex.from_vector_store(
    vector_store
)

chat_engine = index.as_chat_engine(
    chat_mode="context",
    verbose=True
)

print("IntimacyAI Assistant")
print("Type 'exit' to quit.\n")

while True:

    user_input = input("You: ")

    if user_input.lower() == "exit":
        break

    response = chat_engine.chat(user_input)

    print("\nAssistant:")
    print(response)
    print()