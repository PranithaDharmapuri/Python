try:
    a=int(input("Enter your age: "))
    
    if a<18:
        raise ValueError("Your age is less! Can't allow.")
    
    print("you are allowed.")
    
except(ValueError,TypeError) as e:
    print(f"Error: {e}")