from dataclasses import dataclass
from json import dump, dumps, load, loads
from os import path

@dataclass
class User:
    username:str
    password:str
    email:str

class UserRepository:
    def __init__(self):
        self.users: list[User] = []
        self.isLoggedIn = False
        self.currentUser = {}
        
        # load users from .json file
        self.loadUser()
    def loadUser(self):
        if path.exists("users.json"):
            with open('users.json','r',encoding='utf-8') as f:
                users = load(f)
                # Her bir kullanıcıyı python objesine çevirdik.
                for user in users:
                    user = loads(user)
                    # self.users listesi User veri tipinde elemanlar tuttuğu için dict'e çevrilmiş user'ları tekrar User class'ına çevirerek ekleme yapıyoruz.
                    newUser = User(username=user['username'],password=user['password'],email=user['email'])
                    self.users.append(newUser)
            print(self.users[len(self.users)-1].username)
    def register(self,user:User):
        self.users.append(user)
        self.saveToFile()
        print('Kullanıcı oluşturuldu.')
    def login(self,username:str,password:str):
        
        for user in self.users:
            if user.username == username and user.password == password:
                self.isLoggedIn = True
                self.currentUser = user
                print(f'Hoşgeldin {self.currentUser.username}')
                break                        
    def logout(self):
        self.isLoggedIn = False
        print(f'Görüşürüz {self.currentUser.username}')
        self.currentUser = {}
    def identity(self):
        if self.isLoggedIn:
            print(self.currentUser.username)
        else:
            print('Herhangi bir kullanıcı girişi yapılmadı.')
    def saveToFile(self):
        
        # Aşağıdaki işlemlerde bir User oluşturulduktan sonra bu User bilgilerini bir json dosyasına yazma işlemi görüyoruz. self.users listesi içerisinde User tipinde elemanlar bulunduruyor fakat dump metodunun istediği formatlar arasında class formatı yok. Dolayısıyla bizim bunu bir dict yapısına veya başka bir yapıya çevirmemiz gerek.
        user_list = []
        
        # User tipi tutan asıl listemizdeki elemanları dict'e çevirip user_list'e dictionary tipinde atama yapmamız gerekiyor.
        for user in self.users:
            # Buradaki user değeri User class tipinde bir objeydi. Class'ların içerisindeki __dict__ otomatik gelen fonksiyonu kullanarak class'ı dict'e çevirdik ve user_list içerisine ekledik.
            user_list.append(dumps(user.__dict__))
        
        with open('users.json',"w") as f:
            dump(user_list,f,indent=4,sort_keys=True)
    
    
repository = UserRepository()
    
    
while True:
    print("Menü".center(50,'*'))
    secim = input("1- Register\n2- Login\n3- Logout\n4- Identity\n5- Exit\nSeçiminiz: ")
    if secim == '5':
        break
    else:
        if secim == '1':
            username = input('Kullanıcı Adı: ')
            password = input('Parola: ')
            email = input('Email: ')
            
            user = User(username=username,password=password,email=email)
            repository.register(user=user)
            print(repository.users[len(repository.users)-1])
        elif secim == '2':
            username = input('Kullanıcı Adı: ')
            password = input('Parola: ')
            if repository.isLoggedIn:
                print('Zaten giriş yapıldı.')
            else:
                repository.login(username=username,password=password)
        elif secim == '3':
            repository.logout()
        elif secim == '4':
            repository.identity()
        else:
            print("Lütfen geçerli bir seçim yapınız.")