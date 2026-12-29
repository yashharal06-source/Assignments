from functools import reduce

numbers = [10, 20, 5, 30, 15]

result = reduce(lambda a, b: a if a < b else b, numbers)

print(result)