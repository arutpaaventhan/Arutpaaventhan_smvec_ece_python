a = "programming"
char = 'b'
first = a.find(char)
last = a.rfind(char)
if char == 1:
    print("character not found")
else:
    print("character first position:",first)
    print("character last position:",last)
