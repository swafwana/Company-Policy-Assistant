from dotenv import load_dotenv
from langchain_google_genai import GoogleGenerativeAIEmbeddings

load_dotenv()  # reads your API key from .env
model = GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001")

vector = model.embed_query("Employees get 10 days of sick leave per year.")
print(len(vector))   # how many numbers
print(vector[:5])    # the first five