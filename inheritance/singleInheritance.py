class A:
    def __init__(self):
        print("hello from A")
        
class B(A):
    pass


B()


class A:
    def greet(self):
        print("Hii from class A greet()!")
        
class B(A):
    def __init__(self):
        print("in class B constructor")
        
    def greetings(self):
        print("Hello from B greetings")
        
obj=B()
obj.greet()
# obj.greetings()

# B.mro()
print(B.__mro__)

