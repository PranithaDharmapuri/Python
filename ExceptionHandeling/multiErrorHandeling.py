try:
    a= int(input("Enter the value: "))
    b=int(input("Enter the next value: "))
    c=input("enter the next value: ")
    print(f"Answere is :{a+b}")
    print(f"Answere is :{c+b}")
    
    
except(ValueError,TypeError) as e:
    print(f"Error : {e}")
    
else:
    print("Addition Successful!")