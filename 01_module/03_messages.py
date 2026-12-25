from langchain_openai import ChatOpenAI
from dotenv import load_dotenv 
from langchain_core.messages import SystemMessage, HumanMessage  

load_dotenv()
llm = ChatOpenAI(model="gpt-5.2") 

system_message1 = SystemMessage(content= (
    "You are a professional customer support assistant. "
    "respond politely and provide practical solutions."
   )    
 )

system_message2 = SystemMessage(content= (
    "You are an experience python instructor. "
    "Explain Programming concepts in simple language."
    "Always provide a short python example"
)
                                ) 

human_message= HumanMessage(content="What is Object Oriented Programming?") 

response = llm.invoke([system_message2, human_message])
# response = llm.invoke("What is Object Oriented Programming?")
print("*"*50)
print(type(response))
print("*"*50)


print(response.content)





 
 