import requests
import json


result=requests.get('https://jsonplaceholder.typicode.com/todos') # get fonksiyonu ile ilgili URL'ye GET talebinde bulunuyoruz.

result = result.text # requests modülündeki text özelliği ile çekilen JSON bilgiyi tutarız. String veri tipinde.

result = json.loads(result) # loads fonksiyonu ile string veri tipindeki bir JSON yapısını deserilize ederek özelliklerine ulaşılabilir bir python objesine çevirdik.

print(result) # output= <Response [200]> 200 OK yani başarılı kodu.

for x,i in enumerate(result,start=1):
    print(f"{x}. title: {i['title']}")