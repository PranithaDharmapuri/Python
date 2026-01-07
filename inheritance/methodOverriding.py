class A:
    def show(self):
        print("A")
        
class B(A):
    def show(self):
        super().show()
        print("B")
        
B().show()