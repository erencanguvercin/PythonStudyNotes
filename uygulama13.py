sayi = int(input("Asal olup olmadığını bulmak istediğiniz bir sayıyı giriniz: "))

i=2
while i<sayi:
    if sayi%i==0:
        print("Girdiğiniz sayı asal değildir...")
        break
    else:
        i+=1
if i==sayi:
    print("Girdiğiniz sayı asaldır...")
    
