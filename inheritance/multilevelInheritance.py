class A:
    def show(self):
        print("hii")
        
class B(A):
    def show(self):
        print("hello")
    
class C(B):
    def show(self):
        print("C")

C().show()
print(C.mro())

