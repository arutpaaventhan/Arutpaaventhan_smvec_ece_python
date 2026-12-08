n = 6
'''

for i in range(1,n+1):
    for j in range(n-i):
        print("",end =" ")
    for j in range(i):
        print("*",end=" ")
    print()


for i in range(1,n+1):
    for j in range(n-i):
        print("*",end =" ")
    for j in range(i):
        print("*",end=" ")
    print()


for i in range(n):
    for j in range(n):
        if j>=i:
            print("*",end=" ")
        else:
            print("",end=" ")
    print()


for i in range(1,n+1):
    for j in range(n-i,-1):
        print("*",end =" ")
    for j in range(i):
        print(" ",end=" ")
    print()



for i in range(n):
    for j in range(n):
        if i == 0 or i==n-1 or j==0 or j == n - 1:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()


for i in range(n):
    for j in range(n):
        if i==0 or i==n//2 or j==0 or j==n-1:
            if (i==0 and j==0)or (i==0 and j==n-1):
                print(" ",end=" ")
                continue
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
'''

for i in range(1,n+1):
    for j in range(1,n+1):
        if i==1 or i==n//2 or j==1 or j==n or i==n:
            if (i==1 and j==n)or (i==n//2 and j==n)or (i==n and j==n):
                print(" ",end=" ")
                continue
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
