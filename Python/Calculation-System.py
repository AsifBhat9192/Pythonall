#Calculation system
print("=====Calculation System=====")
num1=int(input('Enter first number to perform any arthmetic operation:'))
num2=int(input('Enter second number to perform any arthmetic operation:'))
opr=input("Choose operations:+,-,*,/,%,//:")
if opr=='+':
    print("addition of numbers:",num1+num2)
elif opr=="-":
    print('Subtraction of numbers:',num1-num2)
elif opr=='*':
    print("Multiple of numbers:",num1*num2)
elif opr=='/':
    print('Division of numbers:',num1/num2)
elif opr=='%':
    print("Modulus/Remainder of numbers:")
elif opr=='//':
    print("Float division of numbers:",num1//num2)
else:
    print("....NOT SUPPORTED....")

print(" Thank You ") 