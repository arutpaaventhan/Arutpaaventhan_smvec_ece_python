a = [70,85,65,45]
'''
for i in range(len(a)):
    if a[i]<50:
        a[i]=50
print(a)
'''
b = a
b[0] = 90
print(a)
print(b)
