from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser, JsonOutputParser
from dotenv import load_dotenv
load_dotenv()

llm = ChatOpenAI(model="gpt-6-luna")
prompt_template = PromptTemplate.from_template("""
Provide information about a random student.

Return the following fields:
- name
- age
- course

{instruction}
 
""")

parser = JsonOutputParser()
# parser = StrOutputParser()

chain = prompt_template | llm | parser 

response = chain.invoke({"instruction":parser.get_format_instructions()})
print(response)
print(type(response))


#USING StrOutputParser
# ========================

# prompt_template = PromptTemplate.from_template("Explain {topic} in 3 sentences")

# parser = StrOutputParser()

# chain = prompt_template | llm | parser 

# response = chain.invoke({"topic":"Super Intelligence"})
# print(response)
# print(type(response))