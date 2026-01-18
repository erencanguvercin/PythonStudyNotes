html_doc = """


<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>İlk Web Sayfam</title>
</head>
<body>
    
    <h1 id="header"> Python Kursu </h1>
    <div class="grup1">
        <h2> Programlama </h2>
        <ul>
            <li> Menü 1 </li>
            <li> Menü 2 </li>
            <li> Menü 3 </li>
        </ul>
    </div>
    <div class="grup2">
        <h2> Modüller </h2>
        <ul>
            <li> Menü 1 </li>
            <li> Menü 2 </li>
            <li> Menü 3 </li>
        </ul>
    </div>
    <div class="grup3">
        <h2> Django </h2>
        <ul>
            <li> Menü 1 </li>
            <li> Menü 2 </li>
            <li> Menü 3 </li>
        </ul>
    </div>
    <img src="fred.jpg" alt="">
    <a href="http://example1.com/elsie" class="sister" id="link1">Elsie</a>
    <a href="http://example2.com/elsie" class="sister" id="link1">Elsie</a>
    <a href="http://example3.com/elsie" class="sister" id="link1">Elsie</a>
</body>
</html>



"""

from bs4 import BeautifulSoup

#BeautifulSoup ögesi bizden bir markup istiyor yani üzerinde işlem yapacağım html kodunu string veri tipinde içerecek bir kod parçası. Features ise hangi platformda işlem yapacağımız parser'a ihtiyacımız olduğunu belirtmemizi istiyor. Bir HTML kodunu parse edeceğimiz dönüştüreceğimiz ve üzerinde işlem yapacağımız için "html.parser" yazdık. Başka hangi platformlarda parse yapılabildiğini merak ediyorsanız features değişkeninin açıklamasına bakabilirsiniz.

soup = BeautifulSoup(markup=html_doc,features="html.parser")

# prettify fonksiyonu ile bize bir doküman karışık olarak verilse bile düzeltilmiş veya gruplanmış olarak gelir. Şöyle düşünelim verilen kod parçasında hangi etiket grubu hangi etiket grubunun içerisinde anlaşılamayacak bir vaziyette yazılmış olsa bile verilen kod parçasını düzelterek verir. Kendiniz çalıştırırsanız ne demek istediğimi daha iyi anlarsınız.
result = soup.prettify()


# Aşağıdaki işlemde belirtilen etiket, verilen dokümanda ilk nerede geçtiyse o kısmı verir. Bunu soup.find("title") fonksiyonu ile de verebiliriz. Bu arada etiketin içerisinde başka etiketler de varsa onları da gösterir.

result = soup.title
result = soup.head
result = soup.body

# Aşağıdaki işlemde ise doküman içerisindeki title etiketinin ismi olan title'ı verir. Sadece etiketin ismini verir içeriği vermez.
result = soup.title.name

# Aşağıdaki şekilde ise doküman içerisindeki ilgili etiketin içeriğini alırız. (İlk Web Sayfam)
result = soup.title.string
result = soup.h1.string

# Aşağıdaki işlemde find_all fonksiyonu belirttiğimiz etikete sahip tüm kısımları bize bir dizi olarak verir ve bu dizinin istediğimiz index'ini belirterek ilgili etikete sahip istediğimiz sıradaki kısma ulaşabiliriz.
result = soup.find_all("h2")
result = soup.find_all("h2")[0]
result = soup.find_all("h2")[0].string
result = soup.find_all("h2")[1].string

# Bu şekilde iç içe de kullanılabilir.
result = soup.find_all("div")[1].ul.find_all("li")[2].string

# findChildren fonksiyonu ile bütün alt etiketler listelenir. Dıştan içe doğru. ([<h2> Programlama </h2>, <ul> <li> Menü 1 </li><li> Menü 2 </li><li> Menü 3 </li></ul>, <li> Menü 1 </li>, <li> Menü 2 </li>, <li> Menü 3 </li>]) !!!!!!!!!!!!! NOT: findChildren metodu artık kullanılmıyor(deprecated) onun yerine find_all metodu kullanılıyor. Fakat findChildren metodunu kullanmaya çalışırsanız sistem find_all metodunu kendi içerisinde çalıştıracaktır.
result = soup.div.find_all()


# find_next_sibling fonksiyonu ile ilgili etiketin bulunduğu kademede bir sonraki etiketi bulur. Kardeş etiketi de diyebiliriz.
result = soup.div.find_next_sibling()
result = soup.div.find_next_sibling().find_next_sibling()

# find_previous_sibling metodu ile de bir önceki kardeş etikete geçiş sağlarız.
result = soup.div.find_next_sibling().find_next_sibling().find_previous_sibling()


# Aşağıda find_all metodu ile dokümandaki tüm link etiketlerini (a) bulduk ve for döngüsü ile her birine tek tek ulaştık.
result = soup.find_all("a")
print(result)
for link in result:
    # Ulaşılan etiketler içerisindeki attiribute'lere ulaşmak için get fonksiyonu ile hangi attiribute'e ulaşmak istiyorsak o attiribute'u belirterek ilgili attiribute değerlerine ulaşabiliriz.
    print(link.get('href'))
    
    
# İlgili modülün başka özelliklerini merak ediyorsanız https://www.crummy.com/software/BeautifulSoup/bs4/doc/ sayfası üzerinden ulaşabilirsiniz.

