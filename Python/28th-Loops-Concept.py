# print('Asif Ahmad Bhat')
# print('Asif Ahmad Bhat')
# print('Asif Ahmad Bhat')
# print('Asif Ahmad Bhat')
# print('Asif Ahmad Bhat')


#Loops Concept

##for loop: (it runs on range function)
#print('....For Loop....')
# for i in range(0,11,2):
#     print(i)

# for i in range(101):
#     if i%5==0:
#         print('This number is divisble by : ',i)
#     else:
#         pass
# for i in range(50,101):
#     if i%13==0:
#         print(i)
#     else :
#         pass

##for each loop: (it itrates/runs on collections)
#print('...For Each Loop...')

# l1=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15]
# for i in l1:
#     print(i)
# str1='Asif Bhat'
# for i in str1:
#     print(i)
# l2=[40,33,72,98,13,7,56]
# for i in l2:
#     if i%2==0:
#      print(i)    
#     else:
#        pass
# t1=('Imrouz','Asif','Adnan','Wamiq','Tauseef','Ikhlaq','Madiya','ashfaq')
# for i in t1:
#     if i.lower().startswith('a') or i.lower().startswith('i'):
#         pass
#     else :
#         print(i)

# stud_info={'Name':'Imrouz',
#            'age':23,
#            'add':'SafaKadal',
#            }
# for i in stud_info.values():
#     print(i)

##double itrator for dictionary
#print("....Double Itrator....")



##Nested loops
#print('....Nested loops.... ')
# for i in range(1,4):
#     print('student:',i)
#     for j in range(1,6):
#         print('Note book:',j)

##While Loop
# i=0
# while i<10:
#     print(i)
#     i+=1
# else:
#     print('.... Loop ends ....')

#Jumping statements of loop
# print('......Jumping statements of loop....')

# for i in range(0,10)
#     print(i)
#     if i==5:
#         break

##Break method
#print('...Break method...')
# i=0
# while i<10:
#     print(i)
#     if i==5:
#         break
#     i+=1

##Continue
# print('..Continue method..')
# l1=['Ikhlaq','Wamiq','Adil','Adnan','Imrouz']
# for i in l1:
#     if i=='Adil'.lower():
#      continue
#     print(i)

# l2=['Ikhlaq','Wamiq','Adil','Adnan','Imrouz']
# for i in l2:
#    if i.startswith('A'):
#       print(i)
#    else:
#       pass

# l3=['Ikhlaq','Wamiq','Adil','Adnan','Imrouz']
# i=0
# while i<len(l3):
#     print(l3[i])
#     i+=1

l4=['Ikhlaq','Wamiq','Adil','Adnan','Imrouz']
i=len(l4)
while i>0:
    print(i)
    i-=1

##Pyramid of stars
# i=0
# while i<11:

#Number divisble by 9 or 5
# i=0
# while i<101:
#     if i/9:
#      print(i)
#     i+=9



#task1
# for i in range(0,10):
#     print(i,end=',')

#task1 square of (*)
# for i in range(0,11):
#     for j in range(0,11):
#         print('*',end="")
#     print()