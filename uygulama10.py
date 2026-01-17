sayilar = [1,3,5,7,9,12,19,21]
toplam = 0
uc_katlari = []
tek_kare = []
for i in sayilar:
    if i%3==0:
        uc_katlari.append(i)
    if i%2==1:
        tek_kare.append(i**2)
    toplam += i
print(uc_katlari)
print(toplam)
print(tek_kare)

sehirler = ["kocaeli","istanbul","ankara","izmir","rize"]
en_fazla_5_sehirler = []
for i in sehirler:
    if len(i)<=5:
        en_fazla_5_sehirler.append(i)
print(en_fazla_5_sehirler)

urunler = [
    {'name':'samsung S6','price':3000},
    {'name':'samsung S7','price':4000},
    {'name':'samsung S8','price':5000},
    {'name':'samsung S9','price':6000},
    {'name':'samsung S10','price':7000}
]
fiyat_toplam = 0
en_fazla_5000_urunler=[]
for i in urunler:
    fiyat_toplam+=i["price"]
    if i['price']<=5000:
        en_fazla_5000_urunler.append(i)

print(fiyat_toplam)
print(en_fazla_5000_urunler)