def square_list(x, l=[]):
    for i in range(x):
        l.append(i * i)
    print(l)

square_list(3, [3, 2, 1])