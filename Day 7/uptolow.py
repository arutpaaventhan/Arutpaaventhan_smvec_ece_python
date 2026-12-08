'''
a = input()
b = ""
for ch in a:
    if ch.islower():
        print(ch.upper(),end="")
    else:
        print(ch.lower(),end="")
'''
a = input()
result = ""
for ch in a:
    if 'a' <= ch <= 'z':
        result+= chr(ord(ch)-32)
    elif 'A' <= ch <='Z':
        result+= chr(ord(ch)+32)
    else:
        result+=ch
print(result)
