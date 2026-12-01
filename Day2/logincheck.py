username ="lived"
password = "devil@123"
enter_use = input("Enter username:")
enter_pass = input("Enter password:")
a = enter_use==username
b = enter_pass==password
login = a and b
print("username correct:",a)
print("password correct:",b)
print("loogin successful:",login)
