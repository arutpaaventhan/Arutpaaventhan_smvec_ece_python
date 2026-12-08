a = input()
b = ""
for ch in a:
    if ch not in b:
        b+=ch
print(b)
