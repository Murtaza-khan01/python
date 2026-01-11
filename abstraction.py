class Car:
    def __init__(self):
        self.clutch= False
        self.brk=False
        self.acc= False

    def start(self):
        self.clutch=True
        self.acc = True
        self.brk=True
        print("car is started")

c1=Car()
c1.start()
