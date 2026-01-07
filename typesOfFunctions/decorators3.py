def wrapper(func):
    def inner(*args,**kwargs):
        print("before")
        func(*args,**kwargs)
        print("after")
        return func
    return inner

@wrapper
def greeting(name):
    print(f"hello {name}")
    
greeting("Pranitha")