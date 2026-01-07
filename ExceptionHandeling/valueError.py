try:
    a=int(input("Enter the value: "))
    b=20
    print(f" Answer: {a+b}")
    
except ValueError as e:
    print("error: ",e)