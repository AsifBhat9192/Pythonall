#Task 1
print("-Task number 1 multiplication-")
a=int(input('Enter first no.:'))
b=int(input("Enter second no.:"))
c=float(input('Enter third no.:'))
multi=a*b*c
print("Multiplication of a,b and c is:",multi,type(a),type(b),type(c))

#Task 2
print("--Task number 2 modulus of no.s--")
a=int(input("Enter first no.:"))
b=int(input("Enter second no.:"))
mod1=a%3
mod2=b%5
print('Modulus of 10 is:',mod1,bool(mod1),'Modulus of 20 is:',mod2,bool(mod2))

#Task 3
print("---Task number 3 check float variables---")
a="1.5"
c=float(a)
b="10.6"
d=float(b)
comp=type(c)==type(d)
print(type(c),type(d),comp)