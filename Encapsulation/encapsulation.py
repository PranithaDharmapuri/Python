class A:
    def __init__(self,marks):
        self.__marks=marks
        
    def set_marks(self,marks):
        if 0<=marks<=100:
            self.__marks=marks
        else:
            print("Invalid Marks!")
            
    def get_marks(self):
        return self.__marks
    
s = A(80)
print(s.get_marks()) 
