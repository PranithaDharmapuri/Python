def wrapper(func):
    def inner(*args,**kwargs):
        print("Function started!")
        result=func(*args,**kwargs)
        print("Function ended!")
        return result
    
    return inner

@wrapper
def normal_func(*args,**kwargs):
    print(f"Numbers : {args} \n {kwargs}")
    

#  @wrapper-------> dec_func=wrapper(normal_func)

normal_func(10,20,name="Pranitha")