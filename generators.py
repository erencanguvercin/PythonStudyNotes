import sys
import timeit
from typing import Generator
# Sadece ekranda değer görüntülemek için bellekte bir liste veya liste türevi bir obje tanımlamaktansa generator'lar kullanılabilir. Boşuna bellekte yer kaplamaya gerek olmayan durumlarda işlevseldir.
def cube():
    for i in range(100000):
        yield f"{i**3} " #yield anahtar kelimesi ile bir değer oluşturulur fakat bu değer bellek üzerinde saklanmaz. O sebeple oluşturulan değerlere tekrar ulaşılamaz.
        
# Print fonksiyonuna göre daha hızlı çalışan buffer sistemi. C++'daki yazıma benzettim ben. Büyük datalarda işe yarar.
for i in cube():
    sys.stdout.write(i)
    
# Aşağıda da print ve sys.stdout.write yöntemlerinin ne kadar zamanda çalıştığını göreceğiz.

kod_parcasi1 = """
def cube():
    for i in range(100000):
        yield f"{i**3} "
for i in cube():
    print(i)

"""

kod_parcasi2 = """
def cube():
    for i in range(100000):
        yield f"{i**3} "
for i in cube():
    sys.stdout.write(i)

"""

time1 = timeit.timeit(stmt=kod_parcasi1,number=1)
time2 = timeit.timeit(stmt=kod_parcasi2,number=1)

sys.stdout.write(f"\nKod Parçası 1: {time1:.5f} sürede çalıştı.\nKod Parçası 2: {time2:.5f} sürede çalıştı.")


# Normal parantez içerisine list compherison ile bir atama yapıldığında liste değişkeni bir generator objesi döndürür. 
liste = (x**3 for x in range(5))
print(liste)