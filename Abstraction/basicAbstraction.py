# Abstraction is defining what is implemented, and the implementation is not mentioned here

class Animal:
    def sound(self):
        pass
    
class Dog(Animal):
    def sound(self):
        print("Dog bark")       #clean code and desigh
        
class Cat(Animal):
    def sound(self):        #safe polymorphism
        print("Cat meow!")
        
def make_sound(animal):  #Abstraction is implemented here; Here mentioned what a class method should do but not mentioned how it does it
    animal.sound()
    

make_sound(Dog())
make_sound(Cat())