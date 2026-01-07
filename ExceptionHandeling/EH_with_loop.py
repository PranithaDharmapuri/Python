while True:
    try:
        a=int(input("Enter: "))
        b=int(input("Enter: "))
        print(a,b)
        break
    except(ValueError,TypeError) as e:
        print("error: ",e)
        print("Enter Valid input again!")
    finally:
        print("Finally block executed")