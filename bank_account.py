# Bank Account System
# Build using Python OOP



class BankAccount:
        def __init__(self,name,balance):
            self.name = name
            self.balance = balance

        def deposit(self,amount):
            self.balance +=amount
            print("Deposited",amount)

        def check_balance(self):
            print("Balance:",self.balance)

        def withdraw(self, amount):
             if amount > self.balance:
                  print("Insufficient balance")
             else:
                  self.balance -=amount
                  print("Withdraw", amount)

name = input("Enter your name:")
acc = BankAccount(name,0)

while True:
     print("\n1. Deposit")
     print("2. Withdraw")
     print("3. Check Balance")
     print("4. Exit")

     choice = input("Enter choice:")

     if choice == "1":
        amount = int(input("Enter amount:"))
        acc.deposit(amount)

     elif choice == "2":
        amount = int(input("Enter amount:"))
        acc.withdraw(amount)

     elif choice == "3":
        acc.check_balance()

     elif choice == "4":
        print("Goodbye")
        break
     
     else:
         print("Invalid choice")




