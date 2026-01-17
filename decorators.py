# Eğer sadece tek bir fonksiyonun varsa, haklısın; decorator kullanmak gereksiz bir şov olur. Ama ya 50 tane fonksiyonun varsa?

# Decorator'ların asıl amacı kod tekrarını önlemek ve ana fonksiyonun odağını bozmamaktır.

import time
import math
from typing import Callable


def my_decorator(func:Callable) -> Callable:
    # SayHello fonksiyonunun name değişkenini verebilmek için de wrapper fonksiyonuna name isimli parametreyi gönderdik.
    def wrapper(name:str) -> None:
        print("fonksiyondan önceki işlemler")
        func(name)
        print("fonksiyondan sonraki işlemler")
    return wrapper

@my_decorator
def say_hello(name:str) -> None:
    print("Hello",name)
    
@my_decorator
def say_greeting(name:str) -> None:
    print("greeting",name)
    
say_hello("ali")
say_greeting("can")


def time_decorator(func:Callable)->Callable:
    def inner(*args,**kwargs):
        start = time.time()
        time.sleep(1)
        func(*args,**kwargs)
        finish = time.time()
        print(f"{func.__name__} fonksiyonu {(finish-start):.2f} saniye sürdü")
    return inner
        
        
@time_decorator
def usalma(a:int|float,b:int|float)-> None:
    print(math.pow(a,b))

@time_decorator
def faktoriyel(num:int)-> None:
    print(math.factorial(num))
    

usalma(2,3)
faktoriyel(4)