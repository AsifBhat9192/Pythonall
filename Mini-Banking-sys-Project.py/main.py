##Mini Ban(J&K)
#print()-Displays info
#input()-takes info from user
#if-Checks users choice
#elif-Checks users another possible choice
#else-Handles invaild choice
#class-used as blueprint for creation
#Object-
#Constructor-
#self-refers to the specificobject being used
#arguements or attributes-used to store information relsted to that object
#from and import-allows us to use the things in another file 
#try-attempts to execute code 
#except-handle an error if it occurs
#strip()-used to detect empty names and removes extra spaces to and fro
#isdigit()-used to check a string contains only digits






#Start Menu:

from account import BankAccount
print('...................................')
print('             A&B Bank         ')
print('      Banking Management System')
print('...................................')

print('1. Creat New Account')
print('2. Login')
print('3. Exit')

choice=input('Enter your choice: ')
if choice=='1':
    print(':::: Create New Account ::::')
    try:
        name=input('Enter your name: ')
        age=int(input('Enter your age:  '))
        account_number=input('Enter your account number: ')
        balance=float(input('Enter initial deposit: '))
        if age<=0:
            print('Age must be greater than zero. ')
        elif balance<0:
            print('Initial deposit cannot be negative.')
        elif not name.strip():
            print('Name cannot be empty.')
        elif not account_number.isdigit():
            print('Account number must contain digits only.')
        else:
            account1=BankAccount(name,age,account_number,balance)
            print('<<< Account Created Successfully >>>')
    except ValueError:
        print('Invaild input! Please enter valid information.')                    
elif choice=='2':
    print('Login system coming soon. ')
elif choice=='3':
    print('Thank you for visiting A&B Bank.')
else:
    print('Invaild choice. Please try again')