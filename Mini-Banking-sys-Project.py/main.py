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
account1=None
while True:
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
        password=input('Create your password: ')
        if age<=0:
            print('Age must be greater than zero. ')
        elif balance<0:
            print('Initial deposit cannot be negative.')
        elif not name.strip():
            print('Name cannot be empty.')
        elif not account_number.isdigit():
            print('Account number must contain digits only.')
        else:
            account1=BankAccount(name,age,account_number,balance,password)
            print('<<< Account Created Successfully >>>')
            #Customer banking menu
            while True:
                print('-------Customer Menu-------')
                print('1. Check Balance')
                print('2. Deposit Money')
                print('3. Withdraw Money')
                print('4. Logout')
                option=input('Enter your choice: ')
                if option=='1':
                    account1.check_balance()

                elif option=='2':
                    try:
                        amount=float(input('Enter deposit amount: '))
                        account1.deposit(amount)
                    except ValueError:
                        print('Please enter a valid amount.')
                elif option=='3':
                    try:
                        amount=float(input('Enter withdrawl amount.'))
                        account1.withdraw(amount)
                    except ValueError:
                        print('Please enter a valid amount.')
                elif option=='4':
                    print('Thank you for using A&B Bank')
                    break
                else:
                    print('Invaild choice.')

    except ValueError:
        print('Invaild input! Please enter valid information.')                    
  elif choice=='2':
    print('------ Customer Login ------')
    if account1 is None:
        print('No account exists. Please create an account first.')
    else:
        login_account=input('Enter account number: ')
        login_password=input('Enter password: ' )
        if account1.verify_login(login_account,login_password):
            print('..Login Successful!..')
            account1.display_details()
            while True:
                print('------ Banking Menu ------')
                print('1. Check Balance')
                print('2. Deposit Money')
                print('3. Withdraw Money')
                print('4. Logout')
                user_choice=input('Enter your choice: ')
                if user_choice=='1':
                    account1.check_balance()
                elif user_choice=='2':
                    amount=float(input('Enter deposit amount: '))
                    account1.deposit(amount)
                elif user_choice=='3':
                    amount=float(input('Enter withdrawl amount: '))
                    account1.withdraw(amount)
                elif user_choice=='4':
                    print('Logged-out Successfully!')
                    break
                else:
                    print('Invaild choice!')               
        else:
            print('... Incorrect account number or password ...')
  elif choice=='3':
    print('Thank you for visiting A&B Bank.')
    break
  else:
    print('Invaild choice. Please try again')