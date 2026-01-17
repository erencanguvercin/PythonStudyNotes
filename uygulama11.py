sayilar = [1,3,5,7,9,12,19,21]
i=0
while i<len(sayilar):
    print(sayilar[i])
    i+=1
    
#baslangic = int(input("Lütfen başlangıç değerini giriniz: "))
#bitis = int(input("Lütfen bitiş değerini giriniz: "))

# while baslangic<=bitis:
#     if baslangic%2==1:
#         print(baslangic)
#     baslangic+=1

baslangic = 100
while baslangic>=0:
    print(baslangic)
    baslangic-=1

baslangic = 0
degerler=[]
while baslangic<5:
    sayi=int(input(f"Lütfen {baslangic+1}. sayıyı giriniz: "))
    degerler.append(sayi)
    baslangic+=1
i=0
while i<len(degerler):
    print(degerler[i])
    i+=1
    

urun_sayisi = int(input("Lütfen kaç adet ürün girişi yapmak istediğinizi belirtiniz: "))
i=0
urunler = {}

while i<urun_sayisi:
    urunler[i] = {"name":input(f"Lütfen {i+1}. ürünün ismini giriniz: "),"price":int(input(f"Lütfen {i+1}. ürünün fiyatını giriniz: "))}
    i+=1
i=0
while i<len(urunler):
    print(urunler[i])
    i+=1 
