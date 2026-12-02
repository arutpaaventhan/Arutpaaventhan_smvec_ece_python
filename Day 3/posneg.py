a = int(input("Enter a number:"))
if a>=0:
    print("The number is Positive")
    if a%2==0:
        print("The number is even")
        if a==0:
            print("The given number is zero")
        else:
            print("It is not zero")
    else:
        print("The given number is odd")
else:
    print("The is Negative")
