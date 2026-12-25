from langchain_core.prompts import ChatPromptTemplate, HumanMessagePromptTemplate
from langchain_deepseek import ChatDeepSeek
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from dotenv import load_dotenv

load_dotenv()

llm =ChatDeepSeek(model="deepseek-flash")

# CREATE TEMPLATE USING TUPLE
# template = ChatPromptTemplate([
#     ("system","You are a sentiment Analyser. Analyse this sentiment as Positive, Negative or Neutral"),

#     ("human","The fruit is good"),
#     ("ai","--Positive--"),

#     ("human","I want to know how much it cost"),
#     ("ai","--Neutral--"),

#     ("human","You look happy today"),
#     ("ai","--Positive--"),

#     ("human", "{question}") 
# ])



# CREATE TEMPLATE USING MESSAGES
# template = ChatPromptTemplate([
#     SystemMessage(content="You are a sentiment Analyser. Analyse this sentiment as Positive, Negative or Neutral"),

#     HumanMessage(content="The fruit is good"), 
#     AIMessage(content="--Positive--"),

#     HumanMessage(content="I want to know how much it cost"),
#     AIMessage(content="--Neutral--"),

#     HumanMessage(content="You look happy today"),
#     AIMessage(content="--Positive--"),

#     HumanMessagePromptTemplate.from_template("{question}")
# ])

# CREATE TEMPLATE USING DICTIONARY
# template = ChatPromptTemplate([
#     {
#         "role":"system",
#         "content":"You are a sentiment Analyser. Analyse this sentiment as Positive, Negative or Neutral"
#     },
    
#     {
#         "role":"user",
#         "content":"The fruit is good"
#     },
#     {
#         "role":"assistant",
#         "content":"--Positive--"
#     },

#     {
#         "role":"user",
#         "content": "{question}"
#     }
# ])

#ENTER AN ORDINARY TEXT AND ITS CONVERTED TO  HUMANMESSAGE.
# template = ChatPromptTemplate([
#     SystemMessage("You are a python programmer"),
#     "What is a {question}"
# ])


# USE CHATMESSAGEPROMPTTEMPLATE TO ENTER ONLY ONE MESSAGE
# template = HumanMessagePromptTemplate.from_template(
#     "explain {question}",
#     role="user"
# )

# prompt_messages = template.format_messages(question="I had a terrifying dream")
# prompt_messages = template.format_messages(question="Python Dictionary")
topic = input("Topic: ")
prompt_messages = [
    SystemMessage(content="You are a Python Instructor"),
    HumanMessage(content=f"Give me two sentence summary on {topic}")
]

for message in prompt_messages:
    print(f"{message.type}: {message.content}")

response = llm.invoke(prompt_messages)
print("ai: ",response.content)


