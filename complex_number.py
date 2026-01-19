class complex():
    def __init__(self,real,img):
        self.real = real
        self.img = img

    def ShowNumber(self):
        print(self.real,"i +",self.img,"j")


num1 = complex(1,4)
num1.ShowNumber()

num2 = complex(2,9)
num2.ShowNumber()