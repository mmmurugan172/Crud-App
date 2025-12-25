from User import User
import random

class BankManager:
    def __init__(self):
        self.key = "secret"
        self.accounts = {}

        if not self.accounts:
            self.accounts[23456781] = User(23456781, "Murugan", 1234, 3000)
            self.accounts[23456782] = User(23456782, "Yuvaraj", 1234, 5000)
            self.accounts[23456783] = User(23456783, "Nithish", 1234, 5000)
            
            
    def accNumGen(self):
        std = "2345"
        random_number = random.randint(1000, 9999)
        return int(std + str(random_number))

    def createAccount(self, name, pin, bal):
        accNum = self.accNumGen()
        self.accounts[accNum] = User(accNum, name, pin, bal)
        return self.accounts[accNum]

    

    def deposit(self,accNum,bal):
        if accNum not in self.accounts:
            print("account not found")
            return
        self.accounts[accNum].accDetails.balance += bal
        print("current balance :", self.accounts[accNum].accDetails.balance)

    def withdraw(self,accNum,bal):
        if accNum not in self.accounts:
            print("account not fount")
            return
        if self.accounts[accNum].accDetails.balance >= bal:
           self.accounts[accNum].accDetails.balance -= bal
           print("current balance :",self.accounts[accNum].accDetails.balance)
        else:
            print("insafficiant balance")
            
    def delete(self,accNum):
        if accNum not in self.accounts:
            print("account not fount")
            return
        del self.accounts[accNum]
        print("account deleted")
            
    def login(self,accNum,pin):
         user = self.accounts[accNum]
         if user.pin == pin:
             return user
         else:
              return None


    def showAccounts(self):
        for x in self.accounts.values():
            print(x)

name = "vigy"
pin=1234
bal=3000

            
bank=BankManager()
#print(bank.accounts[23456781])

#print(bank.createAccount(name,pin,bal))

#bank.showAccounts()
