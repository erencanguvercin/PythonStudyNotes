from itertools import islice
from dataclasses import dataclass
liste = [1,2,3,4,5]

# liste burada bir Iterable yani üzerinde dolaşılabilen bir obje oluyor. Iterable bir obje olduğunuda dir ile ilgili objenin içerisindeki fonksiyonlara bakınca ve __iter__ isimli bir fonksiyona sahip olduğunu görünce anlayabiliriz. for döngüsü bizim adımıza Iterable bir objeden Iterator oluşturuyor.

iterator = iter(liste) #Iterable bir objeden manuel olarak iter metodunu kullanarak bir iterator oluşturuluyor.

# Next metodu ile daha önceden elde edilmiş iterator'ü parametre olarak verirsek ilgili Iterable objesinin elemanlarını tek tek verir.
print(next(iterator))
print(next(iterator))

sonuc = list(islice(liste,0,None,2)) # Burada itertools kütüphanesindeki islice metodu ile liste adındaki Iterable itemin içerisinde ilk indeksten son indekse kadar 2'şer olarak atlamalı bir liste hazırladık. islice metodu start ve stop indeksler için int veya None veri tipi alıyor. None veri tipini verince son indekse kadar ilerliyor.
print(sonuc)
   

# Iterable objesi üzerindeki elemanları yazdırmaya çalıştığımızda ve eleman sayısını aşmamıza rağmen yazdırmaya devam etmeye çalışırsak StopIteration hatası alırız. Bunu da try except bloğu ile ele alabiliriz.

iterator = iter(liste)
while True:
    try:
        element = next(iterator)
        print(element)
    except StopIteration:
        break
    
# Kendi isteiğimizle eğer bir Iterable sınıf vs. oluşturmak istediğimizde bu iterator işlemleri işimize yarayacak.

@dataclass
class MyNumbers:
    start:int
    stop:int
    def __iter__(self):
        return self
    def __next__(self):
        if self.start<=self.stop:
            x = self.start
            self.start+=1
            return x
        else:
            raise StopIteration
        
liste1 = MyNumbers(10,20)

# for x in list:
#     print(x)

myIter = iter(liste1)
while True:
    try:
        y = next(myIter)
        print(y)
    except StopIteration:
        break

print(list(islice(liste1,0,None,1)))