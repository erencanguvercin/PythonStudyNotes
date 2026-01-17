def square(num):
    return num **2
numbers=[1,2,3,5,7,9]

#map (function,iterable)
result = list(map(square,numbers))
print(result)

# lambda expression

result = list(map(lambda x: x**2,numbers))
print(result)

#filter True False Dönen ifadeler Fonksiyon koşuluna uyarsa döner. Map metodunda ise durumu döner.

result = list(filter(lambda x: x%2==0,numbers))
print(result)

result = list(map(lambda x: x%2==0,numbers))
print(result)