from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
load_dotenv()

llm = ChatOpenAI(model="gpt-5.5")

response = llm.invoke(
    "List three popular programming languages."
)

parser = StrOutputParser()

content = parser.invoke(response)
print(content)
print(type(content))