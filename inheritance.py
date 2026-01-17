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

class Person:
   name = "murtaza"

   @classmethod
   def changeName(cls,name):
        cls.name = name

p1 = Person() 
p1.changeName("murtaza")
print(Person.name)