import json
import os
import random
from getpass import getpass

# Create files if they don't exist
if not os.path.exists("Users.json"):
    with open("Users.json", "w") as file:
        json.dump({}, file)

if not os.path.exists("history.json"):
    with open("history.json", "w") as file:
        json.dump({}, file)

# Load data
with open("Users.json", "r") as file:
    Users = json.load(file)

with open("history.json", "r") as file:
    hist = json.load(file)


def save_data():
    with open("Users.json", "w") as file:
        json.dump(Users, file, indent=4, ensure_ascii=False)

    with open("history.json", "w") as file:
        json.dump(hist, file, indent=4, ensure_ascii=False)


class Login:
    def __init__(self, name=""):
        self.name = name.upper()
        self.logged_in_name = None

    def Create(self):
        found = False

        if self.name in Users:
            print("Username Already Taken")
            found = True

        if not found:
            Pin = getpass("Enter Password: ")
            balance = int(input("Enter Balance: "))

            while True:
                Acc_No = random.randint(100000, 999999)
                exist = False

                for name in Users:
                    if Users[name]["Acc/No"] == Acc_No:
                        exist = True
                        break

                if not exist:
                    break

            Users[self.name] = {
                "PIN": Pin,
                "Acc/No": Acc_No,
                "Balance": balance
            }

            hist[self.name] = []

            print(f"Account Created Successfully!")
            print(f"Your Account Number is: {Acc_No}")

            save_data()

    def Sign_in(self):
        attempt = 0

        while attempt < 3:

            Pass = getpass("Enter Password: ")

            if self.name in Users:

                if Pass == str(Users[self.name]["PIN"]):
                    self.logged_in_name = self.name
                    print("__Unlocked__")
                    return True

                else:
                    print("Wrong Password")

            else:
                print("No Match Found")
                return

            attempt += 1
            print(f"Attempts Left: {3-attempt}")

        print("Too Many Attempts")
        return False
        
class Account:
    def __init__(self, acc):
        self.acc = acc

    def check(self):
        try:
            print(f"\nBalance: ₹{Users[self.acc]['Balance']}")

        except Exception as e:
            print("Error :", e)

        finally:
            save_data()

    def deposit(self):
        try:
            print(f"Logged in Account: {Users[self.acc]['Acc/No']}")

            amount = int(input("Enter Amount to Deposit: "))

            if amount > 0:
                Users[self.acc]["Balance"] += amount

                print(f"Amount Credited: ₹{amount}")
                print(f"New Balance: ₹{Users[self.acc]['Balance']}")

                work = "₹" + str(amount) + " is Deposited."
                History(self.acc, work).history()

            else:
                print("Enter a valid amount!")

        except Exception as e:
            print("Error :", e)

        finally:
            save_data()

    def withdraw(self):
        try:
            print(f"Logged in Account: {Users[self.acc]['Acc/No']}")

            amount = int(input("Enter Amount to Withdraw: "))

            if 0 < amount <= Users[self.acc]["Balance"]:

                Users[self.acc]["Balance"] -= amount

                print(f"Amount Debited: ₹{amount}")
                print(f"New Balance: ₹{Users[self.acc]['Balance']}")

                work = "₹" + str(amount) + " is withdrawn."
                History(self.acc, work).history()

            else:
                print("Your Balance Is Too Low!")

        except Exception as e:
            print("Error :", e)

        finally:
            save_data()

    def transfer(self):
        try:
            receiver_found = False

            for name in Users:
                if self.acc != name:
                    print(name, Users[name]["Acc/No"])

            To = input("Enter Acc/No: ")

            for name in Users:

                if To == str(Users[name]["Acc/No"]):

                    money = int(input("Enter Amount: "))

                    receiver_found = True
                    person = name
                    receiver = name
                    break

            if not receiver_found:
                print("Account Not Found!")
                return

            if 0 < money <= Users[self.acc]["Balance"]:

                Users[self.acc]["Balance"] -= money
                Users[receiver]["Balance"] += money

                print(f"Amount Transferred: ₹{money}")

                work = self.acc + " Transferred ₹" + str(money) + " To You."
                History(receiver, work).history()

                work = "You Transferred ₹" + str(money) + " To " + person
                History(self.acc, work).history()

            else:
                print("Your Balance Is Too Low!")

        except Exception as e:
            print("Error :", e)

        finally:
            save_data()

    def delete(self):
        hist[self.acc] = []
        save_data()
        print("History Deleted Successfully.")

    def del_acc(self):
        try:
            confirm = input("Enter Yes to Delete: ").upper()

            if confirm == "YES":
                del Users[self.acc]

                if self.acc in hist:
                    del hist[self.acc]

                print("Account Deleted Successfully.")

        except Exception as e:
            print("Error :", e)

        finally:
            save_data()

    def Exit(self):
        save_data()
        
class History:
    def __init__(self, acc, work=""):
        self.acc = acc
        self.w = work

    def history(self):
        if self.acc not in hist:
            hist[self.acc] = []

        hist[self.acc].append(self.w)
        save_data()

    def show(self):
        if self.acc not in hist or len(hist[self.acc]) == 0:
            print("\nHistory Not Found.")
            return

        for x in hist[self.acc]:
            print(x)


# -------- Execution Flow --------

active_account = None

while True:
    print("\n1. Create Account\n2. Sign In")

    try:
        option = int(input("Enter Choice: "))

        if option == 1:
            name = input("Enter Username: ")
            Log = Login(name)
            Log.Create()

        elif option == 2:
            name = input("Enter Username: ")
            Lg = Login(name)

            if Lg.Sign_in():
                active_account = Lg.logged_in_name
                break

            else:
                exit()

        else:
            print("Invalid Choice!")

    except Exception as e:
        print("Error :", e)


if active_account:

    user_account = Account(active_account)

    while True:

        print("\n1. Check Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Transfer Money")
        print("5. View Transaction")
        print("6. Delete History")
        print("7. Delete Account")
        print("8. Exit")

        try:

            Option = int(input("Enter Choice: "))

            if Option == 1:
                user_account.check()

            elif Option == 2:
                user_account.deposit()

            elif Option == 3:
                user_account.withdraw()

            elif Option == 4:
                user_account.transfer()

            elif Option == 5:
                History(active_account).show()

            elif Option == 6:
                user_account.delete()

            elif Option == 7:
                user_account.del_acc()
                break

            elif Option == 8:
                user_account.Exit()
                break

            else:
                print("Invalid Choice!")

        except Exception as e:
            print("Error :", e)