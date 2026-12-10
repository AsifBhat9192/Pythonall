##Functions

##Define function(Solves a specific task or print )
# def student1():
#     print('Adnan Ahmad ')
#     print('Topic on Wild Life')
# def student2():
#     print('Imrouz')
#     print('Pagal hai')
# def student3():
#     print('Wamiq')
# def student4():
#     print('Tauseef') 

# student1()
# student2()   
# student3()
# student4()

#task(factorial of number)
# def factorial():
#       fact=1
#       num=int(input('Enter number to get factorial: '))
#       for i in range(1,num+1):
#        fact*=i
#       print(i,fact)

# factorial()

def even():
    a=0
    for i in range(0,101,2):
        a=a+i
    print(a)
        


##Function with arguements & parameters
#print("...Function with arguements & parameters...")
def sum(x,y):
    a=x
    b=y
    print(a+b)


#Mini Calculator
def calculate(a,b,op):
    x=a
    y=b
    if op=='+':
        print(x+y)
    elif op=='-':
        print(x-y)
    elif op=='*':
        print(x*y)
    elif op=='/':
        print(x/y)
    else:
        print('Not supported method')

#Mini Calculator with input
#print('///Mini calculator through input/// ')
def calculate(a,b,op):
    x=a
    y=b
    if op=='+':
        print(x+y)
    elif op=='-':
        print(x-y)
    elif op=='*':
        print(x*y)
    elif op=='/':
        print(x/y)
    else:
        print('Not supported method')
# num1=int(input('Enter 1st number: '))  
# num2=int(input('Enter 2nd number: '))
# operator=input('Enter operation to be done: ')
#calculate(num1,num2,operator)

#call name 5 times
def name():
    print('Asif Bhat')

# name()
# name()
# name()
# name()
# name()

#task
#Calculation of total marks
def Tm(*args):
    print(type(args))
#Tm() 

#Task
#Function to get square of a number
def square(a):
    print(a**2)
#square(2)