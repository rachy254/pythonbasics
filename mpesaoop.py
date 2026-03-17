class MpesaAccount:
    def __init__(self,name,phone,balance):
        self.name=name
        self.phone=phone
        self.balance=balance
    def deposit(self,amount):
        self.balance +=amount
        print('Deposited',amount)
        print(f'Your balance is {self.balance}')
    def withdraw(self,amount):
        if amount <= self.balance:
            self.balance -=amount
            print(f'Withdrawn {amount}')
            print(f'Newbalance is {self.balance}')
        else:
            print('Insufficient balance')
    def check_balance (self):
        print(f'Balance is {self.balance}')

user1=MpesaAccount('Joy',25471610177,5000)
user1.check_balance() 
user1.deposit(6456)  
user1.check_balance()
user1.withdraw(12000)


user2=MpesaAccount('Joy',25471610177,10111)
user2.check_balance() 
user2.deposit(64)  
user2.check_balance()
user2.withdraw(50)


user3=MpesaAccount('Joy',25471610177,5556)
user3.check_balance() 
user3.deposit(676)  
user3.check_balance()
user3.withdraw(500)
        



