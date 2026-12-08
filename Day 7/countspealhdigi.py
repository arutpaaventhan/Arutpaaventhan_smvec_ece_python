w = input()
a = 0
d = 0
s = 0
sp = 0
for ch in w:
    if ch.isalpha():
        a+=1
    elif ch.isdigit():
        d+=1
    elif ch.isspace():
        sp+=1
    else:
        s+=1
print("Character :{}\nDigits :{}\nSpecial Character :{}\nSpace :{}".format(a,d,s,sp))

