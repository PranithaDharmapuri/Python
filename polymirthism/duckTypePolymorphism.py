# no inheritance is done. individual methods with sanme named functions
# It says if it looks like a duck, quack likes a duck then it is a duck

class A:
    def show(self):
        print("In A")
        
class B:
    def show(self):
        print("In B")
        
obj1=A()
obj1.show()

obj2=B()
obj2.show()