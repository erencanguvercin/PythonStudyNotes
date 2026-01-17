from typing import TypedDict, Dict

class OgrenciBilgiler(TypedDict):
    ad: str
    soyad: str
    telefon: str

ogrenciler: Dict[str,OgrenciBilgiler] = {}

def ogrenciEkle() -> None:
    if no.isalpha():
        print("Lütfen geçerli bir değer giriniz.")
        return None
    no: str = input("Lütfen öğrenci numaranızı giriniz: ")
    ad: str = input("Lütfen adınızı giriniz: ")
    soyad: str = input("Lütfen soyadınızı giriniz: ")
    telefon: str = input("Lütfen telefon numaranızı giriniz: ")
    ogrenciler[no] = {"ad":ad , "soyad": soyad, "telefon":telefon}
    
def bilgiGoster(no:str) -> None:
    try:
        if no.isalpha():
            print("Lütfen geçerli bir değer giriniz.")
            return None
        print(f"İlgili öğrencinin adı: {ogrenciler[no]['ad']} soyadı: {ogrenciler[no]['soyad']} telefon numarası: {ogrenciler[no]['telefon']}")
    except KeyError:
        print(f"{no} numaralı öğrenci listede bulunamadı.")
        return None
    except Exception:
        print("Herhangi bir sebepten dolayı hata oluştu.")
    

bilgiGoster(input("Lütfen bilgisini görmek istediğiniz öğrencinin okul numarasını giriniz: "))