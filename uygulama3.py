


brands = ["Bmw","Mercedes","Opel","Mazda"]
print(len(brands))
print(brands[0]+" "+brands[-1])
brands[brands.index("Mazda")]="Toyota"
print(brands)
print("Mercedes" in brands)
print(brands[-2])
print(brands[0:3])
brands[-2:] = ['Toyota',"Renault"]
brands = brands + ["Audi","Nissan"]
#brands.pop()
del brands[-1]
print(brands)
