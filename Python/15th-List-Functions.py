#List Methods/functions

#funtion1=len()/length
print('-len function-')
list1=[55,60,75,80,95,30,82]
print(len(list1))

#function2=max()/maximum
print('--max function--')
list2=[55,60,75,80,95]
print(max(list1))

#function3=min()/minimum
print('---min function---')
list3=[55,60,75,80,95,30,82]
print(min(list1))

#function3=.sort()/sorting

#.sort()/ used for ascending
n1=[44,55,67,[9,8,7,6,5,4,3,2,1,0]]
n1[3].sort()
print(n1)

#.sort(reverse=True)/used for decendig
n2=[44,55,67,[9,8,7,6,[5,4,3,2,1,0]]]
n2[3][4].sort()
print(n2)

#function4=.append(); used to add (int,float,str,bool) in single input

print('-Int-')
l1=[1,2,3,4,5]
l1.append(6)
l1.append(7)
print(l1)

print('--Str--')
l2=['a','b','c']
l2.append('d')
l2.append('e')
l2.append('f')
print(l2)

print('---Bool---')
l3=[True,False,False,True]
l3.append(False)
l3.append(True)
l3.append(True)
print(l3)

#function5=.extend([]); used to add (int,float,str,bool) through single input with multiple elements

print('-Int-')
l1=[1,2,3,4,5]
l1.append(6)
l1.append(7)
l1.extend([8,9,10])
print(l1)

print('--Str--')
l2=['a','b','c']
l2.append('d')
l2.append('e')
l2.append('f')
l2.extend(['g','h','i'])
print(l2)

print('---Bool---')
l3=[True,False,False,True]
l3.append(False)
l3.append(True)
l3.append(True)
l3.extend([False,True,False])
print(l3)

#function5=.insert(); used to add or insert data at a particular index in list

print('----Insert----')
l4=[10,1,21,4,55,88,90,'Adil',True]
l4.insert(7,'Shahid')
print(l4)

#Nested list
print('-----Nested List-----')
n1=[44,55,67,[12,1,0,90,88]]
print(n1[3][4])



#Tasks

#Sum of maximum and minimum
print('maximum + minimum')
nums=[55,60,75,80,95,30,82]
a=max(nums)
b=min(nums)
print(a+b)

#nested list tsk
n1=[44,55,67,[12,1,0,90,88]]
print(n1[3][4])

#sort tsks
n3=[44,55,67,[9,8,7,6,5,4,3,2,1,0]]
n3[3].sort()
print(n3)

n4=[44,55,67,[9,8,7,6,[5,4,3,2,1,0]]]
n4[3][4].sort()
print(n4)