import csv


class Register:

    def __init__(self, name, mobileNo, mail, password):
        self.__name = name
        self.__mobileNo = mobileNo
        self.__mail = mail
        self.__password = password

        self.__save_data()
        print("\nRegistered Successfully")

    def match_pass(self, password):
        return self.__password == password

    def match_name(self, name):
        return self.__name == name

    def match_mail(self, mail):
        return self.__mail == mail

    def get_details(self):
        print(
            self.__name,
            self.__mobileNo,
            self.__mail,
            self.__password,
        )

    def __save_data(self):
        with open("user.csv", "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([
                self.__name,
                self.__mobileNo,
                self.__mail,
                self.__password,
            ])


class Login:

    def __init__(self):
        pass

    def checkUser(self, mail, password):

        with open("user.csv", "r", newline="") as file:
            reader = csv.reader(file)

            for row in reader:
                if (
                    len(row) >= 4
                    and row[2] == mail
                    and row[3] == password
                ):
                    print(f"\n{row[0]} is successfully logged in >>")
                    return True

        return False