import re

# Regular Expression arama ve girilen karakter filtreleme işlemleri yapabilmemizi sağlar (email mi değil mi, sayısal ifade giriniz gibi)


string = "Python Kursu: Python Programlama Rehberiniz | 40 saat"

# findall fonksiyonu aşağıda Python ifadesinin ilgili string'de kaç kere geçti ise ifadeyi listeye atar ve geri döndürür. output = ["Python","Python"]
result = re.findall("Python",string)

# Kaç defa Python ifadesinn ilgili metinde geçtiğini öğrenmek için aşağıdaki ifadeyi kullanabiliriz.
result = len(result)

# split metodu belirtilen ifadeyi baz alarak ilgili metni böler. " " karakterini görene kadar alır ve listeye eleman ekler. output = ["Python","Kursu:","Python","Programlama","Rehberiniz","|","40","saat"] gibi.

result = re.split(" ",string)
result = re.split("R",string)

# sub metodu substring'i ifade eder. Verilen karakterleri ilgili metinde istenilen karakterlerle değiştirir. İlla karakter olması gerekmez küçük metinler de dahildir.

result = re.sub(" ","-",string) # string metnindeki boşluk karakterlerini - ile değiştirir. " " yerine "\s" de yapılabilir. Boşluk karakteri anlamına gelir.
result = re.sub("\s","-",string)


# search metodu ilgili substring'in metinde var olup olmadığını kontrol eder. Sonunda bir Match objesi döndürür ve bu objenin span özelliğinde hangi indeksler arasında substring'i bulduğunu döndürür. Dikkat edilmesi gereken yer ise sadece ilk bulduğu yeri döndürür gerisi ile ilgilenmez. Dediklerimizin anlaşılması için kodun çalıştırılması daha uygun olacaktır.

result = re.search("Python",string)

# Alınan bu Match objesi üzerinde span fonksiyonu çalıştırılarak ilgili eşleşmenin hangi indeksler arasında olduğu görüntülenebilir.

resultSpan = result.span()

# Match objesinden start fonksiyonunu kullanırsak eşleşmenin hangi indeksten başladığını görebiliriz.

resultStart = result.start()

# Match objesinden end fonksiyonunu kullanırsak eşleşmenin hangi indekste bittiğini görebiliriz.

resultEnd = result.end()

# Match objesinin group fonksiyonu ile bize eşleşmenin yapıldığı ifadeyi döndürür.

resultGroup = result.group()

# Match objesinin string özelliği ile bize eşleşmeyi hangi ifadede aradığını döndürür.
resultString = result.string
print(result)


# REGULAR EXPRESSION

"""

    [] - Köşeli parantezler arasına yazılan bütün ifadeler aranır.
    
        [abc]   => a      : 1 match
                   ac     : 2 match
                   Python : No matches
        [a-e]   => [abcde]
        [1-5]   => [12345]
        [0-39]  => [01239]
        [0-395] => [012395] 0'dan 3'e kadar yanında da 9 ve 5 şeklinde yorumlanır.
        
        
        [^abc] => abc dışındaki karakterler
        [^0-9] => rakam olmayan karakterler

"""

result = re.findall("[abc]",string)
result = re.findall("[sat]",string)
result = re.findall("[a-e]",string)
result = re.findall("[a-z]",string)
result = re.findall("[1-5]",string)
result = re.findall("[^abc]",string)
result = re.findall("[^0-9]",string)

""" 

    . => Her hangi bir karakteri belirtir.
    
        .. =>  a    => No Match      Her bir nokta sayısı kadar arama yapar. .. abcd denildiğinde ab ve cd olmak üzere 2 match yapar.
               ab   => 1 match
               abc  => 1 match
               abcd => 2 matches


"""

result = re.findall("...",string) # Her üçlü grubu bize geri döner.
result = re.findall("Pyt..n",string) # Pyt ile başlayan sonraki iki karakter değişkenlik gösterebilen ve n ile bitenleri geri döner.

"""
    ^ - Belirtilen metin ilgili karakterle başlıyor mu?
    ^a =>   a   => 1 match 
            ab  => 1 match
            bac => No matches

"""

result = re.findall("^a",string) 
result = re.findall("^P",string)
result = re.findall("^K",string)

"""

    $ - Belirtilen metin ilgili karakterle bitiyor mu?
    
    a$ => a      : 1 match
          lamba  : 1 match
          Python : No matches


"""

result = re.findall("$t",string)     # True
result = re.findall("saat$",string)  # True
result = re.findall("$saatt",string) # False

"""

    * - Bir karakterin sıfır ya da daha fazla olmasını kontrol eder.
    
        ma*n => mn     :  1 match (Buradaki örnekte a'dan son n geliyor mu gelmiyor mu diye bakar. a olsa da olmasa da)
                man    :  1 match
                maaan  :  1 match
                main   :  No matches (a'nın arkasına n gelmiyor.)
                


"""

result = re.findall("sa*t",string)

"""
    + - Bir karakterin bir ya da daha fazla sayıda olmasını kontrol eder. (* operatöründe olduğu gibi)
    
        ma+n => mn    : No matches
                man   : 1 match
                maaan : 1 match
                main  : No matches



"""

result = re.findall("sa+t",string)


"""

    ? - Bir karakterin sıfır veya bir kez olmasını kontrol eder.
    
        ma?n => mn    : 1 match
                man   : 1 match
                maaan : No match
                main  : No match



"""

result = re.findall("sa?t",string) # saat => False

"""


    {} => karakter sayısını kontrol eder.
    
    al{2} => a karakterinin arkasına l karakteri 2 kez tekrarlanmalı.
    al{2,3} => a karakterinin arkasına l karakteri en az 2 en fazla 3 kez tekrarlanmalı.
    [0-9]{2,4} => en az 2 en çok 4 basamaklı sayılar.



"""

result = re.findall("a{2}",string)
result = re.findall("[0-9]{2}",string) # output = ['40']


"""

    | => alternatif seçeneklerden en az birinin gerçekleşmesini kontrol eder.
    
        a|b : a ya da b
        
            cde: no match
            ade: 1 match
            acdbea: 3 match



"""

"""
    () => Gruplama yapmak için kullanılır. İşlem bittikten sonra direkt hafızaya ilgili karakteri alır. Metin içerisinde gruplama yapıldığında hafızaya almaması ve re modülünün yorumlamaya devam etmesi için ?: gerekli ifadenin başına getirilmelidir.
    
        (a|b|c)xy => a,b,c karakterlerinin yanına xy gelmelidir. Direkt olarak burada parantezin içini gönderir. Aşağıdaki gibi değil.
        (?:-|\s) => - veya boşluk karakteri metnin içerisinde var mı yok mu kontrol eder . Direkt olarak atama yapmaz ve yorumlamaya devam eder. [-\s] ile aynı işlevdedir. 



"""



"""
    \ - Özel karakterleri aramamızı sağlar. 
        \$a => $ karakterinin arkasına a karakterini arar. Yani $, regular expression engine tarafından yorumlanmaz.
        
    \A - Belirtilen karakter stringin başında mı?
        \Athe - the, stringin başında mı diye kontrol eder.
        
    \Z - Belirtilen karakter stringin sonunda mı?
        the\Z - the, stringin sonunda mı diye kontrol eder.
        
    \b - Belirtilen karakter KELİMENİN başında mı sonunda mı?
        \bthe the, kelimenin başında mı
        the\b the, kelimenin sonunda mı
        
    \B - Belirtilen karakter KELİMENİN başında ya da sonunda değil mi? \b'nin tam tersi işlevi vardır.
        \Bthe the, kelimenin başında değil mi
        the\B the, kelimenin sonunda değil mi    
    
    \d - [0-9] ile aynı anlama gelir. Yani rakamları arar.
        \d => 12abc34
        
    \D - [^0-9] ile aynı anlama gelir. Yani rakam olmayanları arar.
        \D => 1ab44_50

    \s - Boşluk karakterlerini arar.

    \S - Boşluk karakterleri dışındakileri arar.
    
    \w - Alfabetik karakterler, rakamlar ve alt çizgi karakterlerini arar.
    
    \W - \w'nin tam tersi
"""
result = re.findall("\APython",string)
result = re.findall("saat\Z",string)


tel1 = "(333) 232 3403"
tel2 = "333-232-3403"

sample = "Singing brings joy. Engineer uses finger to ring the bell."

result = re.findall(r"\w+(?:ing|ings)\b",sample)
print(result)