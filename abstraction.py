from abc import ABC, abstractmethod

class car(ABC):
    @abstractmethod
    def maxSpeed(self):
        pass
class Tesla(car):
    def maxSpeed(self):
        print("Max speed 322 km/h")
class Mercedes(car):
    def maxSpeed(self):
        print("Max speed 352 km/h")
class Volvo(car):
    def maxSpeed(self):
        print("Max speed 180 km/h")
class Audi(car):
    def maxSpeed(self):
        print("Max speed 331 km/h")

tesla = Tesla()
mercedes = Mercedes()
volvo = Volvo()
audi = Audi()
tesla.maxSpeed()
mercedes.maxSpeed()
volvo.maxSpeed()
audi.maxSpeed()

