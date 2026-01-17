from typing import Callable
def toplama(a:int,b:int) -> int:
    return a+b
def cikarma(a:int,b:int) -> int:
    return a-b
def carpma(a:int,b:int) -> int:
    return a*b
def bolme(a:float,b:float) -> float:
    if b==0:
        raise Exception("İkinci sayı sıfır olamaz.")
    return a/b
def islem(f1:Callable[[int,int],int],f2:Callable[[int,int],int],f3:Callable[[int,int],int],f4:Callable[[float,float],float | Exception],islem_adi:str) -> None:
    if islem_adi=="toplama":
        print(f1(2,3))
    elif islem_adi=="cikarma":
        print(f2(5,3))
    elif islem_adi=="carpma":
        print(f3(3,4))
    elif islem_adi == "bolme":
        print(f4(10,2))
    else:
        print("Geçersiz işlem")
try:
    islem(toplama,cikarma,carpma,bolme,"toplama")
    islem(toplama,cikarma,carpma,bolme,"cikarma")
    islem(toplama,cikarma,carpma,bolme,"carpma")
    islem(toplama,cikarma,carpma,bolme,"bolme")
    print(bolme(3.13,0))
except Exception as e:
    print(e)