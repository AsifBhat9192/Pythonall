##Function Recurrsion: a function which calls it self again and again and stops at a limit that reminds us to something is wrong. 

#without recurrsion
# def hello():
#     print('hello')
# hello()

#with recurrsion
# def hello():
#     print('hello')
#     hello()
# hello()

##To stop there are 2 cases;
#1 Base case; to stop 
#2 Recurrsive case

#Funtion with base case and recurrvive case
# def countdown(n):
#     if n==0:
#         return''
#     print(n)
#     countdown(n-1)
# countdown(5)

#Task 1 Ascending series
# def ascending(n):
#     if n==100:
#      return''
#     print(n)
#     ascending(n+1)
# ascending(0)    

#Task 2 even numbers
# def evennumbers(n):
#     if n==100:
#      return''
#     print(n)
#     evennumbers(n+2)
# evennumbers(5)    

#Task 3 Table of any number
# def table(n,i):
#     if i==11:
#         return
#     print(n,'x',i,'=',n*i)
#     table(n,i+1)
# table(2,1)

#Task 4 Prime number 
status=True
for i in range(2,int(7/2)):
    if 7%i==0:
        status=False
        break
if status==True:
    print('The number is prime')
else:
      print('The number is not prime') 
         