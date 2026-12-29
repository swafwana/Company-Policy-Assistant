import chromadb
from dotenv import load_dotenv
from langchain_google_genai import GoogleGenerativeAIEmbeddings

load_dotenv()
model = GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001")

texts = [
    "Employees get 10 days of sick leave per year.",
    "Passwords must be at least 12 characters long.",
]

client = chromadb.PersistentClient(path="chroma_db")
collection = client.get_or_create_collection("practice_gemini")
collection.upsert(ids=["1", "2"], documents=texts,
                  embeddings=model.embed_documents(texts))

question = "What if I fall ill?"
result = collection.query(query_embeddings=[model.embed_query(question)], n_results=1)
print(result["documents"])