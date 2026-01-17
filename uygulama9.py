class kullanci:
    isim: str
    yas : int
    egitim : str
    isEhliyet : bool

kullanicilar : kullanci = {}


def egitimKontrol(egitim: str, yas: int):
    isEhliyet = False
    if egitim == "Lise" or egitim == "Üniversite" and yas>=18:
        isEhliyet = True
        return isEhliyet
    else:
        return isEhliyet    

def kullaniciEkle() -> None: 
    isim = input("Lütfen isminizi giriniz: ")
    yas = int(input("Lütfen yaşınızı giriniz: "))
    egitim = input("Lütfen eğitim bilginizi giriniz: ")
    isEhliyet = egitimKontrol(egitim,yas)
    kullanicilar[isim] = {isim: [isim,yas,egitim,"Ehliyet Alabilir" if isEhliyet==True else "Ehliyet Alamaz"]}
    print(f"{kullanicilar[isim][isim][0]} isimli kullanıcı eklendi")
    
# kullaniciEkle()
# kullaniciEkle()
# print(kullanicilar)

class Ogrenci:
    isim: str
    yazili1: float
    yazili2: float
    sozlu: float
    ortalama: float
    notDegeri: str
    
ogrenciler:Ogrenci = {}

def ortalamaHesapla(yazili1: float, yazili2: float, sozlu: float) -> float:
    ortalama = (yazili1+yazili2+sozlu)/3
    return ortalama

def notBilgisiGoster(ortalama:float) -> str:
    if(ortalama<=24):
        return "0"
    elif(ortalama>=25 and ortalama<=44):
        return "1"
    elif(ortalama>=45 and ortalama<=54):
        return "2"
    elif(ortalama>=55 and ortalama<=69):
        return "3"
    elif(ortalama>=70 and ortalama<=84):
        return "4"
    elif(ortalama>=85 and ortalama<=100):
        return "5"
    else:
        return "Geçersiz değer"
    
def ogrenciEkle()->None:
    isim = input("Lütfen örenci ismini giriniz: ")
    yazili1 = float(input("Lütfen 1. yazılı notunuz giriniz: "))
    yazili2 = float(input("Lütfen 2. yazılı notunuz giriniz: "))
    sozlu = float(input("Lütfen sözlü notunuz giriniz: "))
    ortalama = ortalamaHesapla(yazili1,yazili2,sozlu)
    notDegeri = notBilgisiGoster(ortalama)
    ogrenciler = {isim:[isim,yazili1,yazili2,sozlu,ortalama,notDegeri]}
    print(f"{ogrenciler[isim][0]} isimli öğrenci bilgisi eklendi.")

#ogrenciEkle()


from datetime import datetime, timedelta


def aracBakimHesapla() -> None:
    #İstenilen formatta kullanıcıdan tarihi aldık.
    _date=input("Lütfen aracın trafiğe çıkış tarihini GG/AA/YYYY formatında giriniz: ")
    
    #Aldığımız tarihi istenilen formatta bir datetime objesine dönüştürdük.
    _castedDateObj= datetime.strptime(_date,"%d/%m/%Y").date()
    
    _day = _castedDateObj.day
    _month = _castedDateObj.month
    _year = _castedDateObj.year
    
    #Dönüştürülmüş datetime objesini istenilen formatta geri string objesine dönüştürdük.
    _castedDate = _castedDateObj.strftime("%d/%m/%Y")
    
    print(_day,_month,_year)

def aracBakimHesapla2() -> None:
    _date=input("Lütfen aracın trafiğe çıkış tarihini GG/AA/YYYY formatında giriniz: ")
    _date = _date.split("/")
    
    trafigeCikis = datetime(int(_date[0]),int(_date[1]),int(_date[2]))
    simdi = datetime.now()
    fark = trafigeCikis - simdi
    days = fark.days
    
    if days<=365:
        print("1. Servis Aralığı")
    elif days>365 and days<=365*2:
        print("2. Servis Aralığı")
    elif days>=365*2 and days<=365*3:
        print("3. Servis Aralığı")
    else:
        print("Hatalı Süre")
aracBakimHesapla2()

