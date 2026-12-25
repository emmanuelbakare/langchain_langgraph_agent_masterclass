# from langchain_openai import ChatOpenAI
# from langchain_deepseek import ChatDeepSeek
# from langchain_google_genai import ChatGoogleGenerativeAI
# from langchain_anthropic import ChatAnthropic
from langchain_ollama import ChatOllama
from dotenv import load_dotenv

load_dotenv()


# llm = ChatOpenAI(model="gpt-6-luna")
# llm = ChatDeepSeek(model="deepseek-flash")
# llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")
# llm = ChatAnthropic(model="claude-haiku-4-5-20251001")
llm = ChatOllama(model="llama3:8b-instruct-q6_K")
# llm = ChatOllama(model="mixtral:latest")

response = llm.invoke("Write a short poem about cats")

print(response.text)
