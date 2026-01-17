def whichOneIsBigger(x:int,y:int) -> int:
    if(x>=y):
        return x
    else:
        return y

# num1 = int(input("Lütfen karşılaştırmak istediğiniz iki sayıdan ilkini giriniz: "))
# num2 = int(input("Lütfen karşılaştırmak istediğiniz iki sayıdan ikincisini giriniz: "))
# print(f"Verdiğiniz sayılardan {whichOneIsBigger(num1,num2)} değerine sahip olan sayı daha büyüktür.")


def calculateAveragePoint(visa1: float, visa2: float, final:float) -> tuple:
    visa1 = visa1 * 0.3
    visa2 = visa2 * 0.3
    final = final * 0.4
    sum = visa1 + visa2 + final
    if(sum>=50):
        return sum,True
    else:
        return sum,False
    
# visa1 = float(input("Lütfen 1. vize notunuzu giriniz: "))
# visa2 = float(input("Lütfen 2. vize notunuzu giriniz: "))
# final = float(input("Lütfen final notunuzu giriniz: "))

# if(visa1 > 100 or visa2 > 100 or final > 100):
#     print("Lütfen geçerli değerler giriniz (Girdiğiniz bir değer 100'ün üzerinde olamaz)")
# else:
#     print(f"Dönem sonu ortalamanız: {calculateAveragePoint(visa1,visa2,final)[0]:.2f} "+ ("geçtiniz." if calculateAveragePoint(visa1,visa2,final)[1] else "kaldınız."))

def evenOrOdd(x:int)-> tuple:
    if(x%2==0):
        return x,True
    else:
        return x,False
    
# num = int(input("Lütfen tek mi çift olduğunu bulmak istediğiniz sayıyı giriniz: "))
# print(f"Girmiş olduğunuz sayı: {evenOrOdd(num)[0]} "+("çifttir." if evenOrOdd(num)[1] else "tektir."))


#Aşağıdaki yazımda x değerinin integer veya float tipinde alınabileceği belirtildi.
def negativeOrPositive(x:int | float) -> tuple:
    if(x>0):
        return x,"pozitiftir."
    elif(x==0):
        return x,"nötrdür."
    else:
        return x,"negatiftir."

# num = int(input("Lütfen pozitif mi negatif mi olduğunu bulmak istediğiniz sayıyı giriniz: "))
# num2 = float(input("Lütfen negatif mi pozitif mi olduğunu bulmak istediğiniz sayıyı giriniz: "))

# print(f"Girmiş olduğunuz sayı: {negativeOrPositive(num)[0]} {negativeOrPositive(num)[1]}")
# print(f"Girmiş olduğunuz sayı: {negativeOrPositive(num2)[0]} {negativeOrPositive(num2)[1]}")

def checkEmailAndPassword(email: str, password: str) -> bool:
    originalMail = "email@sadikturan.com"
    originalPassword = "abc123"
    
    return (email == originalMail) and (password == originalPassword)
def login(result: bool) -> None:
    while(result==True):
        email = input("Lütfen emailinizi giriniz: ")
        if('@' not in email):
            print("Lütfen geçerli bir email giriniz.")
            result = True
            continue
        password = input("Lütfen şifrenizi giriniz: ")
        if(checkEmailAndPassword(email,password)):
            print("Başarılı bir şekilde giriş yaptınız.")
            result = False
        else:
            print("Lütfen tekrar deneyin.")
            result = True
        
        


# login(result=True)




