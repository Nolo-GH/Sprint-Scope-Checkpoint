from llama_index.core import VectorStoreIndex, SimpleDirectoryReader
from llama_index.core import StorageContext
from llama_index.vector_stores.chroma import ChromaVectorStore
from dotenv import load_dotenv
import os
import chromadb

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# Load documents
documents = SimpleDirectoryReader("../data").load_data()

# Create ChromaDB client
db = chromadb.PersistentClient(path="./chroma_db")

# Create collection
chroma_collection = db.get_or_create_collection("intimacyai")

# Connect Chroma to LlamaIndex
vector_store = ChromaVectorStore(
    chroma_collection=chroma_collection
)

storage_context = StorageContext.from_defaults(
    vector_store=vector_store
)

# Create index
index = VectorStoreIndex.from_documents(
    documents,
    storage_context=storage_context
)

print("Documents successfully indexed.")