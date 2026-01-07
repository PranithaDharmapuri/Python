try:
    a= int(input("enter the value: "))
    b= int(input("enter the value: "))
    print(f"Value of A: {a} \n Value of B: {b}")
except(ValueError,TypeError) as e:              #Invoked when the try block some runtime errors
    print(f"Error is : {e}")
else:                                           #Invoked when the try is executed completely
    print("Execution successful!")
finally:                                        #Invoked no matter try is executed or exception is raised
    print("execution ended")