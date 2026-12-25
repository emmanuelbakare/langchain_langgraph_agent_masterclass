from langchain_core.prompts import FewShotPromptTemplate, PromptTemplate
from langchain_openai import ChatOpenAI 
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv

load_dotenv()

llm = ChatOpenAI(model="gpt-6-luna")

examples = [
    {
        "text": "I love this product.",
        "label": "Positive"
    },
    {
        "text": "This service is terrible.",
        "label": "Negative"
    },
    {
        "text": "The meeting starts at 10 AM.",
        "label": "Neutral"
    }
]


# CREATE EXAMPLE PROMPT - The example prompt determines how each dictionary will be formatted.
example_prompt = PromptTemplate.from_template("Input: {text}\nOutput: {label}")

prompt_template = FewShotPromptTemplate( 
    examples= examples,
    example_prompt = example_prompt,
    prefix= """
Classify the sentiment of the statement as
Positive, Negative or Neutral.
Return only the classification.
""",
    suffix="Input: {text}\nOutput:",
    input_variables = ["text"],
    example_separator = "\n\n"
  
 )

# prompt = prompt_template.format(text="This bread taste bad")
# print(prompt)
# response = llm.invoke(prompt)
chain = prompt_template | llm | StrOutputParser() 

response = chain.invoke({"text":"This bread taste bad"})
print(response)
