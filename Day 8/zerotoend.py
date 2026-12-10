a = [0, 5, 0, 3, 8, 0, 2, 9]
b = []
for num in a:
    if num != 0:
        b.append(num)
for num in a:
    if num == 0:
        b.append(num)
print(b)
