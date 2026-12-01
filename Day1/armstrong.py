num = int(input("Enter a number:"))
orig = num
digits = len(str(num))
total = 0
while num >0:
    digit = num %10
    total +=  digit**digits
    num //=10
if total == orig:
    print("Armstrong num")
else:
    print("not an armstrong num")
