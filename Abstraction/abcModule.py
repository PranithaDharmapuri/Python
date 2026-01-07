# class Switch():
#     def turn_on(self):
#         pass
    
# class Fan(Switch):
#     def turn_on(self):
#         print("Fan is on")
    
# class AC(Switch):
#     def turn_on(self):
#         print("AC is on")
    
# def press_switch(object):
#     object.turn_on()
    
# press_switch(Fan())

# ABC Module Abstraction

from abc import ABC, abstractmethod

class Switch(ABC):
    @abstractmethod     #This annotation makes it compulsory to implement this method in every child class
    def turn_on(self):
        print("in abc class")
    
class Fan(Switch):
    def turn_on(self):
        super().turn_on()
        print("Fan turned ON")

def press_switch(device):
    device.turn_on()

fan=Fan()
print(Fan.mro())
press_switch(fan)