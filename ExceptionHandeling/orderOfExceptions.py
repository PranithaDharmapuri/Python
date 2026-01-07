try:
    a=int(input("Enter value: "))
    b=int(input("Enter value: "))
    
    print(a/b)
    
except ValueError:
    print("error: ValueError")
    
except IndexError:
    print("error: Index out of range error")

# except ZeroDivisionError:
    # print("error: Divided by zero error")
    
except TypeError:
    print("Error: type error")
    
except Exception:
    print("Something went wrong")
    
else:
    print("Successful")
    
finally:
    print("End of the Program")