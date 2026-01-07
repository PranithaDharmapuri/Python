def doubleNum(x):
    return x*2

nums=[1,2,3,4,5]


# // WithOut Internal Higher Order Functions //
# def doublingNums(func, nums):
#     result=[]
#     for n in nums:
#         result.append(func(n))
#     return result

# res = doublingNums(doubleNum,nums)
# print(res)


# // With Internal Higher Order function (Map Function) // 

print(list(map(doubleNum,nums)))
    
    
