a = [10, 20, 30, 40, 50]
b = [1, 2, 3, 4, 5]
res = []

for x, y in zip(a, b):
    res.append(x - y)

print(res)