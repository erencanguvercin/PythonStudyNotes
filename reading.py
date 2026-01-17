# try:
#     file=open("newFile.txt","r",encoding="utf-8")
#     print(file)
# except FileNotFoundError:
#     print("Okumaya çalıştığını ilgili dizinde bulunmamaktadır.")
# finally:
#     print("Dosya Kapandı")
#     file.close()
    
file = open("newFile.txt","r",encoding="utf-8")

# for döngüsü

# for i in file:
#     print(i,end="")
    
    
# read() fonksiyonu

# content1 = file.read()
# print("İçerik 1: ")
# print(content1)

# read() fonksiyonu tüm içeriği ele alır. En sonunda cursor(yani imleç) içeriğin en sonuna geldiği için tekrar okuma yapıldığında okunacak içerik bulunamaz ve boş döner. Dosyayı kapatıp açtıktan sonra imleç en başa döner.

# print("İçerik 2: ")
# content2 = file.read()
# print(content2)
# file.close()

# file = open("newFile.txt","r",encoding="utf-8")

# # Dosya yeni açıldı imleç en başta size parametresine 4 değeri verildi. En baştan 4 (byte) karakter okudu.

# content1 = file.read(4)

# # Ardından okumaya devam edildi ve bir 4 karakter (byte) daha okundu.

# content2 = file.read(4)

# print(content1)
# print(content2)

# readline fonksiyonu

# file = open("newFile.txt","r",encoding="utf-8")

# content = file.readline() # Bu fonksiyon ile her kullanımda içerikten bir satır okunur.

# readlines() fonksiyonu



# readlines() fonksiyonu içeriğin her bir satırını liste elemanı alarak bir liste döndürür. Her satır sonunda da \n eklenir.

# liste = file.readlines()
# print(liste)
# print(liste[0])
# print(liste[1])
# print(liste[2])

file.close()