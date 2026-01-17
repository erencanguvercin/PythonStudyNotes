import random
print("Sayı tahmin oyununa hoş geldin....")
print("Amaç 1-100 arasındaki sayıyı verilen canlar tükenene kadar tahmin etmektir...")
print("Başlangıç puanınız 100'dür ve her yanlış denemede sahip olduğunuz can miktarına orantılı olarak bu puan düşecektir...")
can = int(input("Lütfen kaç cana sahip olduğunu belirtir misin: "))

sayi = random.randint(1,100)
puan = 100
deneme_puan = 100/can
i=0
while i<can:
    deneme_sayi=int(input(f"{i+1}. deneme için tahmin ettiğiniz sayıyı giriniz: "))
    if sayi< deneme_sayi:
        print("Daha düşük bir değer deneyiniz...")
        puan-=deneme_puan
        i+=1
        print(f"Puanınız: {puan:.2f} Kalan Hakkınız: {can-i}")
        continue
    elif sayi>deneme_sayi:
        print("Daha yüksek bir değer deneyiniz...")
        puan-=deneme_puan
        i+=1
        print(f"Puanınız: {puan:.2f} Kalan Hakkınız: {can-i}")
        continue
    else: 
        print(f"Doğru sayıyı buldunuz!!! Doğru sayı: {sayi} Sahip olduğunuz puan: {puan:.2f}")
        break
     
