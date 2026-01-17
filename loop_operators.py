for item in range(50,100,20):
    print(item)
    
print(tuple(range(50,100,10)))

#enumarate (index,char)

index=0
greeting='Hello There'

for letter in greeting:
    print(f"index: {index} letter: {letter}")
    index+=1
    
for index,letter in enumerate(greeting):
    print(f"index: {index}, letter: {letter}")
    
for item in enumerate(greeting):
    print(f"item: {item}")
    

#zip (eşleştirme) Verdiğin bütün argümanları eşleştir ve eşleştirilen elemanlardan tuple oluşturur. DİKKAT: Argümanlar aynı boyutta olmalıdır. Aynı boyutta olmazsa geriye kalan elemanlar açıkta kalır.

list1 = [1,2,3,4,5]
list2 = ["a","b","c","d","e"]

print(list(zip(list1,list2)))

for item in zip(list1,list2):
    print(item)
    
for a,b in zip(list1,list2):
    print(f"a: {a}, b: {b}")