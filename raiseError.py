# x = 10

# if x>5:
#     raise Exception("x 5'den büyük bir değer olamaz.")


def checkPassword(password):
    import re #Regular Expression modülü
    if len(password)<8:
        raise Exception("Parola en az 8 karakterden oluşmalıdır.")
    # re modülünün search metodu ilk parametresi string tipinde pattern alır. Yani aşağıdaki durumda ilk parametrede a-z'ye (küçük harflerin var olup olmadığını) kontrol eder. İkinci parametrede string tipinde neyin içeriğinde kontrol yapılacağı belirtilir.
    # SPECIAL_CHARS
    # closing ')', '}' and ']'
    # '-' (a range in character set)
    # '&', '~', (extended character set operations)
    # '#' (comment) and WHITESPACE (ignored) in verbose mode
    
    elif not re.search("[a-z]",password):
        raise Exception("Parola küçük harf içermelidir.")
    elif not re.search("[A-Z]",password):
        raise Exception("Parola büyük harf içermelidir.")
    elif not re.search("[0-9]",password):
        raise Exception("Parola rakam içermelidir.")
    elif not re.search("[_@$]",password):
        raise Exception("Parola alfa numerik ifadeler içermelidir.")
    elif  re.search("\s",password):
        raise Exception("Parola boşluk karakteri içermemelidir.")
    else:
        print(f"Parolanız başarıyla oluşturuldu: {password}")
        
password = "aB12345678_"

try:
    checkPassword(password)
except Exception as e:
    print(e)
else:
    print("Geçerli parola")
finally:
    print("Validation Tamamlandı")
    
    
class Person:
    def __init__(self,name,year):
        if len(name) > 10:
            raise Exception("İsim alanı fazla karakter içeriyor.")
        else:
            self.name = name
        if year<1900:
            raise Exception("Lütfen geçerli yıl bilgisi giriniz.")
        else:
            self.year = year
            
            
p = Person("Eren","2000")