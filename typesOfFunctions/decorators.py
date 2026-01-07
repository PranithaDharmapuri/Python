# Decorators are the functions that add extra features to the existing functions without modifying actual source code

# Decorator withow '@' syntax

def my_decorator(func):
    def wrapper():
        print("Before")
        func()
        print("After")
    return wrapper

def say_hello():
    print("hello")
    
saying_hello=my_decorator(say_hello)
saying_hello()

# Decorator with '@' syntax
#  so that "saying_hello=my_decorator(say_hello)" is not needed to write

def my_dec(func):
    def wraper():
        print("before the function")
        func()
        print("After the function")
        
    return wraper

@my_dec
def greetings():
    print("Greeting you Hello")
    
greetings()