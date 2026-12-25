from langchain_core.runnables import (
    RunnablePassthrough,
    RunnableLambda
)
from pprint import pprint


data = {
    "product": "Desktop",
    "price":100,
    "discount": 10,
    "quantity": 2
}

# chain = {
#      "original": RunnablePassthrough(),
#      "discount": RunnableLambda( lambda data: data['price'] - (data['price'] * data['discount'] / 100) )
# } | RunnablePassthrough()

chain = RunnablePassthrough.assign(
    discount = RunnableLambda( lambda data: data['price'] - (data['price'] * data['discount'] / 100) ),
    uppercase = RunnableLambda(lambda data: data['product'].upper())
)

#subtotal
#discounted
#tax
#total

chain = RunnablePassthrough.assign(
    subtotal =RunnableLambda(lambda data: data['price'] * data['quantity'])
) | RunnablePassthrough.assign(
    discounted =RunnableLambda(lambda data: data['subtotal'] - (data['subtotal'] * data['discount'] / 100))
) | RunnablePassthrough.assign(
    tax =RunnableLambda(lambda data: data['discounted'] * 0.075)

) | RunnablePassthrough.assign(
    total =RunnableLambda(lambda  data: data['discounted'] + data['tax']),
    product_uppercase = RunnableLambda(lambda  data: data['product'].upper())
)

chain_final = chain.pick([
    "product",
    "subtotal"
])

result = chain_final.invoke(data)
pprint(result)