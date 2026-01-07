#  What is Encapsulation?
# Encapsulation is the python OOP concept. Encapsulation is protecting the state of objects by controlling access to data using methods and access conventions.
# Public access Encapsulation

class A:
    def __init__(self,marks):
        self.marks=marks
        
obj=A(20)
print(obj.marks)


# we can access the variables of the class from everywhere
# flexible but very poor safety or encapsulation