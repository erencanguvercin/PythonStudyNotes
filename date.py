from datetime import datetime as dt,time as t,date as d, timedelta as td
import sys

# Tarih ile alakalı işlem yapacağımız zaman 'date' class'ını
# Zaman ile alakalı işlem yapacağımız zaman 'time' class'ını
# Hem tarih hem zaman ile işlem yapacağımız zaman ise 'datetime' class'ını kullanacağız.


# datetime.now() ile şu anın tarih/saat bilgisini alırız.
result = dt.now()

result = dt.now().year # Yıl Bilgisi alma
result = dt.now().second # Saniye Bilgisi Alma
result = dt.now().month # Ay Bilgisi Alma
result = dt.now().minute # Dakika Bilgisi Alma
result = dt.now().hour # Saat Bilgisi Alma
result = dt.now().day # Gün Bilgisi Alma

# ctime fonksiyonu bizden datetime türünde obje istiyor ve daha açıklayıcı zaman bilgisi döndürüyor.
simdi = dt.now()
result = dt.ctime(simdi)

# strftime fonksiyonu bizden ilk parametre olarak datetime objesi ister ikinci parametre string olarak bir format ister. Hangi formatta istenilen zaman bilgisinin alınacağı ile alakalı.

# %Y yıl bilgisini taşır.
# %y hangi yüzyılda bulunduğumuz bilgisi olmadan yıl bilgisi taşır. örn: 2025 yerine 25
# %X saat,dakika,saniye bilgisi taşır.
# %d gün bilgisi taşır. (Ayın kaçıncı gününde olduğumuz bilgisi)
# %A gün bilgisi taşır. (Haftanın hangi gününde olduğumuz bilgisi)
# %B ay bilgisi taşır. (Hangi ayda bulunduğumuz bilgisi)
# %m ay bilgisi taşır. (Kaçıncı ayda bulunduğumuz bilgisi)
# %H saat bilgisi taşır. (AM-PM olmadan dijital olarak)
# %M dakika bilgisi taşır.
# %S saniye bilgisi taşır.
# %p sadece AM veya PM bilgisi taşır saati vermez.
# %c ctime bilgisini yani tüm bilgileri anlaşılır bir şekilde verir.
result = dt.strftime(simdi,'%Y')


# strptime fonksiyonu ile string şeklinde yazılmış bilgileri istediğimiz formatta çözümletebiliyoruz.
time = '15 April 2025 saat 15:12:30'
result = dt.strptime(time,'%d %B %Y saat %H:%M:%S')
result = result.year
birthday = dt(1983,5,9,12,30,10)

# timestamp fonksiyonu kullanıldığında ilgili datetime objesi bize saniye cinsinden değerini verir.
result = dt.timestamp(birthday)

# fromtimestamp fonksiyonu saniye cinsindeki objeyi datetime objesine çevirir.
result = dt.fromtimestamp(result)
result = dt.fromtimestamp(0) # 0 verilince bilgisayarlar için milat olan tarihi verir. Yani buradan çıkan sonuçtan bizim verdiğimiz tarih aralığına kadar ki saniye bilgisini verir timestamp fonksiyonu.

result = simdi - birthday # İki datetime objesini birbirinden çıkarabiliriz. Kaç gün ne kadar saatlik süre olduğu bilgilerini verir. Sonuç olarak dönen obje timedelta class'ına ait obje olur.

days = result.days
seconds = result.seconds # timedelta objesinden bu veriler de çekilebilir.


result = simdi + td(days=10) # timedelta objesine verilen bilgilerle ekleme çıkarma işlemleri yapılabilir.
print(result)
    
    
