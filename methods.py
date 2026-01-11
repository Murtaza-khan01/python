class Student():
    school_name ="khyber"
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
    def get_avg(self):
        sum =0
        for val in self.marks:
            sum += val
        print("hi", self.name , "your avg score is:", sum/3)

s1= Student("mubeen", [90,91,93])

print(s1.name)