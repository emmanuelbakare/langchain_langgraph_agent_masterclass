from langchain_core.runnables import RunnableBranch

branch = RunnableBranch(
    (lambda x: x < 18, lambda x: "Younger"),
    (lambda x: 18 <= x <= 30, lambda x: "Youth"),
    (lambda x: 30 <= x < 60, lambda x: "Mature"),
    (lambda x: 60 <= x < 100, lambda x: "Senior"),
    lambda x: "Unknown"

)

print(branch.invoke(5))
print(branch.invoke(25))
print(branch.invoke(45))
print(branch.invoke(75))
print(branch.invoke(145))