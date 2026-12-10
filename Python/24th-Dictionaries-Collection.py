#Dictionaries collection

print("-dictionaries collection-")

d1={
    'name':'Asif',
    'age': 21,
    'address': 'Magam',
    'pin code': 193401,

}
print(d1['address'])
print(d1['age'])

#to see keys only
print(d1.keys())

#to see values only
print(d1.values())

#to see both(keys & values)
print(d1.items())

#to see specific one
print(d1.get('address'))