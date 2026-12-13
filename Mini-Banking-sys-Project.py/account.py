#Account Creation

class BankAccount:
    def __init__(self,name,age,account_number,balance):
        self.name=name
        self.age=age
        self.account_number=account_number
        self.balance=balance
    def display_details(self):
        print('------- Account Details -------')
        print('Account Holder: ',self.name)
        print('Age: ',self.age)
        print('Account_Number: ',self.account_number)
        print('Balance: Rs. ',self.balance)

#Creating account object        
# account1=BankAccount('Asif Ahmad Bhat',17,10001,5000)
# account1.display_details()
# account2=BankAccount('Adnan Gul',19,10002,15000)
# account2.display_details()
