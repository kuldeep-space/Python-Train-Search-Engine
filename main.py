from login import Login
from login import Register
from Railways import Railways

print("""
=========================

   Welcome To Railways

=========================
""")

isLogedIn = False


while True:
    choice = int(input("""
Choose a option :)
      
1) Login Existing User
2) Register New User
3) Exit

Choice: """))

    if choice == 1:
        mail = input("\n\nEnter your Email: ")

        if "@" and '.' not in mail:
            print("\nEnter vaild Mail")
            continue

        password = input("Enter your Password: ")
        user = Login()

        if user.checkUser(mail, password):
            isLogedIn = True
            break
        else:
            print("\nUser Not Found !")
            break

    elif choice == 2:
        name = input("\n\nEnter your Full Name: ")
        mobileNo = input("Enter your mobile No: ")
        mail = input("Enter your mail: ")

        if "@" and '.' not in mail:
            print("\nEnter vaild Mail")
            continue

        password = input("Enter your Password: ")
        confmPass = input("Confirm your password: ")

        if password != confmPass:
            print("Password Didn't match")
            continue
        else:
            User = Register(name, mobileNo, mail, password)
            isLogedIn = True
            break

    else:
        print("\nThanks For Using Our Service\n\n")
        break

print("\n\n")

if isLogedIn:

    Rail = Railways()

    while True:
        choice = int(input("""
Choose a option :)
      
1. Search Train by Number
2. Search Trains Between Stations
3. Check PNR Status
4. View Train Route
5. Exit

Choice: """))

        if choice == 1:
            num = int(input("\nEnter your train no: "))
            Rail.Search(num)

        elif choice == 2:
            froms = input("\nEnter your boarding station code in capital: ")
            to = input("\nEnter your destination station code in capital: ")
            Rail.Search_Between_Stations(froms, to)

        elif choice == 3:
            Rail.Pnr()

        elif choice == 4:
            num = int(input("\nEnter your train no: "))
            Rail.Train_Route(num)

        else:
            print("\nThanks For Using Our Service\n\n")
            break
