#Principles  of Oops
#1- Encapsulation:

#Task (Mini Banking system)
class Banking:
    def __init__(self,mpin,name,account_number,balance,tpin):
        self._mpin=int(input(mpin))
        self.name=name
        self._accountnumber=int(account_number)
        self.__balance=int(balance)
        self.__tpin=int(input(tpin))
    def private(self):
        print('Balance Remaining= ',self.__balance)
        print('Enter Tpin= ',self.__tpin)


Customer1=Banking('Enter your pin: ','Asif Bhat','027770410000256589','150000','Enter your tpin: ')
Customer1.private()

#2- Inheritance

#Code
class parent:
    def high_IQ(self):
        print('I have high iq')
class child(parent):
    def hacker(self):
        print('I am also hacker')   
        print('I am also a tall boy')
c1=child()
c1.high_IQ()
c1.hacker()


#3- Abstraction
from abc import ABC,abstractmethod
class ATM(ABC):
    @abstractmethod 
    def withdraw(self):
        pass

class JK_Bank(ATM):
    def withdraw(self):
        print('Cash withdrawl Success')
customer1=JK_Bank()
customer1.withdraw()            

#Task 1
from abc import ABC,abstractmethod
class Payment(ABC):
    @abstractmethod
    def pay(self,amount):
        pass
    @abstractmethod
    def refund(self,amount):
        pass
class BHIM(Payment):
    def pay(self,amount):
        print(f'The payment is recieved in BHIM pay: {amount}')
    def refund(self, amount):    
        print(f'The amount refunded is: {amount}  ')

Sender1=BHIM()
Sender1.pay(25000)
Sender1.refund(1500)

#Task 2