class InsufficientFunds(Exception):
    pass
class Account:
    def __init__(self,balance=0):
        self.balance = balance
    def withdraw(self,amount):
        if amount > self.balance:
            raise InsufficientFunds("Insufficient funds")
        self.balance -= amount
