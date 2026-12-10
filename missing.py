a = [1, 2, 4, 6, 7, 10]
b = []
for i in range(1, 11):
    if i not in a:
        b.append(i)
print(b)
