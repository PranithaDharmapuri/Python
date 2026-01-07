nums=[1,2,3,4,5,6]

def calculate(x):
    return x%2==0

# def evaluate(func,nums):
#     result=[]
#     for i in nums:
#         if func(i):
#          result.append(i)
        
#     return result   

# res=evaluate(calculate,nums)

# print(res)

print(list(filter(calculate,nums)))