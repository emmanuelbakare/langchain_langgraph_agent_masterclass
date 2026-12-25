from langchain_deepseek import ChatDeepSeek
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser, JsonOutputParser, BaseOutputParser
from langchain_core.runnables import RunnableBranch, RunnablePassthrough
from config.models import get_model
from dotenv import load_dotenv

load_dotenv()

# llm = ChatDeepSeek(model="deepseek-flash")
llm = get_model("deepseek","deepseek-flash")
parser = StrOutputParser()


def create_chain(template:str, parser:BaseOutputParser = StrOutputParser):
    return  PromptTemplate.from_template(template) | llm | parser()

# def prompter(department):
#     return f"""
#     YOu are a {department} support specialist. Provide support for this feedback
#     Add a Heading of the ssupport department as specified in classifier category
#     and at the end sign off from the department. Specify the type of support based
#     on the classification. \n\n {question}
# """
def create_support_chain(department: str):

    template = """
    You are a {department} support specialist.

    Provide professional and helpful support for the following customer feedback.

    Instructions:
    1. Understand the customer's problem.
    2. Provide relevant assistance based on your department.
    3. Use a heading containing the department name.
    4. End your response with a sign-off from the department.

    Customer Feedback:
    {question}
    """
    print(f"Routing Support to {department} support department")
    
    return create_chain(template).partial(department=department)

#Technical Chain -Runnable
technical_chain = create_support_chain("technical")
# #Billing Chain - Runnable
billing_chain = create_support_chain("billing")
# #General Support Chain - Runnable
general_chain = create_support_chain("general")


# #Technical Chain -Runnable
# technical_chain = create_chain("You are a technical support specialist"
#                                 " Provide Support for this feedback:"
#                                 " Add a Heading of the Support department as specified in the classifier "
#                                 "and at the end sign off from the department"
#                                 " Specify the type of support  based on the classification:\n{question}")
# # #Billing Chain - Runnable
# billing_chain = create_chain("You are a billing support specialist"
#                                 " Provide Support for this feedback:"
#                                 " Add a Heading of the Support department as specified in the classifier "
#                                 "and at the end sign off from the department"
#                                 " Specify the type of support  based on the classification:\n{question}")
# # #General Support Chain - Runnable
# general_chain = create_chain("You are a general support specialist"
#                                 " Provide Support for this feedback."
#                                 " Add a Heading of the Support department as specified in the classifier "
#                                 "and at the end sign off from the department"
#                                 " Specify the type of support  based on the classification:\n{question}")


classifier = create_chain("Anaylse this question and classifier it as either technical, billing or general. "
                          "Respon in Json format using 'classifier' as the key "
                           "The value must be exactly one of: technical, billing, general. \n\n{question}", 
                           JsonOutputParser)


# result = classifier.invoke({
#     "question":"My mouse is active up and not working properly"
# })

# print(result)


all_chain = RunnablePassthrough.assign(
    classifier=classifier
) |  RunnableBranch(
        (
            lambda feedback: feedback['classifier']=="billing",
            billing_chain
        ),
        (
            lambda feedback: feedback['classifier']=="technical",
            technical_chain
        ),
        general_chain
    )
 
user_input = input("Enter Request: ")
result = all_chain.invoke({
    "question":user_input
})

print(result)


