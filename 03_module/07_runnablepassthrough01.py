from langchain_core.runnables import RunnablePassthrough, RunnableLambda

# passthrough  =RunnablePassthrough()

# num = passthrough.invoke(10)
# str = passthrough.invoke("Welcome")
# diction = passthrough.invoke({"name":"Desktop Computer"})

# print(f"{num} is {type(num)}")
# print(f"{str} is {type(str)}")
# print(f"{diction} is {type(diction)}")

#Preserver Original Input

chain = {
    "original": RunnablePassthrough(),
    "uppercase": RunnableLambda( lambda x: x.upper()),
    "length" : RunnableLambda(lambda x: len(x))
} | RunnablePassthrough()

result = chain.invoke("Welcome to Langchain")

print(result)