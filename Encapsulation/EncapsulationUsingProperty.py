# Encapsulation using decorator @property is the most pythonic way.

class A:
    def __init__(self, marks):
        self.__marks=marks
    
    @property
    def marks(self):
        return self.__marks
    
    @marks.setter   
    def marks(self,marks):
        if 0<=marks<=100:
            self.__marks=marks
            return self.__marks
        else: return ValueError("Invalid marks! Plese do check.")
        
        
obj=A(100)
print(obj.marks)
obj.marks=100 
        
    