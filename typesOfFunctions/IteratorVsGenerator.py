# Iterator function | Must write everything manually


class Count():
    def __init__(self, max):
        self.max=max
        self.current=1
        
    def __iter__(self):
        return self
    def __next__(self):
        if self.current<=self.max:
            val=self.current
            self.current+=1
            return val
        else:
            raise StopIteration
        
obj=Count(20)

print(next(obj))
print(next(obj))
print(next(obj))

# Generator function

def count(max):
    n=1
    while n<= max :
        yield n
        n+=1
        
for i in count(4):
    print(i)