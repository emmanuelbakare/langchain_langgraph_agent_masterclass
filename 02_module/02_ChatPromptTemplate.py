from langchain_core.prompts import ChatPromptTemplate, SystemMessagePromptTemplate, HumanMessagePromptTemplate
from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from dotenv import load_dotenv

load_dotenv()

llm = ChatOpenAI(model="gpt-6-luna")

# prompt_template = ChatPromptTemplate([
#     ("system", "You are a professional Python instructor."),
#     ("human","Explain {topic}."), 
# ])

system_msg = SystemMessagePromptTemplate.from_template("You are a {role} Explain concepts to a {audience}")
human_msg = HumanMessagePromptTemplate.from_template("Explain {topic} using {examples} practical exmaples")
# system_msg = SystemMessage(content="You are a {role} Explain concepts to a {audience}")
# human_msg = HumanMessage(content = "Explain {topic} using {examples} practical examples")

prompt_template = ChatPromptTemplate([
    system_msg,
    human_msg
])
# prompt_template = ChatPromptTemplate.from_messages([
#     ("system",
#      "You are a {role}"
#      " Explain concepts to a {audience}"),
#      ("human","Explain {topic} using {examples} practical exmaples")
# ])


# prompt = prompt_template.invoke({"topic":"Langchain"})
# prompt = prompt_template.invoke({
#     "role": "Python Instructor",
#     "audience": "beginner",
#     "topic": "Object Oriented Programming",
#     "examples": 3
# })

prompt = prompt_template.format(
    role= "Python Instructor",
    audience = "beginner",
    topic = "Object Oriented Programming",
    examples = 3
)

# prompt = prompt_template.format_messages(
#     role= "Python Instructor",
#     audience = "beginner",
#     topic = "Object Oriented Programming",
#     examples = 3
# )



# print(prompt.to_string())
print(prompt)

# for message in prompt:
#     print(type(message).__name__)
#     print(message.content)

print(type(prompt).__name__)
# print("*"*70)

# result = llm.invoke(prompt)
# print(result.content) 