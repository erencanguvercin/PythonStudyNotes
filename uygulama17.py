import re
liste = ["1","2","5a","10b","abc"]
sayisal = []

def checkSayisal(liste):
    for i in liste:
        if re.search("[0-9]",i):
            print(i)
            sayisal.append(i)
        else:
            raise Exception(f"Listedeki {i} ifadesi sayısal değer içermiyor.")
    
try:
    checkSayisal(liste)
except Exception as e:
    print(e)
finally:
    print(sayisal)
while True:
    value = input("Lütfen bir değer giriniz: ")
    if value == "q":
        break
    # Bu pattern digit yani rakam olmayan durumları ifade
    if not re.search("[^0-9]",value):
        continue
    else:
        e = Exception("Lütfen sayısal bir değer giriniz")
        print(e)
            
password = input("Parolanızı giriniz: ")

if re.search("[çÇğĞıİöÖşŞüÜ]",password):
    e = Exception("Lütfen parolanızda Türkçe karakter kullanmayınız.")
    print(e)
else:
    print(f"Parolanız başarıyla oluşturuldıu: {password}")