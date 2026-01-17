import json
import requests

API_KEY = "YOUR_API_KEY"
API_URL = f"https://v6.exchangerate-api.com/v6/{API_KEY}/pair/"

base_currency = input("Bozulan döviz kuru: ")

converted_currency = input("Alınan döviz kuru: ")

API_URL += base_currency + "/" + converted_currency + "/"

amount = input(f"Ne kadar {base_currency} bozdurmak istiyorsunuz: ")

API_URL += amount + "/"

result = requests.get(API_URL).text

result = json.loads(result)

conversion_rate = result["conversion_rate"]
conversion_result = result["conversion_result"]



print(f"1{base_currency} = {conversion_rate}{converted_currency}\n{amount} miktar {base_currency} bozdurularak toplamda {conversion_result}{converted_currency} elde ettiniz. İYİ GÜNLER...")