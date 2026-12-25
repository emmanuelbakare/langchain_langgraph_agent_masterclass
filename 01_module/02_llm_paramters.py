from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import os

load_dotenv()

llm = ChatOpenAI(
    model="gpt-5.2",
    api_key=os.getenv("OPENAI_API_KEY"),
    temperature=0.7,
    max_tokens=20
    
)

response =llm.invoke("Write a short poem about dog")
print(response.content)
