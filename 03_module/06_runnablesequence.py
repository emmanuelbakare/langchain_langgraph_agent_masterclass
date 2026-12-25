from langchain_core.runnables import RunnableLambda, RunnableSequence

add = RunnableLambda(lambda x: x + 5)
multiply = RunnableLambda(lambda x: x * 2)
substract = RunnableLambda(lambda x: x -3)

# chain  = RunnableSequence( add, multiply, substract)
chain = add | multiply | substract

result  = chain.invoke(10)

print(result)