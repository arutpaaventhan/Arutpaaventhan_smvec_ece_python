a = input("Enter the Role:").lower()
match a:
    case "home":
        print("Home Page")
    case "reels":
        print("Reels Page")
    case "message":
        print("Message Page")
    case "search":
        print("Search Page")
    case "profile":
        print("profile Page")
    case _:
        print("Display not found")
