a = input("Enter a number:").split()
target = int(input())
index = 0
for i in a:
    if int(i)==target:
        print("Target Found")
        break
    
    else:
        print("Target not found")
    index+=1
