from account import Account
import random

class User:
   def __init__(self, accNo: int, userName: str, pin: int, bal: int):
        self.accNo = accNo
        self.userName = userName
        self.pin = pin
        self.accDetails = Account(accNo,bal)

   def __str__(self):
      return f"Account Number : {self.accNo}, Username : {self.userName}, Balance : {self.accDetails.balance}"

   
   
obj=User(12345,"mam",1234,700)
print(obj.accNo,obj.accDetails.balance)
