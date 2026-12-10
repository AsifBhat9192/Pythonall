#Drivers licence
print('..... Apply for drivers licence .....')
age=int(input('Enter your age: '))
if age>18 and age<60:
    if age>=16 and age<18:
     print('You are eligible for learners licence')
else:
    print("Not Eligible")
    #wrong