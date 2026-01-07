# # If the child class is executed instead of parent class then it should work correctly without breaking the parent promises.

# # LSP followed

# class Animal:
#     def sound(self):
#         print("Animal sound !")
        
# class Dog(Animal):
#     def sound(self):
#         print("dog Barks")
        
# obj=Dog()
# obj.sound()

# # LSP violated

class Animal:
    def sound(self):
        print("Sound")
        
class Dog(Animal):
    def sound(self):
        print(10/0)   #Here the child class broke the promise of safety by Animal(Parent) class. So this is violation 
        
obj=Dog()

obj.sound()   

# Liskov Substitution principle is the principle that states a child class should match the behavioural expectation of the parent class, if child violates the behavioural expectations then it breaks the polymorphism
