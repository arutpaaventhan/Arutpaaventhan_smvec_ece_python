a = [10, 20, 30, 40, 50, 60, 70, 80]
b = []
for i in range(0, len(a), 3):
    b.append(a[i:i+3])
print(b)
