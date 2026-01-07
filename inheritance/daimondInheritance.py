# class A:
#     def show(self):
#         print("hello")
        
# class B(A):
#     pass
# class C(A):
#     pass
# class D(B,C):
#     pass

# D().show()

# print(D.mro())

class A:
    def show(self):
        print("A")
        
class B(A):
    def show(self):
        super().show()
        print("B")
        
class C(A):
    def show(self):
        super().show()
        print("C")
        
class D(B,C):
    pass

D().show()

print(D.mro()) #In multiple inheritance, super() calls the next method in the MRO, which is why the execution order becomes A → C → B.