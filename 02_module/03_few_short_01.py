from langchain_core.prompts import ChatPromptTemplate 
from langchain_openai import ChatOpenAI 
from dotenv import load_dotenv

load_dotenv()

llm = ChatOpenAI(model="gpt-6-luna") 

prompt_template = ChatPromptTemplate.from_messages([
    ("system",
     "You are a sentiment analysis assistant. "
    "Classify each statement as Positive, Negative, "
    "or Neutral. Return only the classification."),

    ("human","I love this product."),
    ("ai","Postive"),

    ("human","This service is terrible."),
    ("ai","Negative"),

    ("human","The meeting starts at 10 AM."),
    ("ai","Neutral"),

    ("human","{text}")
])

prompt = prompt_template.format(text="The instructor explained everything beautifully.")


 

response = llm.invoke(prompt)

print(prompt)
print(response.content)