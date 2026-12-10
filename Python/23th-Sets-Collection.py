#Sets collection 

#empty set
print('-empty set-')

a=set()
print(type(a))

#set with data
print('--Set with data--')

set1={22,34,55,22}
print(set1)

#Update method
print("---update method---")

set2={1,2,3,4,5}
set2.update([6,7,8,9,10])
print(set2)

#Add method
print("----add method----")

set3={1,2,3,4,5,6}
set3.add(8)
print(set3)

#Remove method
print('-----remove method-----')

set4={'asif','adnan','imrouz'}
set4.remove('imrouz')
print(set4)

#Union method
print('------union method------')

a={1,2,3}
b={2,3,4,5,6,7}
c=a.union(b)
#OR
d=a|b
print(c,d)

#Intersection method
print('-------intersection method-------')

nums={10,20,30,40}
num1={120,10,20,40,88,646,84,16,}
s=nums.intersection(num1)
print(s)

#Difference method
print('--------difference method--------')

t1={1,2,3,4,5,6}
t2={1,3,2,5,8,9,5,6,99,88}
t=t1.difference(t2)
s=t2.difference(t1)
print(t)