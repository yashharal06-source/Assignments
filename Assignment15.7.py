words = ["Apple", "Banana", "Mango", "Orange", "Grapes"]

result = list(filter(lambda s: len(s) > 5, words))

print(result)