#String Case Methods

#Upper Case= used to capitalise
print("-Upper case- ")
a='asif bhat'
b=a.upper()
print(b)

#Lower Case= used to minimise
print('--Lower case--')
a='ASIF BHAT'
b=a.lower()
print(b)

#Title Case=used to capitalize first letter of sentences
print('---Title case')
a="i am learning python in ils"
b=a.title()
print(b)

#Swap case= used to make samll input into capital and vice versa
print('----Swapcase----')
a='i am learning python in ils'
b=a.swapcase()
print(b)

c='I AM LEARNING PYTHON IN ILS'
d=c.swapcase()
print(d)


#split method
print('-----Split method-----')
text1="I am Asif from Mazhama currently studying in ils"
e=text1.split()
print(e)

#join method
print('------Join method------')
text2=['I', 'am', 'Asif', 'from', 'Mazhama', 'currently', 'studying', 'in', 'ils']
f=(' ').join(text2)
print(f)

