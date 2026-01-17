import random

result = dir(random)


# print(help(random.seed))

result = random.random() #0.0 - 1.0
result = random.random() * 100
result = int(random.uniform(1,100))
result = random.randint(1,100)

names = ["ali","yağmur","deniz","cenk","ahmet","efe"]

result = names[random.randint(0,len(names)-1)]
result = random.choice(names)

greeting = "Hello there"
result = random.choice(greeting)

liste = list(range(10))
random.shuffle(liste) # None dönüyor sadece işlevsel orijinal listedeki elemanların yerlerini karıştırıyor.

print(result)
print(liste)

liste = range(100)
result = random.sample(liste,3) # Bir dizi içerisinden belirtilen adet kadar elemanı alarak yeni liste oluşturur ve döner. 
print(result)