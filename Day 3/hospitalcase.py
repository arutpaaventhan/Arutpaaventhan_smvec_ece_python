a = input("Enter the reason:").lower()
match a:
    case "critical":
        print("emergency ward")
    case "high pricing":
        print("VIP ward")
    case "normal":
        print("Regular ward")
    case "general":
        print("low price ward")
    case _:
        print("Enter correct category")
