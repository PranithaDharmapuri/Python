#Decorators are the functions that add extra featurs to the existing code without actually modifying the code


def div(a,b):
    return print(a/b)

def wrapper(func):
    def inner(par1,par2):
        if par1<par2:
            par1,par2=par2,par1
        return func(par1,par2)
    return inner

div=wrapper(div)
div(2,4)