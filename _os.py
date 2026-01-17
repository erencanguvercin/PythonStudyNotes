import os

# os modülü genellikle bize işlem sistemi ile ilgili bilgiler sunar. Klasör ve dosyalarla alakalı işlemler yapılabilir.

result = os.name # name özelliği kullanılan cihazın hangi işletim sistemini kullandığını belirtir.

result = os.getcwd() # getcwd fonksiyonu bize ilgili dosyanın hangi klasörün altında bulunur bilgisini verir.

os.mkdir("NewFolder") # Aynı dizin içerisinde ismi verilen klasörü oluşturmaya yarar mkdir fonksiyonu.

os.makedirs("newdirectory/yeniklasor") # makedirs fonksiyonu iç içe klasör oluşturmamıza olanak sağlar.

os.chdir('C:\\Users\\msi') # chdir (change directory) bulunduğumuz dosya dizinini istenilen dosya dizinine değiştirmeye yarar. Sadece .. konulursa terminaldeki gibi bir üst dizine geçer. (..\\..) ile iki üst dizine geçilebilir.

os.listdir("C:\\Users\\msi\\Desktop") # listdir fonksiyonu ile ilgili dizindeki bütün klasör ve dosyalar listelenir.

os.rename("newdirectory","NewDirectory") # rename fonksiyonu ile ilk parametre eski ikinci parametre yeni klasör ismi olacak şekilde bir dosyanın ismini değiştirebiliriz.

os.rmdir("newdirectory") # rmdir (Remove Directory) fonksiyonu ile bir klasörü silebiliriz.
os.removedirs("newdirectory\\newdirectory") # removedirs fonksiyonu ile dizin şeklinde verdiğimiz klasörü de silebiliriz.
result = os.getcwd()
print(result)

result = os.listdir("C:\\Users\\msi\\Desktop\\PythonTakilmaca")
for i in result:
    if i.endswith(".py"):
        print(i)
    else:
        continue

result = os.stat("_os.py") # stat fonksiyonu ilgili dosya hakkında bilgiler verir. Bazıları st_size -> Dosyanın Byte cinsinden büyüklüğü, st_atime -> Dosyaya en son ne zaman erişildiğinin bilgisini saniye bazında veriyor. datetime modülündeki fromtimestamp metoduyla anlamlı hale sonra getirilebilir, st_mtime son değiştirilme tarihidir ve st_atime için uygulanan işlem bunun için de uygulanmalıdır. st_ctime ise dosyanın oluşturulma zamanıdır.
result = result.st_size/1024 # Byte cinsinden olduğu için


os.system("notepad.exe") # system fonksiyonu ile istediğimiz bir uygulamayı açabiliriz.

result = os.path.abspath("_os.py") # os modülünün içerisinde bulunan path class'ına ait abspath fonksiyonu ilgili dosyanın tam konumunu verir.
result = os.path.dirname("C:\\Users\\msi\\Desktop\\PythonTakilmaca\\_os.py") # dirname fonksiyonu ilgili dosyanın bulunduğu klasörün tam yolunu verir.

result = os.path.dirname(os.path.abspath("_os.py")) # Dizinini bilmediğimiz dosyanın dizinini buldu ve ardından tam dosya yolunu result değişkeninin içine attı.

result = os.path.exists("_os.py") # İlgili dizinde aranan dosyanın var olup olmadığını True veya False şeklinde döndürür. Aynı şekilde bir klasörün var olup olmadığını da sorgulayabiliriz.

result = os.path.isdir("C:\\Users\\msi\\Desktop\\PythonTakilmaca") # Verilen dizinin bir klasör olup olmadığını sorgular.
result = os.path.isfile("_os.py") # Verilen dizinin bir dosya olup olmadığını sorgular.

result = os.path.join("C:\\","deneme","deneme") # Dizinleri birbiri ardına ekleyerek tek bir yol oluşturur. Fakat exists fonksiyonu ile sorguladığınızda klasörler olmadığı için False döner. Yani kısacası tek amacı dizinleri birleştirmektir.

result = os.path.split("C:\\deneme") # join fonksiyonunun tam tersi işlem yapar. Dizinleri böler ve bize tuple döner.
result = os.path.splitext("_os.py") # splitext fonksiyonu ise ulaştığımız bir dosyanın ismi ile uzantısını böler ve tuple döner.