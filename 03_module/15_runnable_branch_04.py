"""
An intelligent customer support routing system that uses an LLM to classify user enquiries into Technical, Billing, or General categories.
It automatically routes each enquiry to the appropriate support chain to generate a relevant response.
"""
from langchain_deepseek import ChatDeepSeek
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser, JsonOutputParser, BaseOutputParser
from langchain_core.runnables import RunnableBranch, RunnablePassthrough
from dotenv import load_dotenv

load_dotenv()

llm = ChatDeepSeek(model="deepseek-flash")
# parser = StrOutputParser()

def create_chain(template:str,  parser:BaseOutputParser =StrOutputParser ):
    return PromptTemplate.from_template(template) | llm | parser()


#Technical Chain -Runnable
technical_chain  =  create_chain("You are a technical support specialist"
                                " Provide Support for this feedback:"
                                " Add a Heading of the Support department as specified in the classifier "
                                "and at the end sign off from the department"
                                " Specify the type of support  based on the classification:\n{question}")
#Billing Chain - Runnable
billing_chain = create_chain("You are a billing support specialist"
                                " Provide Support for this feedback:"
                                " Add a Heading of the Support department as specified in the classifier "
                                "and at the end sign off from the department"
                                " Specify the type of support  based on the classification:\n{question}")
#General Support Chain - Runnable
general_chain = create_chain("You are a general support specialist"
                                " Provide Support for this feedback."
                                " Add a Heading of the Support department as specified in the classifier "
                                "and at the end sign off from the department"
                                " Specify the type of support  based on the classification:\n{question}")

# Classifer - reads the message and classifier it to a support chain.
classifier= create_chain("Anaylse this question and classifier it as either technical, billing or general. "
                          "Respon in Json format using 'classifier' as the key "
                           "The value must be exactly one of: technical, billing, general. \n\n{question}", JsonOutputParser)
#{"classifier":"techincal"}
all_chain = RunnablePassthrough.assign(
    classifier = classifier

) | RunnableBranch(
    (   
        lambda message: message['classifier'] == "billing",
        billing_chain
    ),
    (
        lambda message: message['classifier'] =="technical",
        technical_chain
    ),
    general_chain
)

user_input = input("Ask Question: ")
message= {"question": user_input}

response = all_chain.invoke(message)

print(response)
 
