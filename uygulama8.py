def betweenZeroAndHundred(x: int | float) -> bool:
    if(x<100 and x>=0):
        return True
    else:
        return False
    
# num = int(input("Bir sayı giriniz: "))

# print(f"Girdiğiniz sayı: {num} ------ 0 ile 100'ün "+("arasındadır." if betweenZeroAndHundred(num) else "arasında değildir."))

def positiveEvenOrNot(x:int) -> bool:
    if(x>0 and x%2==0):
        return True
    else:
        return False
    
# num = int(input("Bir sayı giriniz: "))

# print(f"Girdiğiniz sayı: {num} ------ pozitif ve çift bir "+("sayıdır." if positiveEvenOrNot(num) else "sayı değildir."))

def comparisonThreeNumbers() -> list:
    num1 = int(input("Listeye ilk sayıyı ekleyiniz: "))
    num2 = int(input("Listeye ikinci sayıyı ekleyiniz: "))
    num3 = int(input("Listeye üçüncü sayıyı ekleyiniz: "))

    numbers = [num1,num2,num3]
    numbers.sort(reverse=True)
    return numbers

# sortedNumbers = comparisonThreeNumbers()
# print(f"{sortedNumbers[0]}>{sortedNumbers[1]}>{sortedNumbers[2]}")

def calculateAveragePoint(visa1: float, visa2: float, final:float) -> tuple:
    visa1 = visa1 * 0.3
    visa2 = visa2 * 0.3
    final = final * 0.4
    sum = visa1 + visa2 + final
    if((sum>=50 and final>=50) or final>=70):
        return sum,True
    else:
        return sum,False
    
# visa1 = float(input("Lütfen 1. vize notunuzu giriniz: "))
# visa2 = float(input("Lütfen 2. vize notunuzu giriniz: "))
# final = float(input("Lütfen final notunuzu giriniz: "))

# if(visa1 > 100 or visa2 > 100 or final > 100):
#     print("Lütfen geçerli değerler giriniz (Girdiğiniz bir değer 100'ün üzerinde olamaz)")
# else:
#     print(f"Dönem sonu ortalamanız: {calculateAveragePoint(visa1,visa2,final)[0]:.2f} "+ ("geçtiniz." if calculateAveragePoint(visa1,visa2,final)[1] else "kaldınız."))

class kisiBilgileri(dict):
    ad: str
    kilo: float
    boy: float
    

kisiler : kisiBilgileri = {}

def indeksHesapla(kilo: float, boy: float) -> float:
    indeks = kilo / (boy ** 2)
    return indeks
def grupBelirle(indeks:float) -> str:
    if(indeks>0 and indeks<=18.4):
        return "Zayıf"
    elif(indeks>=18.5 and indeks<=24.9):
        return "Normal"
    elif(indeks>=25.0 and indeks<=29.9):
        return "Fazla Kilolu"
    elif(indeks>=30.0 and indeks<=34.9):
        return "Şişman (Obez)"
    else:
        return "Geçersiz İndeks Değeri"
def kisiEkle() -> str:
    ad = input("Lütfen adınızı giriniz: ")
    kilo = float(input("Lütfen kilonuzu giriniz: "))
    boy = float(input("Lütfen boyunuzu giriniz: "))
    indeks = indeksHesapla(kilo,boy)
    grup = grupBelirle(indeks)
    kisiler[ad] = {ad:[ad,kilo,boy,indeks,grup]}
    print(f"{kisiler[ad][ad][0]} kişisi listeye eklendi.")

kisiEkle()
kisiEkle()
print(kisiler)    