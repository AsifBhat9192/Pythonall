#Nested (if)
print('--Nested if--')

email=input('Enter your email address:')
if email=="admin@gmail.com":
    passs=input("enter your password: ")
    if passs=='778899':
        print('...login successful...')
    else:
        print('passwordincorrect,please try again....')
else:
    print('incorrect email id ,please try again....')
