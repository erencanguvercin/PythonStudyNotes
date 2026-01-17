import datetime
import math
class Person:
    # Class Attiributes
    address = "no information"
    # Constructer Metod
    def __init__(self,name,year):
        #Object Attiributes
        self.name = name
        self.birthYear = year
    # instance methods
    def greeting(self):
        print("Merhaba Maceracı!!!")
    def calculateAge(self):
        print(f"Yaşınız {datetime.datetime.now().year-self.birthYear}")

p1 = Person(name="Eren",year=2000)

#updating
p1.name="Can"
p1.address = "İstanbul"
#Accessing object attiributes
print(f"name: {p1.name} year: {p1.birthYear} address: {p1.address}")

p1.greeting()
p1.calculateAge()

class Circle:
    pi = math.pi
    def __init__(self,yaricap=1):
        self.yaricap = yaricap
    def cevreHesap(self):
        return 2*self.pi*(self.yaricap**2)
    def alanHesap(self):
        return self.pi*(self.yaricap**2)
p2 = Circle(yaricap=3)


