import getpass

isLogin = True
loginattempt = 0

u = "arvino"
p = "pinoy"


while isLogin == True:
    username = input("Please enter your username: ")
    password = getpass.getpass("Please enter your password: ")

    if username == u and password == p:
        print("--- Login attempt successfuly ---")
        print("Total Login Attempts:", loginattempt)
        isLogin = True

    else:
        print("Incorrect Username and Password")
        loginattempt += 1
        isLogin = False
