print("1.Excellent")
print("2.Very Good")
print("3.Good")
print("4.Average")
print("5.Poor")
a = int(input("Enter the option:"))
match a:
    case 1:
        print("Excellent")
    case 2:
        print("Very Good")
    case 3:
        print("Good")
    case 4:
        print("Average")
    case 5:
        print("Poor")
    case _:
        print("Choose the correct option")
