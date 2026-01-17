# with keyword'u scope oluşturma anahtar kelimesidir. Tıpkı C ailesindeki, java ve js dillerindeki { } süslü parantez içlerine benzer bir görevi vardır.

# Aşağıda açılan dosyayı file isimli değişkene atama yapıyoruz. file = open(...) ile eşdeğerdir. Bu şekilde yazdığımız da tekrar dosyayı kapatmamıza gerek yoktur. Zaten scope içerisindeki iş bittikten sonra otomatik olarak kapanacaktır.

with open("newFile.txt","r",encoding="utf-8") as file:
    content = file.read()
    print(content)
    # seek() fonksiyonu imlecin hangi konuma gitmesini karar verdiğimiz fonksiyondur. Okuma işlemi sonucu en sona yerleşen imleci en başa getirdik.
    file.seek(0)
    # tell() fonksiyonu bize imlecin o anki konumunu verir.
    print(file.tell())
    content2 = file.read()
    print(content2)