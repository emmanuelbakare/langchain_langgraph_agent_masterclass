
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser, JsonOutputParser
from dotenv import load_dotenv
load_dotenv()

llm = ChatOpenAI(model="gpt-6-luna")

prompt_template = PromptTemplate.from_template("Explain Python {topic} in detail")
parser = StrOutputParser()
chain= prompt_template | llm | parser 

#INVOKE
# execute one input at a time synchronously
# content = chain.invoke({"topic":"Dictionary"})
# #
# print(content)


#BATCH
# Execute multiple inputs
# contents = chain.batch([
#     {"topic":"Dictionary"},
#     {"topic":"Langchain"},
#     {"topic":"Tuple"}
# ])

# for content in contents:
#     print(content)
#     print("*"*70)

#STREAM
# Iterate over available output chunks
for chunk in chain.stream({"topic":"Dictionary"}):
    print(chunk, end="", flush=True)

