import requests

class GitHub:
    def __init__(self):
        self.api_url = "https://api.github.com"
        self.token = "YOUR_TOKEN"
    def get_user(self,username):
        response = requests.get(self.api_url+'/users/'+username)
        return response.json() # JSON objesini python objesine bu şekilde de çevirebiliriz.
    def get_repositories(self,username):
        response = requests.get(self.api_url+'/users/'+username+'/repos')
        return response.json()
    def create_repository(self,name):
        # Şimdi burada neler yaptığımızı anlatmakta fayda var. İlk olarak github developers sayfasında rest api kısmında repository sayfası içerisinde authentication ile birlikte repository oluşturma örneğini bulduk. Sonrasında verilen cURL kodunu kopyalayıp curl converter web sitesinden python için olanı kopyalayıp kodumuza entegre ettik. token üretmemizin sebebi authentication işlemini yapabilmekti zaten. f string ile dinamik yapı kurarken dikkat etmemiz gereken bazı önemli noktalar olduğunu fark ettik. Birincisi JSON yapısında da süslü parantez kullanılır ve bu sebeple python bu yapının içerisinde değişken bekler. Bunun sadece bir JSON yapısı olduğunu belirtmek için iki kere süslü parantezleri açtık ve kapattık. Değişken kullanacağımız yerlerde süslü parantezleri bir kere açıp kapamamız yeterli oldu. İkincisi name değişkenini f-string ile verirken JSON yapısının da pythondaki sözlük yapısı gibi olduğunu varsayarak çift tırnakları silip sadece name değişkenini belirtmenin yeterli olacağını sandık. Oysaki burada name değişkenini çift tırnak arasına vermemiz gerekiyordu. Yani "name":{name} olan yapıyı "name":"{name}" bu yapıya çevirdik. İki yapıyı dikkatli incelemekte fayda var ayrıntıyı yakalayabilmemiz için.
        headers = {
        'Accept': 'application/vnd.github+json',
        'Authorization': f'Bearer {self.token}',
        'X-GitHub-Api-Version': '2022-11-28',
        'Content-Type': 'application/x-www-form-urlencoded',
        }
        
        data = f'{{"name":"{name}","description":"This is my first repo which one is created by using the GitHub API services and I hope this repo will be useful to who is thinking to learn python basics.","homepage":"https://github.com","private":false,"is_template":true}}'

        response = requests.post('https://api.github.com/user/repos', headers=headers, data=data)
        return response.json()
github = GitHub()

while True:
    secim = input("1- Find User\n2- Get Repositories\n3- Create Repository\n4- Exit\nSeçim: ")
    if secim=="4":
        break
    else:
        if secim=="1":
            username = input("username: ")
            result = github.get_user(username)
            print(f"Name: {result['name']} Public Repositories: {result['public_repos']} Followers: {result['followers']}")
        elif secim=="2":
            username = input('username: ')
            result = github.get_repositories(username)
            for repo in result:
                print(repo['name'])
        elif secim=="3":
            name = input("Repo Name: ")
            result = github.create_repository(name)
            print(result)
        else:
            print("Lütfen geçerli bir seçim yapınız.")