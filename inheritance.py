class Car:
    @staticmethod
    def start():
        print("car is started")
    
    @staticmethod
    def stop():
        print("car is stopped")

class ToyotaCar(Car):
    def __init__(self,brand):
        self.brand= brand

class fortuner(ToyotaCar):
    def __init__(self, type):
        self.type = type

car1 = fortuner("diesel")
car1.stop()

class car:
    @staticmethod
    def start():
        print("car is started")

        @staticmethod
        def stop():
            print("car is stopped")

class Toyotacar(car):
    def __init__(self,brand):
        self.brand=brand
class Bmw (ToyotaCar):
    def __init__(self,type):
        self.type=type
car3=Bmw("diesel")    
car.start

class person:
   name = "murtaza"

class person:
    @classmethod
    def changename(cls,name):
        cls.name = name
p1 = person() 
p1.changename("murtaza")
print(p1.name)