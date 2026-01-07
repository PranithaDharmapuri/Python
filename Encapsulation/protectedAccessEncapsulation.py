# protected Access Encapsulation is the type of implementation of encapsulation where the data like variables are accessible within the class and its  child classes

# Protectes:

class A:
    def __init__(self,marks):
        self._marks=marks
        
        
class B(A):
    def incerement(self):
        self._marks+=10
        return self._marks
        

        
obj=B(10)
print(obj.incerement())