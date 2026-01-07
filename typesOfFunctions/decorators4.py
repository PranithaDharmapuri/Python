def decorator(func):
    def wrapper(*args,**kwargs):
        res=func(*args,**kwargs)
        print(f"After function Result: {res}")
        
        return res
    return wrapper

@decorator
def function_dec(a,b):
    return a+b

function_dec(23,56)