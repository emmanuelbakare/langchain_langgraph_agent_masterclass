from langchain_core.prompts import ChatPromptTemplate
from langchain_core.messages import HumanMessage, AIMessage
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

llm = ChatOpenAI(model="gpt-6-luna")

prompt =ChatPromptTemplate.from_messages([
    ("system","You are a helpful AI asistant"),
])

while True:
    user_input = input("\nYou: ")

    if user_input.lower() in ["exit","quit","stop"]:
        print("Ending the chat...")
        break

    # Add user's message
    prompt.append(HumanMessage(content=user_input))


    # Generate response
    messages =prompt.invoke({})
    response = llm.invoke(messages)

    print(f"\nAI: {response.content}")

    # Add AI response to conversation history
    prompt.append(AIMessage(content=response.content))
