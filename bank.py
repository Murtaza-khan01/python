class Account:
    def __init__(self,bal,acc):
        self.balance= bal
        self.account_no=acc

    def debit(self,amount):
        self.balance -= amount
        print("Rs.", amount, "was dabited")
        print("total amount =",self.get_balance())

    def credit(self,amount):
        self.balance+= amount
        print("Rs.",amount,"was credited")
        print("total amount =", self.get_balance())
    def get_balance(self):
        return self.balance

acc1 = Account(2000,12345)
acc1.debit(100)
acc1.credit(200)

class Accout:
    def __init__(self,bal,acc):
        self.balance=bal
        self.acc_no=acc


    def debit(self,amount):
        self.balance-=amount
        print("Rs",amount,"was dabit")
        print("totl amount=",self. get_balance())

    def  crediit(self,amount):
        self.balance+=amount
        print("Rs",amount,"was credit")
        print("total amount= ",self. get_balance())
    def get_balance(self):
        return self.balance
    acc1=Account(38888,3773)
    acc1.debit(1000)
    acc1.credit(400)

del acc1  ###delete an object from a class

class Bank:
    def __init__(self,acc_no,acc_pass):
        self.acc_no=acc_no
        self.__acc_pass=acc_pass   ####private 

acc1= Bank("1234","abc")
acc1.acc_no
print(acc1.acc_no)
acc1.acc_pass
print(acc1.acc_pass)

class Bank:
    def __init__(self,acc_no,acc_pass):
        self.acc_no=acc_no
        self.__acc_pass=acc_pass

s1= Bank("12,ab")
s1.acc_no
print(s1.acc_no)
s1.acc_pass
print(s1.acc_pass)