numbers = list(map(int,input().split()))

positive = []
negative = []
zero = []

for i in numbers:
    if i > 0:
        positive.append(i)
    elif i < 0:
        negative.append(i)
    else:
        zero.append(i)

print("Positive:", positive)
print("Negative:", negative)
print("Zero:", zero)
