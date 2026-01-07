from abc import ABC,abstractmethod

class Vehicle(ABC):
    @abstractmethod
    def start(self):
        print("in Cehicle class")
    
class Car(Vehicle):
    def start(self):
        print("car started with key!")
        
class Bike(Vehicle):
    def start(self):
        print("Bike started with a kick! ")
        
        
def starting_vehicle(vehicle: Vehicle):
    vehicle.start()
    
starting_vehicle(Car())