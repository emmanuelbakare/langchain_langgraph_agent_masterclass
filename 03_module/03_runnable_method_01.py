from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser, JsonOutputParser
from dotenv import load_dotenv
load_dotenv()

llm = ChatOpenAI(model="gpt-6-luna")

prompt_template = PromptTemplate.from_template("Explain {topic} in 3 sentences")
prompt = prompt_template.invoke({"topic":"Langchain in Python"})
print(prompt)

parser = StrOutputParser()

# chain = prompt_template | llm | parser 

# response = chain.invoke({"topic":"Super Intelligence"})
# print(type(response))
print("*"*70)

response = llm.invoke(prompt)
print(response)
print("*"*70)
content = parser.invoke(response)
print(content)