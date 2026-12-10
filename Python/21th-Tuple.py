#String behaviour 
print('-string behaviour-')
a='adil'
b='adil'
print(a is b)
print(id(a))
print(id(b))

#List behaviour
print('--list behaviour--')
a=[1]
b=[1]
print(a is b)
print(id(a))
print(id(b))

#Tuple ()--> round brackets
print('---Tuple method---')
tuple1=(12,30,44,55,66)
print(type(tuple1))

#Tasks
print('task1')
tuple2=(35,67,12,34,90)
rev=tuple2[::-1]
print(rev)

print('task2')
tup1=(35,67,12,34,90)
tup2=list(tup1)
tup2[2]=78
print(tup2)