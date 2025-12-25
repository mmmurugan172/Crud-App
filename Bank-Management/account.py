import random

class Account:
    def __init__(self, accNo:int, balance: int):
        self.accNo = accNo
        self.balance = balance

    def accNumGen(self):
        std = "2345"
        random_number = random.randint(1000, 9999)
        return int(std + str(random_number))
