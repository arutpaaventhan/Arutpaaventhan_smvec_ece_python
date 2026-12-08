n = int(input("Enter the number:"))
largest = int(input("Enter the number:"))
second = None
for i in range(n-1):
    num = int(input("Enter the number:"))
    if num>largest:
        second = largest
        largest = num
    elif num<largest:
        if second is None or num>second:
            second = num
if second is None:
    print("The second largest distinct number")
else:
    print(second)
