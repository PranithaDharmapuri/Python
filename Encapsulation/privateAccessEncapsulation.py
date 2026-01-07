# Private encapsulation is the represented by double underscores in front of the variable name. These variables are only accesses internally within the class.
# The access outside the class gives attribute error. 
# Encapsulation is provided by name mangling to avoid access conflicts duting inheritance
# Variable data is accessed by getter methods and can be written and modified using setter method. In pythonic way we use @property decorater


# Private Encapsulation

class A:
    def __init__(self,marks):
        self.__marks=marks
        
    def get_method(self):
        return self.__marks
    
    def set_method(self,value):
        if 0<= value<=100:
            self.__marks=value
            return self.__marks
            
        else:
            raise ValueError("Invalid marks")
        
obj=A(99)

print(obj.get_method())
print(obj.set_method(100))
print(obj.set_method(101))
     