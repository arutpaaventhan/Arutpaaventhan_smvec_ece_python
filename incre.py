a = [1, 2, 3, 1, 2, 3, 4, 0, 5]
long = []
cur = [a[0]]
for i in range(1, len(a)):
    if a[i] > a[i - 1]:
        cur.append(a[i])
    else:
        if len(cur) > len(long):
            long = cur
        cur = [a[i]]
if len(cur) > len(long):
    long = cur
print(long)
