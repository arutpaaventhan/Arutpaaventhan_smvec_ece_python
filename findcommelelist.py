a = [10, 20, 30, 40, 50]
b = [20, 30, 50, 60]
c = [5, 20, 30, 50]
d = []
for i in a:
    if i in b and i in c and i not in d:
        d.append(i)
print(d)
