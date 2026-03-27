class Atm:
    def __init__(self,name,balance,pin):
        self.account_holder=name
        self.balance=balance
        self.pin=pin
        self.is_authenticated = False 
    def check_pin(self,input_pin):
        if input_pin==self.pin:
            self.is_authenticated = True
            print('Login successful')
            return True
        else:
            print('Incorrect pin')
            return False
    def deposite(self,amt):
        self.balance+=amt
        print(f'Updated balance:{self.balance}')
    def withdraw(self,amt):
        if amt>self.balance:
            print('Insufficient balance')
        else:
            self.balance-=amt
            print(f'Remaining balance:{self.balance}')
    def check_balance(self):
        print(f'Current balance:{self.balance}')
    def change_pin(self,new_pin):
        self.pin=new_pin
        print(f'your new pin is {self.pin}')
account1=Atm('Bavitha',95000,1989)
if account1.check_pin(1989):
    account1.deposite(5000)
    account1.withdraw(100200)
    account1.check_balance()
    change=input('do you want to change the pin(yes/no)?').lower()
    if change=='yes':
         account1.change_pin(2007)
    else:
        print("you'll have your old pin")
else:
    pass