#Functional programming tools
#Lambda,map,filter,reduce

#Lambda
# def square(num):
#     return num**2
# #Instead use lamda
# square=lambda num:num**2

#Usage of if and else
# check=lambda num:'even'if num%2==0 else "odd"
# print(check(44))

#Usage with input function
# check1=lambda num:'even'if num%2==0 else "odd"
# num=int(input('Enter number to check even or odd: '))
# print(check1(num))

#Map

#Usage1
# def squares(num):
#     return num**2
# numbers=[1,2,3,4,5,6]
# result=map(squares,numbers)
# print(list(result))

#Usage2 
# numbers=[1,2,3,4,5,6]
# result=map(lambda num:num**2,numbers)
# print(list(result))

#Filter 
#Even number extraction
# l1=[76,55,32,1,23,4,7,9,10,11]
# even=filter(lambda x:x%2==0,l1)
# print(list(even))


#Task1
#Sum of 2 numbers with lambda

# sum= lambda num1,num2:num1+num2
# print(sum(10,20))

#Task2
#+ve -ve number check
# nums=lambda num:'Positive' if num>0 and num<0 else 'Negative'
# print(nums(45))wrong

#Task3
#List of strings and converted to lower to upper
# L1=['asif','imrouz','wamiq','adnan','basit']
# ltu=map(lambda L1:L1.upper(),L1)
# print(list(ltu))

#Task4 
#Extract odd numbers using filter
# l1=[76,55,32,1,23,4,7,9,10,11]
# odd=filter(lambda x:x%2!=0,l1)
# print(list(odd))