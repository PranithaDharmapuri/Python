# class AgeNotElgible(Exception):
#     pass

# try:
#     age=int(input("Enter your age: "))
    
#     if age<18:
#         raise AgeNotElgible("You are underaged!")
    
# except(TypeError,ValueError, AgeNotElgible) as e:
#     print("error: ",e)

class AgeNotEligible(Exception):
    pass

try:
    age=int(input("Enter you age: "))
    if age<18:
        raise AgeNotEligible("You are Underaged ")
    
except AgeNotEligible as e:
    print(e)