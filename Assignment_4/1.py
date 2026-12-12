'''Q1. Create a BankAccount class with attributes account_number, owner_name, 
and balance. 
Add methods to deposit, withdraw, and check balance.'''

class BankAccount:
    acc_no=0
    def __init__(self,name,balance):
        # self.name=input("Enter the Name of Accout Holder : ")
        self.name=name       
        BankAccount.acc_no+=1
        self.acc_no=BankAccount.acc_no
        self.balance=balance
        print("Account Create Sucessully!........")
        # self.balance=int(input(f"Enter the Initial Balance of {BankAccount.acc_no} : "))

    def depsoit(self,amount):
        self.balance+=amount
        print(f"Amount Deposit Sucessfully!.....\nNow Balance is {self.balance}")


    def withdraw(self,amount):
        if self.balance<amount:
            print("Transaction Fail!\nInsufficient Amount in Account!........")    
        else:
            self.balance-=amount
            print(f"Amount Withdraw Sucessfully!.....\nNow Balance is {self.balance}")    

    def check(self):
        print(f"Blannce is {self.balance} for {self.acc_no} Account Number and this Account Owner is {self.name}")

#     @staticmethod
#     def fetch():
#         acc=int(input("Enter your Account Number : "))
#         if acc>BankAccount.acc_no and acc <=0:
#             print("Account Number is Not Valid")
#             return False                                            #After some time make menu devien Program it 
#         return acc,True
# while True:
#     print("\nPress 1 for Add new Account")
#     print("Press 2 for Check Account Balance")
#     print("Press 3 for Deposit in Account")
#     print("Press 3 for Withdraw from Account")
#     print("Press 4 for Exit")

#     x=int(input("Press Key : "))

#     match x:
#         case 1:
#             BankAccount()
#         case 2:
#             acc,res=BankAccount.fetch() 
#             if res is not False:
#                 BankAccount.check


ac1=BankAccount("Abhishek",10000)
BankAccount.depsoit(ac1,5000)
BankAccount.withdraw(ac1,3000)
BankAccount.check(ac1)