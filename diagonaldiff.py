matrix = [
    [5, 3, 8],
    [1, 7, 4],
    [9, 2, 6]
]
n = len(matrix)
pri = 0
second = 0
for i in range(n):
    pri += matrix[i][i]
    second += matrix[i][n - 1 - i]
differ = abs(pri - second)
print("Primary:", pri)
print("Secondary:", second)
print("Difference:", differ)
