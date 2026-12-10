#Pricing check system
print('--Pricing of products--')
product=str(input("Enter product name to get price:"))
if product.lower()=='sweater':
    print('price=2500')
elif product.lower()=="belt":
    print('price=750')
elif product.lower()=='watch':
    print('price=15000')
elif product.lower()=='mobile':
    print('price=75000')
elif product.lower()=='copy':
    print('price=95')
else :
    print('Unavailable')