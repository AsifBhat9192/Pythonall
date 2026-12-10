#total bill
print('--------------Accessories billing calculation------------')
pc=int(input("Phone Cost:"))
cc=int(input("Cover Cost:"))
ec=int(input("Earphone Cost:"))
total=pc+cc+ec
print('total cost of all items is:',total)

#Area of circle>200
print('-----Radius of Circle-------')
R=int(input('Radius of circle is:'))
Aoc=3.14*R**2
print('area of circle',Aoc,'is greater than 200:',Aoc>200)

#Full crates
print("-----Number of creates & remaining ones-----")
bottles=int(input("Number of bottles:"))
each_crate=int(input("Each crate carries:"))
crates=125//12
remains=125%12
print('total number of crates:',crates)
print('total number of remaining bottles:',remains)

#Final price
print('-----Final price of items-----')
I1=int(input("Item number one:"))
d1=int(input("Discount:"))
ed=int(input("Extra Discount:"))
finalPrice=I1-d1-ed
print("final price of item:",'is',finalPrice,"and is less than 1500:",finalPrice<1500)

#Square of numbers
print('----Square of numbers----')
num1=int(input("Enter first number:"))
num2=int(input("Enter second number:"))
sq1=num1**2
sq2=num2**2
print('square of num1 is:',sq1,'and square of num2 is:',sq2,"and difference between them is equal to 17:",sq1-sq2==17)