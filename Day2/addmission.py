a = int(input("Enter the percentage:"))
b = int(input("Enter the medal:"))
c = a>=80
d = b>=3
addmission = c or d
print("Student percentage:",c)
print("Student medal:",d)
print("Student addmission:",addmission)
print("Student not addmission:",not addmission)
