#Function to check pallindrome
def pallindrome():
    word=input("Enter a word to check is it palleindrome:")
    c=word[::-1]
    if word==c:
        print('The given word is pallindrome:',c==word)
    else:
        print('The word i not pallindrome',c==word)

#Function to check armsstrong number
def armsrtong():
    num=int(input('Enter number to check armstrong number: '))
    power=len(str(num))
    temp=num
    sum=0
    while temp>0:
        digit=temp%10
        sum=sum+digit**power
        temp=temp//10
        if sum==num:
            print('Armstrong Number')
        else:
            print('Not an Armstrong Number')
            ###Wrong code learn again####