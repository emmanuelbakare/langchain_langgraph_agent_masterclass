from langchain_core.prompts import PromptTemplate

template = PromptTemplate.from_template(
 """
 You are an expert {profession}. Explain {topic} to a {audience} in a simple way.
"""
)

# print(template.input_variables)

# formatted_prompt = template.format(
#  profession="Python Developer",
#  topic="Python Functions",
#  audience="Beginners"
# )

topics = ["Dictionary","Tuple","Functions","Lambda Expression"]

partial_template = template.partial(
    profession="Python Developer",
     audience="Beginners"
)

# print(partial_template.input_variables)
for topic in topics:
    prompt = partial_template.format(topic=topic)
    print(prompt)

