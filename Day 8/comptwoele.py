a = [1, 2, 2, 3, 4]
b = [4, 3, 2, 1, 2]
same = True
for i in a:
    if a.count(i) != b.count(i):
        same = False
        break
print(same)
