from config.models import get_model, llm_result

llm = get_model("openai","gpt-5.2")


prompt="give me a one parapgraph statement on super intelligence"

result  = llm_result(
    llm,
    prompt
)
print(result)