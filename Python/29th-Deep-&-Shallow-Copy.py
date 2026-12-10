#Shallow copy[(.copy) normal copy]
print('...Shallow copy...')
l1=[1,2,3,[4,5,6]]
l2=l1.copy()
l2[3].append(45)
print(l1,l2)

#Deep copy
print('...Deep copy...')
import copy
l1=[1,2,3,[4,5,6]]
l2=copy.deepcopy(l1)
l2[3].append(99)
print(l1,l2)