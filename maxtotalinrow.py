marks = [
    [70, 80, 90],
    [85, 75, 80],
    [90, 95, 85]
]
max_to = 0
row = 0
for i in range(len(marks)):
    total = sum(marks[i])
    if total>max_to:
        max_to= total
    row = row+1
print("Row:",row)
print("Total:",max_to)
