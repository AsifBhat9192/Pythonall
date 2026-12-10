#Pallindrome check through if/else
print('<<...Pallindrome check through if/else...>>')
txt=str(input('Enter word to check pallindrome or not: '))
rev=txt[::-1]
if txt==rev:
    print("Text given is pallindrome: ")
else:
    print('The text given is not a pallindrome')