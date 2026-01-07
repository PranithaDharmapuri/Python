from functools import reduce


nums=[1,2,3,4,5]

def add(a,b):
    return a+b

def summation(func,nums):
    sum=nums[0]
    for n in nums[1:]:
        sum=func(sum,n)
    return sum

print(summation(add,nums))

# print(reduce(add,nums))