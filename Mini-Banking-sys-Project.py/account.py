#Account Creation

class BankAccount:
    def __init__(self,name,age,account_number,balance,password):
        self.name=name
        self.age=age
        self.account_number=account_number
        self.balance=balance
        self.password=password
    def display_details(self):
        print('------- Account Details -------')
        print('Account Holder: ',self.name)
        print('Age: ',self.age)
        print('Account_Number: ',self.account_number)
        print('Balance: Rs. ',self.balance)
#Deposit money
    def deposit(self,amount):
       if amount>0:
           self.balance+=amount
           print('Deposit Successful!')
       else:
           print('Amount must be greater than zero.')
#Withdraw money
    def withdraw(self,amount):
       if amount<=0:
          print('Amount must be grater than zero.')
       elif amount>self.balance:
          print('Insufficient balance.')
       else:
        self.balance-=amount
        print('Withdrawl successfull!')
#Check balance
    def check_balance(self):
        print('Your current balance is Rs. ',self.balance)
    def verify_login(self,account_number,password):
       if self.account_number==account_number and self.password==password:
          return True
       else:
          return False    