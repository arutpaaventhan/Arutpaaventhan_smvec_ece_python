matrix = [
    [3, 1, 4],
    [6, 5, 2],
    [8, 7, 9]
]
found = False
for i in range(len(matrix)):
    row_min = min(matrix[i])
    col_index = matrix[i].index(row_min)
    is_saddle = True
    for j in range(len(matrix)):
        if matrix[j][col_index] > row_min:
            is_saddle = False
            break
    if is_saddle:
        print("Saddle Point:", row_min)
        found = True
        break
if not found:
    print("No Saddle Point Exists")
