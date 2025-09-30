from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os

load_dotenv()

groq_key = os.getenv("GROQ_API_KEY")
if not groq_key:
    raise ValueError("❌ Missing GROQ_API_KEY in .env file")

llm = ChatGroq(groq_api_key=groq_key, model_name="llama-3.3-70b-versatile")

if __name__ == "__main__":
    response = llm.invoke("Two most important ingredients in samosa are")
    print(response.content)
