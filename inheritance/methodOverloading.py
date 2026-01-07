class A:
    def add(self,*args):
        print(sum(args))

obj=A()

obj.add(1,2,3)


# Actually "args" can be any name lets take "mbbs", all that matters is that "*" infront of it and see if it works

class B:
    def add(self,*mbbs):
        print(sum(mbbs))
        
B.add(1,2,3,4,5)
B.add(1,2,3,4,5,6,7,8,9,10)

# *args is a tuple. Lets see it

class C:
    def add(a,*args):
        print(a, args)
         
C.add(10,11,23)
# *args is used to pass a variable number of positional arguments to a function and stores them as a tuple.

# unpacking *args

class D:
    def show(self,*args):
        print(args)
        
        
lis=[1,2,3,4]
object_of_D=D()

object_of_D.show(*lis)

# packing the args

class E:
    def show(self,*args):
        print(args)
obj=E()
obj.show(1,2,3,4,5)