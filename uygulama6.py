x,y,z = 2,5,107
numbers = 1,5,7,10,6

def carpFarkiniAl() -> int:
    num1 = int(input("Lütfen çarpmak istediğiniz ilk sayıyı giriniz: "))
    num2 = int(input("Lütfen çarpmak istediğiniz ikinci sayıyı giriniz: "))
    print(f"Vermiş olduğunuz sayıların çarpımından x,y,z değerlerinin toplamının farkı alındığında elde edilen sonuç: {(num1*num2) - (x+y+z)}")
    
#carpFarkiniAl()
print(f"y değerinin x değerine kalansız bölümü sonucu {y//x} değeri elde edilir.")
print(f"(x,y,z) değerlerinin toplamının mod 3'ü {(x+y+z)%3} değerine eşittir.")
print(f"y değerinin x. kuvveti {y**x} değerine eşittir.")

#numbers içerisindeki ilk sayı x'e atanır son eleman z'ye atanır geriye kalan elemanlar list olarak y'ye atanır. * operatörü aynı zamanda unpacking operatörüdür. Dolayısıyla listenin içerisini açar ve elemanlar gözükür. print(y) sadece listeyi gösterirken print(*y) elemanları verir.

x, *y ,z = numbers # 1, [5,7,10], 6
print(f"z değerinin küpü {z**3} değerine eşittir.")
sum=0
for i in y:
    sum+=i
print(f"y'nin içerisindeki elemanların toplamı {sum} değerine eşittir.")
