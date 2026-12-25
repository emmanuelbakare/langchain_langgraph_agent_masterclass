from langchain_core.runnables import RunnableBranch
from langchain_deepseek import ChatDeepSeek
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv

load_dotenv()

llm = ChatDeepSeek(model="deepseek-flash")

parser = StrOutputParser()


def create_chain(template:str):
    return  PromptTemplate.from_template(template) | llm | parser

#Technical Chain -Runnable
technical_chain = create_chain("You are a technical support specialist"
                                "Provide Support for this feedback:\n{question}")
#Billing Chain - Runnable
billing_chain = create_chain("You are a billing support specialist"
                                "Provide Support for this feedback:\n{question}")
#General Support Chain - Runnable
general_chain = create_chain("You are a general support specialist"
                                "Provide Support for this feedback:\n{question}")

branch = RunnableBranch(
    (
        lambda feedback: feedback['category']=="billing",
        billing_chain),
    (
        lambda feedback: feedback['category']=="technical",
        technical_chain
    ),
    general_chain
)

result = branch.invoke({
    "category":"technical",
    # "question":"How much does it cost to buy a subscription"
    "question":"My mouse is active up and not working properly"
})

print(result)


