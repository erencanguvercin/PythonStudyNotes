# Inheritance (Kalıtım): Miras Alma

# Person => name, lastname, age, eat(), drink(), run()

# Student(Person), Teacher(Person)


# Animal => Dog(Animal), Cat(Animal)

class Person:
    def __init__(self,fname,lname):
        self.firstName = fname
        self.lastName = lname
        print("Person created")
    def who_am_i(self):
        print(f"I am a person")
    def eat(self):
        print("I am eating")
    def drink(self):
        print("I am drinking")
    def run(self):
        print("I am running")        
class Student(Person):
    def __init__(self,fname,lname,number):
        Person.__init__(self,fname,lname)
        self.studentNumber = number
        print("Student created")
    # Override
    def who_am_i(self):
        print("I am a student")
    def sayHello(self):
        print(f"Hello I am {self.firstName} {self.lastName}")
class Manager(Person):
    def __init__(self,fname,lname):
        Person.__init__(self,fname,lname)
        print("Manager created")

class Teacher(Person):
    def __init__(self, fname, lname,branch):
        
        # super class'ı kalıtım alınan class'ı temsil eder. Ardından kalıtım alınan class'ın yapıcı metodunda tekrar self parametresi vermeye gerek kalmaz. Gereken diğer parametreleri vermek yeterlidir.
        super().__init__(fname,lname)
        # self.teacherBranch --> self bulunulan class'ın teacherBrand adında bir tutulmak istenilen değer için oluşturulan değişkeni temsil eder. 
        self.teacherBranch = branch
    def who_am_i(self):
        print(f"I am a {self.teacherBranch} teacher")
        

# Yukarıdaki örnekte Student class'ına ait yapıcı metot Person class'ından gelen yapıcı metodu ezmiştir. Manager class'ında ise bu metotu ezdirmeyip hem miras alınan Person class'ına ait yapıcı metot hem de Manager class'ının kendi yapıcı metodu çalıştırılmıştır.

# Manager class'ında Person class'ındaki gibi firstName ve lastName değişkenlerinde değerler tutmamıza gerek yok. Çünkü zaten Manager class'ı Person class'ından kalıtım alıyor. Onun yerine Manager class'ı oluşturulurken yapıcı metot yardımıyla bir firstName ve lastName değerleri almak ve sonrasında Person class'ının yapıcı metodu da Manager class'ının içerisinde çalıştırılırken bu yapıcı metoda bu değerleri göndermek. Gönderilen bu değerler Person class'ının yapıcı metodundaki değişkenlere atanıp işleme alınacaktır.

p1 = Person("Eren","Can")
s1 = Student("Eren","Can",1256)
m1 = Manager("Eren","Can")
t1 = Teacher("Eren","Can","Math")

p1.who_am_i()
s1.who_am_i()
s1.sayHello()
t1.who_am_i()