"""
Module hakkında bilgilendirme

"""

print("Modül eklendi")

number = 10

numbers = [1,2,3]

person = {
    "name": "Ali",
    "age": "25",
    "city": "İstanbul"
}

def func(x):
    """
    Fonksiyon Hakkında Bilgilendirme

    Args:
        x (_type_): _string_
        The x argument was given from you will be printing onto your screen.
    """
    print(f"x: {x}")
    
class Person: 
    def speak(self):
        print("I am speaking")