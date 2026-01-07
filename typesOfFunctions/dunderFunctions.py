class A:
    def __add__(self,other):
        return "hello"
    
print(A()+A())