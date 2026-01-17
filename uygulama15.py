# Bankamatik Uygulaması


ErenHesap = {
    'ad':'Eren Can Güvercin',
    'hesapNo':'13245678',
    'bakiye': 3000,
    'ekHesap':2000
}
FilizHesap = {
    'ad':'Filiz Güvercin',
    'hesapNo':'12345678',
    'bakiye': 2000,
    'ekHesap':1000
}

def paraCek(hesap,miktar):
    print(f"Merhaba {hesap['ad']}")
    
    if hesap['bakiye']>=miktar:
        hesap['bakiye']-=miktar
        print("Paranızı alabilirsiniz...")
        bakiyeSorgula(hesap)
    else:
        toplam = hesap['bakiye'] + hesap['ekHesap']
        if toplam>=miktar:
            ekHesapKullanimi=input("Ek hesap kullanılsın mı? (e/h)")
            if ekHesapKullanimi=='e':
                ekHesapKullanilacakMiktar = miktar - hesap['bakiye']
                hesap['bakiye'] = 0
                hesap['ekHesap'] -= ekHesapKullanilacakMiktar
                print("Paranızı alabilirsiniz...")
                bakiyeSorgula(hesap)
            else:
                print(f"{hesap['hesapNo']} numaralı hesabınızda {hesap['bakiye']} bulunmaktadır.")
        else:
            print("Üzgünüz hesabınızdaki bakiye yetersizdir.")
            bakiyeSorgula(hesap)

def bakiyeSorgula(hesap):
    print(f"{hesap['hesapNo']} numaralı hesabınızda {hesap['bakiye']} TL bulunmaktadır. Ek hesap limitiniz ise {hesap['ekHesap']} TL bulunmaktadır.")
print("****************")
paraCek(ErenHesap,2000)
print("*******************")
bakiyeSorgula(FilizHesap)
print("*****************")
paraCek(FilizHesap,1000)