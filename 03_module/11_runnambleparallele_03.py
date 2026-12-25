
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough
from dotenv import load_dotenv

load_dotenv()

llm = ChatOpenAI( model="gpt-5.2", temperature=0)

parser = StrOutputParser()

def  create_chain(template:str):
    return (
    ChatPromptTemplate.from_template(template) | llm | parser
)

#article draft

draft_article = create_chain("Write a professional 200-word article about {topic}.")

# Grammar reviewer
grammer_reviewer = create_chain (
    "Review the grammar, spelling and clarity of this article.\n"
    "{draft}"
)
# Technical reviewer
technical_reviewer = create_chain (
    "Review this article for technical accuracy.\n"
    "Identify errors and unsupported claims.\n"
    "{draft}"
)
# SEO reviewer
seo_reviewer = create_chain(
     "Review this article for SEO improvements.\n"
    "{draft}"
)

# Final editor
editor = create_chain (
    """
You are a professional editor.

Revise the article using the following reviews.

Original article:
{draft}

Grammar review:
{grammar_review}

Technical review:
{technical_review}

SEO review:
{seo_review}

Return the improved article.
"""
)

#complete pipeline (runnables)

chain = RunnablePassthrough.assign(
    draft = draft_article
) | RunnablePassthrough.assign(
    grammar_review = grammer_reviewer,
    technical_review = technical_reviewer,
    seo_review = seo_reviewer
) | RunnablePassthrough.assign(
    final_article=editor
)
from pprint import pprint
result = chain.invoke({"topic":"Using Artificial Intelligence in Education"})
pprint(result)
