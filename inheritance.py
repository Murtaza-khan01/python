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