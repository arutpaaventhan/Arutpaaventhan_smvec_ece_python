a = input()
w = a.split()
result = ""
for word in w:
    result+=word[0].upper()+"."
print(result[:-1])
