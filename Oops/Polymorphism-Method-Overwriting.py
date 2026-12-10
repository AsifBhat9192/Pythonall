#Method Overwriting
#code
class Parent:
    def sound(self):
        print('Parents')
class Child(Parent):
     def sound(self):
         print('child call')   
obj1=Child()
obj1.sound()
