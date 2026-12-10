print('-----Mobile Recharge Cost-----')
Recharge=int(input("Recharge Cost:"))
months=int(input("Number of months:"))
total=Recharge*months
c1=total>900 and total<1100
print(total,c1)

print("----Item Final Cost----")
item=int(input("Item cost:"))
discount=int(input("Discount of:"))
Fp=item-discount
c1=Fp<700 and Fp==670
print(Fp,c1)

print("----Number of full boxes")
bottles=int(input("Number of bottles:"))
ppb=int(input("Bottles per box:"))
boxes=bottles//ppb
remainder=bottles%ppb
c1=ppb==7 or remainder==3
print(boxes,remainder,c1)

