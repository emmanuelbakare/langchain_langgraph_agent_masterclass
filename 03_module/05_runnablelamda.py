from langchain_core.runnables import RunnableLambda

# def calculate_discount(data:dict)->float:
#     price = data['price']
#     discount = data['discount']

#     return price - (price *discount /100)

# calculator = RunnableLambda(calculate_discount)

calculator = RunnableLambda( lambda data: data['price'] - (data['price'] * data['discount'] / 100) )

# result = calculator.invoke({
#     "price": 100,
#     "discount": 5
# })

result = calculator.batch([
    {"price": 50000, "discount": 10},
    {"price": 80000, "discount": 20},
    {"price": 100000, "discount": 15}
])

print(result)
# result = calculate_discount({
#     "price": 100,
#     "discount": 15
# })

# print(result)