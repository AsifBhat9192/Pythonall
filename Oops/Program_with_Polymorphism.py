class credit:
    def make_transaction(self,amount):
        print('Credit Transaction created with amount: ',amount)
class debit:
    def make_transaction(self,amount):
        print('Debit Transaction created with amount: ',amount)

def access_transaction(t,amt):
    t.make_transaction(amt)
credit1=credit()
debit1=debit()

access_transaction(credit1,213456)
access_transaction(debit1,234567)          