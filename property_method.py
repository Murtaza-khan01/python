class Student():
    def __init__(self,phy,chem,math):
        self.phy = phy
        self.chem = chem
        self.math = math

    @property
    def percentage(self):
        return str( (self.phy + self.chem+ self.math) /3)+ "%"

st1 = Student(90,90,28)
print(st1.percentage)

st1.chem=(80)
print(st1.percentage)


class student:
    def __init__(self,english ,math,science):
        self.english =english
        self.math = math
        self.science = science

    @property
    def percentage(self):
        return str((self.english+self.math+self.science) /3)+"%"
    
st1 =student(100,100,100)  
print(st1.percentage)