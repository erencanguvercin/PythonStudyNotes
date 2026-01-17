import json

person_string = '{"name":"Eren","languages":["Python","C#"]}'
person_dict = {
    "name":"Ali",
    "languages":[
        "Python",
        "C#"
    ]
}
# JSON string to dictionary(dict)

# Çoğul olan dumps ve loads fonksiyonları dönüştürme işlemleri için tekil olan load ve dump fonksiyonları ise dosya içerisinde toplu dönüşümün tek seferde yapılması için kullanılır diye düşünebiliriz.

result = json.loads(person_string) # json modülünün loads fonksiyonu ile bir json tipindeki string yapısını dictionary (sözlük) yapısına çevirebiliriz.

with open("person.json") as f:
    data = json.load(f) # load metodu ile elimizde bulunan json dosyasını yükleyerek data değişkeninin içerisine bilgileri atadık. load metodu loads metodu ile karıştırılmamalıdır.
    print(data["languages"][1])
    

result = json.dumps(person_dict) # dumps metodu elimizdeki sözlük yapısını JSON yapısına çevirir.
print(type(result))

with open("person.json","w") as t:
    json.dump(person_dict,t)

with open("person.json") as f:
    data = f.readlines()
    print(data)
    
person_string = '{"name":"Eren","languages":["Python","C#"]}'
person_dict = {
    "name":"Ali",
    "languages":[
        "Python",
        "C#"
    ]
}

person_dict = json.loads(person_string)
result = json.dumps(person_dict,indent=4, sort_keys=True) # indent parametresi kaç karakterlik girinti oluşturacağını belirler. (4 karakter bir tab boşluğa tekabül ediyor.) sorted_keys = True yaparak da yan yana değil de Json yapısı şeklinde key ve value'ları görmemizi sağlıyor.
print(person_dict)
print(result)