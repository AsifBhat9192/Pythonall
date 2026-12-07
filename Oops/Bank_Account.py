class BankAccount:
    def __init__(self,name,balance):
        self.name=name
        self.balance=balance
    def deposit(self,amount):
        if amount>0:
            self.__balance+=amount
            print('Amount Deposited Successfully 😁')
        else:
            print('Invaild Deposit Amount 🙁')
    def withdrawl(self,amount):
        if amount>0 and amount<=self.__balance:
            self.__balance-=amount
            print('Withdrawl Successful 💵')
        else:
            print('Insufficient Balance 💸🚫')
    def balance_check(self):
        print('Current Balance= ',self.__balance)
        
Account1=BankAccount('Asif Bhat',150000)
Account1.balance=100
print(Account1.balance)
Account1.balance_check()
Account1.deposit(150000)
Account1.balance_check()
Account1.withdrawl(200000)
Account1.balance_check()        