# generator function is the special type of function that returns the values one at ot a time only when needed, instead of returning all values at once
# It uses the keyword yeild instead of return.

# normal function || Uses return | executes completely | stores all results in memory 

def number():
    print("Normal function start")
    return [1,2,3]

print(number())
print("Normal function end")

# generator Function || uses yield | Pauses execution | producec values one by one

def numbers():
    yield 1
    yield 2
    yield 3
    
gen=numbers()
print(gen)      # We can get the values by using "next()" method
print(next(gen))
print(next(gen))


# generator function using for loop

def nums():
    yield 19
    yield 36
    
for n in nums():
    print(n)
    
    
gen=nums()
print(sum(gen))


# fibonacci sequence printing using generator function

genatrator=()