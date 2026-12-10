#Tasks

print('-Task 1 (interview question)-')
l1=[1,2,3,[4,5,6]]
a=l1[0:3]
b=l1[3]
print(a+b)

print('--Task 2--')
l2=[1,2,3,[4,5,6,[7,8,9]]]
a=l2[0:3]
b=l2[3][0:3]
c=l2[3][3][0:3]
print(a+b+c)

print()
l3=[12,23,[[34,45],56,67,[78,89]]]
a=l3[0:2]

text1="Hello World"
a=text1[0:5]
print(a)


text2="Hello world"
b=text2[::-1]
print(b)

text3="Hello World"
a=text3[0:5]
b=text3[:-6:-1]
print(a,b)