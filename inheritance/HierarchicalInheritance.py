class A:
    def show(self):
        print("A")
        
class B(A):
    pass
class C(A):
    pass
class D(C):
    pass

# C().show()
# B().show()
D().show()
print(D.mro())
