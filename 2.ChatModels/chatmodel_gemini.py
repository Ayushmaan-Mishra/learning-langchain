from langchain_google_genai import GoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()

llm = GoogleGenerativeAI(model="gemini-3.1-flash-lite", temperature=0.7, max_tokens=256)
result = llm.invoke("Whats capital of India?")
print(result.content)