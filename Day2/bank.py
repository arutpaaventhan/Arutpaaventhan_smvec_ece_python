balance = 1000
deposit = int(input("Enter the amount:"))
a = balance+deposit
print("Total Balance:",a)
withdraw = int(input("Enter the withdraw amount:"))
b = a-withdraw
print("Total Balance:",b)
multi = int(input("Enter the multiplication:"))
c = b*multi
print("After the increment:",c)
separ = int(input("Enter the bank to separate the amount:"))
d = c//separ
print("After the amount separtion:",d)


