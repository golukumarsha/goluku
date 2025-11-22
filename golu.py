# Bank management project

import json
import random
import string
from pathlib import Path


class Bank:
    database = 'data.json'
    data = []

    try:

        if Path(database).exists():

            with open(database) as fs:
                data = json.loads(fs.read())

        else:
            print("no such file exist")

    except Exception as err:
        print(f"an exception occured as {err}")

    @classmethod
    def __update(cls):
        with open(Bank.database, 'w') as fs:
            fs.write(json.dumps(Bank.data))

    @classmethod
    def __accountgenerate(cls):
        alpha = random.choices(string.ascii_letters, k=3)
        num = random.choices(string.digits, k=3)
        spchar = random.choices("!@#$%^&*", k=1)
        id = alpha + num + spchar
        random.shuffle(id)
        return "".join(id)

    def Createaccount(self):
        info = {
            "name": input("Enter your name: "),
            "age": int(input("Enter your age: ")),
            "email": input("Enter your email: "),
            "pin": int(input("Enter your 4 number pin: ")),
            "accountNo": Bank.__accountgenerate(),
            "balance": 0
        }
        if info['age'] < 18 or len(str(info['pin'])) != 4:
            print("sorry you cannot create your account")
        else:
            print("account has been created successfully")
            for i in info:
                print(f"{i} : {info[i]}")
            print("please note down your account number")
            Bank.data.append(info)
            Bank.__update()

    def depositmoney(self):
        accnumber = input("Please tell your account number ")
        pin = int(input("please tell your pin aswell "))

        userdata = [i for i in Bank.data if i['accountNo']
                    == accnumber and i['pin'] == pin]

        if userdata == False:
            print("sorry no data found")
        else:
            amount = int(input("How much amount you want to deposit:  "))
            if amount > 100000 or amount < 0:
                print(
                    "sorry the amount is too much you can deposit below 100000 and above 0")
            else:
                userdata[0]['balance'] += amount
                Bank.__update()
                print("your amount deposite successfully")

    def withdrawmoney(self):
        accnumber = input("Please tell your account number ")
        pin = int(input("please tell your pin aswell "))

        userdata = [i for i in Bank.data if i['accountNo']
                    == accnumber and i['pin'] == pin]

        if userdata == False:
            print("sorry no data found")
        else:
            amount = int(input("How much amount you want to withdrow:  "))
            if userdata[0]['balance'] < amount:
                print("sorry you dont have that much money")

            else:
                print(userdata)
                userdata[0]['balance'] -= amount
                Bank.__update()
                print("your amount withdrow successfully")

    def showdetails(self):
        accnumber = input("Please tell your account number ")
        pin = int(input("please tell your pin aswell "))

        userdata = [i for i in Bank.data if i['accountNo']
                    == accnumber and i['pin'] == pin]
        print("Your information are \n\n\n")
        for i in userdata[0]:
            print(f"{i} : {userdata[0][i]}")


user = Bank()

print("press 1 for creating an account")
print("press 2 for Depositing the money in the bank")
print("press 3 for withdrawing the money")
print("press 4 for details")
print("press 5 for updating the details")
print("press 6 for deleting your account")


choice = int(input("Enter your response : "))

if choice == 1:
    user.Createaccount()


if choice == 2:
    user.depositmoney()

if choice == 3:
    user.withdrawmoney()

if choice == 4:
    user.showdetails()

