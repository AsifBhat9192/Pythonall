#lsit extraction
l1=[1,2,3,[4,5,6]]
a=l1[0:3]
b=l1[3][0:3]
for i in a:
    print(i)
for i in b:
    print(i)

#cube of keys through values
print('..cube of keys through values..')
#task1
for i in range(0,11):
    d1={

    }
    d1.update({i:i**3})
    print(d1)
    
#task 2
for i in range(0,11):
    d1={

    }
    d1.update({i:i**i})
    print(d1)