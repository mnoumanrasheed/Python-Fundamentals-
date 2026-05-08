class Student:
    name="Nouman"
s=Student()
print(s.name)
#basic concept 
class Car:
    colour="Blue"
    brand="toyota"
c=Car()
print(c.colour)
print(c.brand)
#constructors 
class Uni:
    def __init__(self,name=None,age=None,grade=None) 
        self.name=name
        self.age=age
        self.grade=grade
        print("admsiion granted")

st=Uni(name="Nouman",age=13,grade="A")
print(st.name,st.age,st.grade)
st1=Uni(name="nouman")
print(st1.name)
# clases and objects 
class Students:
    def welcome(self,na):
        print('welcome',na)
s2=Students()
s2.welcome('ali')
#create programe that recieve name and marks of 3 subjects using constructor 
class Hub:
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
    def avr(self):
        sum=0
        for val in self.marks:
            sum+=val
        print('avr',sum/3)
    @staticmethod #for no arguments require we use this line in a class 
    def hello():
        print("Hello World")
h=Hub('Nomi',[99,98,97])
print(h.name,h.marks)
h.avr()
h.hello()
#Abstraction ( means hide unnecesary information)
class Abst:
    def __init__(self):
        self.brk=False
        self.accelator=False
    def car_strt(self):
        self.brk=True
        self.accelator=True
        print("car is starting")
car1=Abst()
car1.car_strt()
#encapsulation
class Bank():
    def __init__(self, balance, account):
        self.balance=balance 
        self.account=account
    def debit(self,amount):
        
        self.balance -=amount
        print("total balance after widthdraw is",amount)
        print(self.get_balance())
    def credit(self,amount):
       
        self.balance+=amount
        print("total balace after credit ",amount)
        print(self.get_balance())
    def get_balance(self):
        return self.balance 
b=Bank(1000,1234)
print(b.account)
print(b.balance)
b.debit(400)
print("next question")
#private key word (__) this is used for private 
class Person:
    def __hello(self): 
        print("hello World")
    def welcome(self):
        self.__hello()
p=Person()
print(p.welcome())
#Inheritance
#multi level inheritance 
class vehicle:# parent class 
    @staticmethod
    def start():
        print("car staring")
    @staticmethod
    def stop():
        print("car stop ")
class toyota(vehicle):
    def __init__(self,name):
        self.name=name
        super().start()# super word is used for acessing the parent method 
v=toyota("toyota car ")
print(v.name)
print(v.stop())
#mutiple inheritance
class A:
    v="welcome to class a"
class B:
    b="welcomw to class B "
class C(A,B):
    c="welcome to class c "
obj=C()
print(obj.b)
print(obj.c)
print(obj.v)   
#class method is used to change the class attribute 
# in class funtion 
class Person:
    name="Ali"
    @classmethod
    def changename(cls,name):
        cls.name=name 
ob=Person()
ob.changename("NOuman")
print(ob.name)  
print(Person.name)
# property decorator for cahnging the value and calculatio 
class Marks:
    def __init__(self,phy,chem,bio):
        self.phy=phy
        self.chem=chem
        self.bio=bio
    @property
    def percentage(self):
        return str((self.phy+self.chem+self.bio)/3)
m=Marks(98,67,54)
print(m.percentage)
m.phy=86
print(m.percentage)
#polymorphism
class Complex:
    def __init__(self,real,img):
        self.real=real
        self.img=img
    def show(self):
        print(self.real,"i +",self.img,"j")
    def __add__(self,num2):
        newreal=self.real+num2.real
        newimg=self.img+num2.img
        return Complex(newreal,newimg)

c=Complex(1,3)
c.show()
c2=Complex(8,3)
c2.show()
num3=c+c2
num3.show()
