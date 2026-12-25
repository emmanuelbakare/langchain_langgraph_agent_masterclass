from langchain_core.runnables import (RunnableLambda, RunnableParallel)

square = RunnableLambda( lambda x: x** 2)
cube = RunnableLambda( lambda x: x ** 3)
double = RunnableLambda( lambda x: x * 2)

chain = RunnableParallel(
   square = square,
    cube = cube,
    double = double
)

result = chain.invoke(10)
print(result)