"""_
    🧠 1. Python’un özel metot algılama mekanizması

Python, nesneye yönelik programlama modelini tamamen özel metotlar (double underscore → “dunder”) üzerine inşa eder.
Bu metotları kendin çağırmazsın, Python belirli olaylar gerçekleştiğinde otomatik olarak çağırır.

Birkaç örnek:

Metot	Ne zaman otomatik çalışır	Örnek
__init__	Nesne oluşturulduğunda	m1 = Movie(...)
__str__	print(obj) veya str(obj) çağrıldığında	print(m1)
__len__	len(obj) çağrıldığında	len(m1)
__del__	Nesne silindiğinde / garbage collector tarafından toplandığında	del m1


Diğer özel metotları merak edersen tarayıcıya, "python special methods" yazarak bakabilirsin.
"""

myList = [1,2,3]
myString = "my string"

print(len(myList))
print(len(myString))
print(type(myList))
print(type(myString))


class Movie:
    def __init__(self,title,director,duration):
        self.title = title
        self.director = director
        self.duration = duration
        print("Movie is created")
    def __str__(self):
        return f"{self.title} by {self.director}"
    def __len__(self):
        return self.duration
    def __del__(self):
        print("The movie has been removed")

m1 = Movie("Baba","Eren",120)

print(type(m1))

# Bir class yazdırılmaya çalışıldığında arka tarafta __str__() fonksiyonu çalışır. Debug etme veya bilgilendirme için kullanılabilir. 
print(m1)
print(str(m1))
print(len(m1))

del m1

