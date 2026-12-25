from langchain_core.prompts import PromptTemplate

prompt_template = PromptTemplate(
    template= "Explain {topic} in simple terms. Tone:{tone}",
    input_variables=["topic", "tone" ], 
    name="topic_explainer",
    # partial_variables={"tone":"funny"} 
)  
# prompt_template2 = PromptTemplate.from_template("Explain {topic} in simple terms.")

# prompt = prompt_template.forma t(topic="Quantum Computing")
# prompt = prompt_template.format_prompt(topic="Quantum Computing")
prompt_ = prompt_template.partial(tone="funny")
prompt = prompt_.invoke({"topic": "Quantum Computing"})

print(prompt)
print(type(prompt).__name__)
print(prompt.text)

print(prompt_template.input_variables) 
print(prompt_template.template) 
print(prompt_template.name)   