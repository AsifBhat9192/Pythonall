#method Overloading: when we pass different arguements in same 
#code
class three:
    def count_marks(self,*args):
        return sum(args)
class four:
    def  count_marks(self,*args):
        return sum(args)   
class five:
    def count_marks(self,*args):
        return sum(args)    
obj1=three()
print(obj1.count_marks(1,2,3))
obj2=four()
print(obj2.count_marks(20,55,66,88))
obj3=five()
print(obj3.count_marks(14,56,44,55,66))