numbers = [10, 15, 20, 30, 45, 50, 60]

result = list(filter(lambda n: n % 3 == 0 and n % 5 == 0, numbers))

print(result)