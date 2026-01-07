# # polymorphism with args

# class A:
#     def show(self,*args):
#         listing=[]
#         for n in args:
#             mul=n*2
#             listing.append(mul)
#         print(listing)
        
# class B:
#     def show(self,**kwargs):
#         for key,value in kwargs.items():
#             print(key,value)
          
# obj1=B()  
# dictionary={
#     "name":"pranitha",
#     "age":21,
#     "year":"4th year"
# }
# obj1.show(**dictionary)
# obj=A()
# lis=list(map(int, input("emter the details:").split(" ")))
# obj.show(*lis)

# # obj.show(5,6)

# # polymorphism with kwargs


# Method binding

class A:
    def show(self):
        print("hii")
        
obj=A()
print(obj.show)


class B:
    def show(self):
        print("hello",self)
        
print(B.show)