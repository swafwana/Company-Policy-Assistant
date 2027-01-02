import chromadb
from dotenv import load_dotenv
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from chunker import make_chunks

load_dotenv()
model = GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001")
client = chromadb.PersistentClient(path="chroma_db")
collection = client.get_or_create_collection(
    "company_policies", metadata={"hnsw:space": "cosine"})

def build():
    chunks = make_chunks()
    texts = [c["text"] for c in chunks]
    collection.upsert(
        ids=[f"{c['source']}-{i}" for i, c in enumerate(chunks)],
        documents=texts,
        embeddings=model.embed_documents(texts),
        metadatas=[{"source": c["source"], "page": c["page"],
                    "section": c["section"]} for c in chunks])
    print(collection.count(), "chunks stored")

def search(question, k=3):
    result = collection.query(
        query_embeddings=[model.embed_query(question)], n_results=k)
    for text, meta in zip(result["documents"][0], result["metadatas"][0]):
        print(f"\n[{meta['source']}, Page {meta['page']}]\n{text[:200]}")

if __name__ == "__main__":
    build()
    search("How many casual leaves do I get?")