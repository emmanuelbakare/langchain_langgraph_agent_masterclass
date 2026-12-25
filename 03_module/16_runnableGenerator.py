# def generate_number():
#     yield 1
#     yield 2
#     yield 3
#     yield 4

# results = generate_number()

# for number in results:
#     print(number)

# import time
# def generate_word(sentence:str):
#     for word in sentence.split():
#         yield word

# message = """
# LangChain is an open-source framework for building applications powered by large language models (LLMs). It provides reusable abstractions and integrations for prompts, model calls, output parsing, memory, retrieval, tools, agents, and multi-step “chains.” It’s commonly used for RAG (retrieval-augmented generation), chatbots, document Q&A, and agentic workflows. Related tools include **LangGraph** for stateful/cyclic agent orchestration and **LangSmith** for tracing, evaluation, and observability. LangChain is not an LLM itself—it’s glue/orchestration around LLMs and external data/tools.

# """

# for chunk in generate_word(message):
#     print(chunk, end=" ", flush=True)
#     time.sleep(0.05)


from langchain_deepseek import ChatDeepSeek
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnableGenerator
from dotenv import load_dotenv

load_dotenv()

llm = ChatDeepSeek(model="deepseek-flash")

prompt_template = PromptTemplate.from_template("In a concise summary tell me about {topic}")

def stream_output(stream_message:str):
    for chunk in stream_message:
        yield chunk.content.upper()

stream_generate = RunnableGenerator(stream_output)

chain = llm | stream_generate

for chunk in chain.stream(
    prompt_template.format(topic="langchain")
):
    print(chunk, end="", flush=True)