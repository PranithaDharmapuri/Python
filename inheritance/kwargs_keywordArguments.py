# Kwargs are Keyword arguments where they are passed ton a method by specifiing the key words: they are in key-value pairs;

class A:
    def show(self, **kwargs):
        print(kwargs)
        
onj=A()
onj.show(a=10,b=20)
onj.show(name="pranitha", dob=2004)


# kwargs is a mutable dictionary

class B:
    def show(self,**abc):
        print(abc)
        
obj=B()
obj.show(name="prani",age=21)

# Unpacking

class C:
    def show(self,**kwargs):
        print(kwargs)
        
dictionary={
    "name":"Sunny",
    "age":27
}

obj=C()
obj.show(**dictionary)

# packing both args and kwargs

class D:
    def show(self,*args,**kwargs):
        print(args)
        print(kwargs)
        
obj=D()

obj.show(1,2,3,4,5,name="prani",age=21,year="4th")