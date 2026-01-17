#encapsulation
def outer(num1):
    print("outer")
    def inner_increment(num1):
        print('inner')
        return num1+1
    num2 =inner_increment(num1)
    print(num1,num2)

outer(10)
# inner_increment(10) NameError: inner_increment not defined. 

def factorial(number):
    if not isinstance(number,int): # Verilen değişken ilgili class'a ait bir obje mi değil mi diye kontrol eder.
        raise TypeError("number must be an integer")
    if not number>=0:
        raise ValueError("number can not be negative number")
    def inner_factorial(number):
        if number <= 1:
            return 1
        return number * inner_factorial(number-1) # Recursive fonksiyon kendini yineleyen fonksiyon
    return inner_factorial(number)

try:
    print(factorial(5))
except Exception as e:
    print(e)