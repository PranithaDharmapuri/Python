# child class methods override the parent class methods
# It is also called as runtime Polymorphism

class A:
    def show(self):
        print("in A")
        
class B(A):
    def show(self):
        print("in B")
        
obj=B()
objA=A()
obj.show()
objA.show()

print(B.mro())
print(A.mro())