# Dosya açmak ve oluşturmak için open() fonksiyonu kullanılır.
# Kullanımı: open(dosya_adi,dosya_erişim_modu)
# dosya_erişim_modu => dosyayı hangi amaçla açtığımızı belirtir.

# "w": (Write) yazma modu. Dosyayı konumda oluşturur. Dosya varsa içreisindeki bilgiler silinir ve yeniden ekleme yapılır.

# file = open("newFile.txt","w",encoding="utf-8")
# file = open("C:/Users/Msi/Desktop/PythonTakilmaca/newFile.txt","w",encoding="utf-8")
# file.close()

# file = open("newFile.txt","w",encoding="utf-8")
# file.write("Eren Can Güvercin")
# file.close()


# "a": (Append) ekleme. Dosya konumda yoksa oluşturur. İçerik silinmez var olan içeriğin sonuna ekleme yapar.

# file = open("newFile.txt","a",encoding="utf-8")
# file.writelines(["Eren Can Güvercin","Filiz Güvercin","Fazilet Eren"])
# file.close()


# "x": (Create) oluşturma. Dosya zaten varsa hata verir.

# file = open("newFile.txt","x",encoding="utf-8")

# "r": (Read) okuma. varsayılan. dosya komnumda yoksa hata verir.

