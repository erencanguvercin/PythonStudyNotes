def kelimeGoster(kelime,adet):
    print(kelime * adet)
    
kelime=input("Lütfen ekrana bastırmak istediğiniz kelimeyi giriniz: ")
adet=int(input("Bu kelimeyi kaç defa ekrana bastırmak istediğinizi belirtiniz: "))

kelimeGoster(kelime,adet)


def listCevir(*params):
    return list(params)

print(listCevir(1,2,3,4,5,6,7,9))

def asalBul(sayi1,sayi2):
    asalList = []
    if(sayi1>sayi2):
        while sayi2<sayi1:
            i=2
            while i<sayi2:
                if sayi2%i==0:
                    break
                else:
                    i+=1
                    continue
            
            if sayi2==i:
                asalList.append(sayi2)
            sayi2+=1
        print(asalList)
    elif (sayi1<sayi2):
        while sayi1<sayi2:
            i=2
            while i<sayi1:
                if sayi1%i==0:
                    break
                else:
                    i+=1
                    continue
            
            if sayi1==i:
                asalList.append(sayi1)
            sayi1+=1
                        
                
        print(asalList)
    else:
        print("Girdiğiniz sayılar farklı olmalıdır.")
        
sayi1= int(input("Lütfen aralarındaki asal sayıları bulmak istediğiniz ilk sayıyı giriniz: "))
sayi2= int(input("Lütfen aralarındaki asal sayıları bulmak istediğiniz ikinci sayıyı giriniz: "))
asalBul(sayi1,sayi2)


def tamBol(sayi):
    i=1
    bolenList = []
    while i<=sayi:
        if sayi%i==0:
            bolenList.append(i)
            i+=1
            continue
        else:
            i+=1
            continue
    return bolenList

sayi = int(input("Bölenlerini görmek istediğiniz sayıyı giriniz: "))
print(tamBol(sayi))