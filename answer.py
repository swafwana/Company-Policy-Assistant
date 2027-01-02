from langchain_chroma import Chroma
from langchain_google_genai import ChatGoogleGenerativeAI
from store import client, model

db = Chroma(client=client, collection_name="company_policies",
            embedding_function=model)
retriever = db.as_retriever(search_type="mmr",
                            search_kwargs={"k": 4, "fetch_k": 10})
llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite", temperature=0.1)

def label(meta):
    unit = "Row" if meta["source"].endswith(".csv") else "Page"
    return f"[{meta['source']}, {unit} {meta['page']}]"

def answer(question):
    docs = retriever.invoke(question)
    context = "\n\n".join(f"{label(d.metadata)}\n{d.page_content}" for d in docs)
    prompt = f"""You are an HR policy assistant.
Answer ONLY using the context below. After each fact, cite its source exactly as shown.
Use a separate pair of brackets for each source, never combine them.
If the answer is not in the context, reply with only: I_DONT_KNOW
Do not give legal advice.

Context:
{context}

Question: {question}"""
    return llm.invoke(prompt).text

if __name__ == "__main__":
    while True:
        question = input("\nAsk (or press Enter to quit): ").strip()
        if not question:
            break
        print(answer(question))