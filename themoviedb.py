import requests

class Movie:
    def __init__(self):
        self.api_url="https://api.themoviedb.org/3/"
        self.api_key = "YOUR_API_KEY"
        self.token = "YOUR_TOKEN"
        
    def search_by_keyword(self,keyword):
        url = f"https://api.themoviedb.org/3/search/keyword?query={keyword}"

        headers = {
            "accept": "application/json",
            "Authorization": f"Bearer {self.token}"
        }

        response = requests.get(url, headers=headers)
        return response.json()
    def get_popular_movies(self):
        url = "https://api.themoviedb.org/3/movie/popular?language=en-US&page=1"
        headers = {
            "accept": "application/json",
            "Authorization": f"Bearer {self.token}"
        }
        
        response = requests.get(url, headers=headers)
        return response.json()
    def get_now_playing_films(self):
        url = "https://api.themoviedb.org/3/movie/now_playing?language=en-US&page=1"
        headers = {
            "accept": "application/json",
            "Authorization": f"Bearer {self.token}"
        }
        response = requests.get(url, headers=headers)
        return response.json()
movie = Movie()

while True:
    secim = input("1- Anahtar Kelimeye Göre Arama\n2- En Popüler Film Listesi\n3- Vizyondaki Film Listesi\n4- Çıkış\nLütfen yapmak istediğiniz işlem ile ilgili seçiminizi yapınız: ")
    if secim=="4":
        break
    else:
        if secim == "1":
            keyword = input("Aramak istediğiniz filmin anahtar kelimesini giriniz: ")
            result = movie.search_by_keyword(keyword)
            for counter, array in enumerate(result['results'],start=1):
                print(f"{counter}- {array['name']}")
            print("\n")
        elif secim == "2":
            result = movie.get_popular_movies()['results']
            for counter,array in enumerate(result,start=1):
                print(f"{counter}- {array['title']}")
            print("\n")
        elif secim == "3":
            result = movie.get_now_playing_films()['results']
            for counter,array in enumerate(result,start=1):
                print(f"{counter}- {array['title']}")
            print("\n")
        else:
            print("Hatalı Giriş Yaptınız")