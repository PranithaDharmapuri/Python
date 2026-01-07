class A:
    def show(self):
        print("A")
        
class B:
    def show(self):
        print("B")
        
shapes=[A(),B()]

for s in shapes:
    s.show()