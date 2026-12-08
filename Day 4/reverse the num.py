a = int(input("Enter the number:"))
org=a
reverse =0
while a>0:
    digit = a%10
    reverse = reverse*10+digit
    a//=10
print(reverse)
if(org==reverse):
    print("palindrome")
else:
    print("Not Palindrome")
