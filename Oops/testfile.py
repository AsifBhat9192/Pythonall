class BankAccount:
    def __init__(self,mpin,name,account_number,balance,deposit,withdrawl):
        self.__mpin=mpin
        self.name=name
        self._accountnumber=account_number
        self._balance=balance
        self.deposit=deposit
        self.withdrawl=withdrawl
    def mpin(self):
        if self.__mpin==1234:
            print('Access Granted')
        else:
            print('Access Denied')
    def name(self):
        print('Name of user is: '.self.name)
    def account(self,mpin):
        if self.__mpin==mpin:
            print('Account Number: ',self._accountnumber)
        else:
            print('Invaild Pin Try Again')
    def balance(self):
        print('Balane= ',self._balance)
        

        


                