def usalma(number):
    # two = usalma(2)
    # three = usalma(3)
    def inner(power):
        return number ** power
    return inner

two = usalma(2)
print(two(3))
print(usalma(2)(3))


def yetki_sorgula(page):
    def inner(role):
        if role == "Admin":
            return f"{role} rolü {page} sayfasına ulaşabilir."
        else:
            return f"{role} rolü {page} sayfasına ulaşamaz."
    return inner
user1 = yetki_sorgula("Product Edit")
print(user1("Admin"))
print(user1("User"))



def islem(islem_adi):
    def toplama(*args):
        toplam = 0
        for i in args:
            toplam += i
        return toplam
    def carpma(*args):
        carpim = 1
        for i in args:
            carpim *= i
        return carpim
    if islem_adi == "toplama":
        return toplama
    elif islem_adi == "carpma":
        return carpma
    else:
        raise TypeError("Girmiş olduğunuz işlem bulunmamaktadır.")
    
try:
    toplama = islem("toplama")(1,2,3,4,5)
    print(toplama)
    carpma = islem("carpma")(1,2,3,4,5,6,7)
    print(carpma)
    bolme = islem("bolme")
    print(bolme(1,2,3,4))
    
    
except Exception as e:
    print(e)