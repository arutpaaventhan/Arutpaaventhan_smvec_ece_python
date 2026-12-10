a = [
    [1, 2, 3],
    [4, 5, 6]
]
rows = len(a)
cols = len(a[0])
trans = []
for j in range(cols):
    row = []
    for i in range(rows):
        row.append(a[i][j])
    trans.append(row)
print(trans)
