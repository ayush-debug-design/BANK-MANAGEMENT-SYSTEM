import json
import random
import string
from pathlib import Path



class Bank:
    database = 'data.json'
    data = []
    # print(type(data))

    try:
        if Path(database).exists():
            with open(database) as fs:
                data = json.loads(fs.read())
        else:
            print("no such file exists")
    except Exception as err:
        print(f"exception occured as {err}")

    @classmethod
    def __update(cls):
        with open(cls.database, 'w') as fs:
            fs.write(json.dumps(Bank.data))

    @classmethod
    def __accountgenerate(cls):
        alpha = random.choices(string.ascii_letters, k = 3)
        num = random.choices(string.digits, k = 3)
        spchar = random.choices("!@#$_", k = 1)
        id = alpha + num + spchar
        random.shuffle(id)
        return "".join(id)


    def createaccount(self):
        info = {
            "name": input("tell your name: "),
            "age": int(input("tell your age: ")),
            "email": input("tell your email: "),
            "pin": int(input("tell your 4 digit pin: ")),
            "AccountNo": Bank.__accountgenerate(),
            "balance": 0
        }
        if info['age'] < 18 or len(str(info['pin'])) != 4:
            print("sorry you cannot create your account")
        else:
            print("account has been created successfully")
            for i in info:
                print(F"{i} : {info[i]}")
            print("please note down your account numner")

            Bank.data.append(info)
            # print(type(Bank.data))


            Bank.__update()

    def depositmoney(self):
        accnumber = input("please tell your account number: ")
        pin = int(input("tell your pin: "))

        userdata = [i for i in Bank.data if i['AccountNo'] == accnumber and i['pin'] == pin]

        if userdata == False:
            print("sorry no data found")
        else:
            amount = int(input("how much you want to deposit: "))
            if amount > 10000 or amount < 0:
                print("sorry the amount is too much you can deposit below 10000 and above 0")
            else:
                userdata[0]["balance"]  += amount
                Bank.__update()
                print("money deposited successfully")


    def withdrawmoney(self):
            accnumber = input("please tell your account number: ")
            pin = int(input("tell your pin: "))
    
            userdata = [i for i in Bank.data if i['AccountNo'] == accnumber and i['pin'] == pin]
    
            if userdata == False:
                print("sorry no data found")
            else:
                amount = int(input("how much you want to withdraw: "))
                if user.data[0]['balance'] < amount:
                    print("sorry you don't have that much money in your account")
                else:
                    userdata[0]["'balance"]  -= amount
                    Bank.__update()
                    print("money withdrew successfully")

    def showdetails():
        accnumber = input("enter your account number: ")
        pin = int(input("enter your account pin: "))

        userdata = [i for i in Bank.data if i['AccountNo'] == accnumber and i['pin'] == pin]

        if userdata == False:
            print("no such account exists")
        else:
            print("this is your account deatls\n")
            for i in userdata[0]:
                print(f"{i} : {userdata[0][i]}")

    def updatedetails(self):
        accnumber = input("enter your account number: ")
        pin = int(input("enter your account pin: "))

        userdata = [i for i in Bank.data if i['AccountNo'] == accnumber and i['pin'] == pin]

        if userdata == False:
            print("no such user exists")
        else:
            print("you cannot change the age, AccountNo, and Balance")
            print("fill the details for change or leave it empty for no chnage")

            newdata = {
                "name": input("please tell new name or press enter: "),
                "email": input("please tell your new email or press enter to skip: : "),
                "pin": input("enter new pin or press enter to skip: ")
            }

            if newdata["name"] == "":
                newdata["name"] == userdata[0]['name']
            if newdata["email"] == "":
                newdata["email"] == userdata[0]['email']
            if newdata["pin"] == "":
                newdata["pin"] == userdata[0]['pin']

                newdata['age'] = userdata[0]['age']

                newdata['AccountNo'] = userdata[0]['AccountNo']
                newdata['balance'] = userdata[0]['balance']

                if type(newdata['pin'])  == str:
                    newdata['pin'] = int(newdata['pin'])

                for i in newdata:
                    if newdata[i] == userdata[0][i]:
                        continue
                    else:
                        userdata[0][i] = newdata[i]

                Bank.__update()
                print("details updated successfully")

    def delete(self):
        accnumber = input("enter your account number: ")
        pin = int(input("enter your account pin: "))

        userdata = [i for i in Bank.data if i['AccountNo'] == accnumber and i['pin'] == pin]

        if userdata == False:
            print("no such data exists")
        else:
            check = input("press Y if you actually want to delete your account else press N")
            if check == "N" or "n":
                print("bypassed")
            else:
                index = Bank.data.index(userdata[0])
                Bank.data.pop(index)
                print("account deleted successfully")
                Bank.__update()



user = Bank()
print("press 1 for creating an account")
print("press 2 for depositing money in the bank")
print("press 3 for withdrawing the money")
print("press 4 for details")
print("press 5 for updating the details")
print("press 6 for deleting your account")

check = int(input("enter your rseponse: "))

if check == 1:
    user.createaccount()

if check == 2:
    user.depositmoney()

if check == 3:
    user.withdrawmoney()

if check == 4:
    user.showdetails()

if check == 5:
    user.updatedetails()

if check == 6:
    user.delete()