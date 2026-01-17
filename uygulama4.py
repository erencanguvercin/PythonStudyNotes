names = ["Ali","Yağmur","Hakan","Deniz"]
years = [1998, 2000, 1998, 1987]

names.append("Cenk")
print(names)
names.insert(0,"Sena")
print(names)
print(names.index("Deniz"))
names.remove("Deniz")
print(names)
print("Ali" in names)
print(sorted(names))
print(sorted(years, reverse=True))
stri = "Chevrolet,Dacia".split(',')
print(stri)
print(f"En Büyük: {sorted(years)[-1]}, En Küçük: {sorted(years)[0]}")
print(years.count(1998))
years.clear()
print(years)
liste = []
liste.append(input("Lütfen 1. Markayı Giriniz: "))
liste.append(input("Lütfen 2. Markayı Giriniz: "))
liste.append(input("Lütfen 3. Markayı Giriniz: "))
print(liste)