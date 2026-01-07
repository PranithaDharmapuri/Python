nums=[1,[2,3],[4,5,6]]

listing=[]


def forloop(lisval):
    for val in lisval:
        listing.append(val)
        
for i in nums:
    if type(i)==int:
        listing.append(i)
    elif type(i)==list:
        forloop(i)

print(listing)
                
            