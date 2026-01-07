from typing import List

data={
    "IT":{
        "CSE":"Python",
        "ECE":"Communication"
    }
}
listing=[]
class DictToList:
    def Listing(self,data: dict)->List[str]:
        for key,value in data.items():
            element=key
            for key,value in value.items():
                element=element+"."+str(key)
                element=element+"."+str(value)
            listing.append(element)
        return listing    
        
        
obj=DictToList()
res=obj.Listing(data)
print(res) 