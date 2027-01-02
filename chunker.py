from langchain_text_splitters import RecursiveCharacterTextSplitter
from loader import load_documents

def make_chunks():
    splitter = RecursiveCharacterTextSplitter(chunk_size=800, chunk_overlap=150)
    chunks = []
    for doc in load_documents():
        is_csv = doc["source"].endswith(".csv")
        section = "FAQ" if is_csv else doc["text"].split("\n")[1]
        for text in splitter.split_text(doc["text"]):
            chunks.append({"text": text, "source": doc["source"],
                           "page": doc["page"], "section": section})
    return chunks

if __name__ == "__main__":
    chunks = make_chunks()
    print(len(chunks), "chunks")
    print(chunks[0])