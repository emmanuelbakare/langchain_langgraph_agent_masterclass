from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import (
    RunnableParallel,
    RunnablePassthrough
)
from dotenv import load_dotenv
from pprint import pprint
load_dotenv()

llm = ChatOpenAI(model="gpt-6-luna")

parser = StrOutputParser()



# Summary chain
summary_chain = (
    ChatPromptTemplate.from_template(
        "Summarize this customer feedback in one sentence:\n"
        "{feedback}"
    ) | llm | parser
)
# Sentiment chain
sentiment_chain = (
    ChatPromptTemplate.from_template(
        "Classify this feedback as positive, negative or mixed.\n"
        "Return only the classification.\n"
        "{feedback}"
    ) | llm | parser 
)
# Complaint extraction chain
complaints_chain = (
    ChatPromptTemplate.from_template(
        "Extract the main complaints from this feedback:\n"
        "{feedback}"
    ) | llm | parser
)

# Recommendation chain
recommendation_chain = (
    ChatPromptTemplate.from_template(
        "Recommend practical improvements based on this feedback:\n"
        "{feedback}"
    ) | llm | parser
)

# Parallel execution
# analysis = RunnableParallel(
#     original = RunnablePassthrough(),
#     summary = summary_chain,
#     setiment = sentiment_chain,
#     complaints = complaints_chain,
#     recommendation = recommendation_chain
# )

analysis = {
    "original" : RunnablePassthrough(),
    "summary" : summary_chain,
    "sentiment" : sentiment_chain,
    "complaints" : complaints_chain,
    "recommendation" : recommendation_chain
} | RunnablePassthrough()

result = analysis.invoke({
    "feedback":"""
    The laptop is excellent and performs very well.
    However, delivery took two weeks and customer
    support did not respond to my complaints.
    """
})

pprint(result)

 