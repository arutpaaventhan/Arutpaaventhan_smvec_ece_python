n = int(input("Enter the year:"))
print(["not a leap year","leap year"][n%400==0 or n%4==0 and n%100!=0])
