from pathlib import Path
import pandas as pd
import pdfplumber

def load_documents(folder="data"):
    docs = []
    for path in Path(folder).glob("*.pdf"):
        if path.name == "faq.pdf":   # same content as faq.csv
            continue
        with pdfplumber.open(path) as pdf:
            for number, page in enumerate(pdf.pages, start=1):
                docs.append({"text": page.extract_text() or "",
                             "source": path.name, "page": number})

    for row, item in pd.read_csv(Path(folder) / "faq.csv").iterrows():
        docs.append({"text": f"Q: {item['question']}\nA: {item['answer']}",
                     "source": "faq.csv", "page": row + 1})  # row number
    return docs

if __name__ == "__main__":
    docs = load_documents()
    print(len(docs), "pieces loaded")
    print(docs[0])