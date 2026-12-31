'''132. Create a class representing a BankAccount with helper methods for deposit and withdrawal operations.'''

class BankAcc:
    acc=0
    def __init__(self,name,balance):
        self.name=name
        BankAcc.acc+=1
        acno=BankAcc.acc
        self.acc=acno
        self.balance=balance
        print(f"New Bank Acc open successfully \nAcc Holder Name : {self.name}\nAcc Holder No : {self.acc}\nInitial  Amount : {self.balance}")

    def withdraw(self,amount):
        balance=self.balance
        newbla=balance-amount
        self.balance=newbla
        print(f"Final Amount now : {self.balance}")


    def deposit(self,amount):
        balance=self.balance
        newbla=balance+amount
        self.balance=newbla
        print(f"Final Amount now : {self.balance}")


customer1=BankAcc("Abhishek",1000)
customer1.deposit(1000)
customer1.withdraw(500)