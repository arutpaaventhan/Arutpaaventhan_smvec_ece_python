n = list(input())
dup  =[]
for i in n:
    if i not in dup:
        dup.append(i)
print(dup)
