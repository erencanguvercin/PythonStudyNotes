class Vehicle:
    def __init__(self, brand, model, year, running=False):
        self.brand = brand
        self.model = model
        self.year = year
        self.running = running

    def start(self):
        if self.running:
            print("Zaten çalışıyor.")
        else:
            self.running = True
            print(f"{self.brand} {self.model} çalıştı.")

    def stop(self):
        if not self.running:
            print("Zaten duruyor.")
        else:
            self.running = False
            print(f"{self.brand} {self.model} durdu.")

    def info(self):
        return f"{self.brand} {self.model} ({self.year})"


# Enerji türünden bağımsız otomobil tabanı
class BaseCar(Vehicle):
    def drive(self, km):
        raise NotImplementedError("drive enerji türüne göre alt sınıfta uygulanmalı.")


# İçten yanmalı (yakıtlı) araba
class ICECar(BaseCar):
    def __init__(self, brand, model, year, fuel_level=100):
        super().__init__(brand, model, year)
        if not (0 <= fuel_level <= 100):
            raise ValueError("Yakıt 0–100 arasında olmalı.")
        self.fuel_level = fuel_level

    def drive(self, km):
        if not self.running:
            print("Önce aracı çalıştırın.")
            return
        consumption = km * 0.1
        if self.fuel_level < consumption:
            print("Yetersiz yakıt.")
            return
        self.fuel_level -= consumption
        print(f"{km} km sürüldü. Yakıt: {self.fuel_level:.1f}")

    def info(self):
        return f"{super().info()} | Yakıt: {self.fuel_level:.1f}"


# Elektrikli araba (yakıt özelliği YOK)
class ElectricCar(BaseCar):
    def __init__(self, brand, model, year, battery_level=100):
        super().__init__(brand, model, year)
        if not (0 <= battery_level <= 100):
            raise ValueError("Batarya 0–100 arasında olmalı.")
        self.battery_level = battery_level

    def drive(self, km):
        if not self.running:
            print("Önce aracı çalıştırın.")
            return
        consumption = km * 0.2
        if self.battery_level < consumption:
            print("Yetersiz batarya.")
            return
        self.battery_level -= consumption
        print(f"{km} km sürüldü. Batarya: {self.battery_level:.1f}")

    def info(self):
        return f"{super().info()} | Batarya: {self.battery_level:.1f}"


# --- Kullanım örneği ---
v1 = Vehicle("Toyota", "Corolla", 2015)
print(v1.info()); v1.start(); v1.stop()

c1 = ICECar("Honda", "Civic", 2020)
print(c1.info()); c1.drive(10); c1.start(); c1.drive(50); print(c1.info())

e1 = ElectricCar("Tesla", "Model 3", 2023)
print(e1.info()); e1.start(); e1.drive(200); print(e1.info())

# fuel_level ElectricCar'da yok:
# print(e1.fuel_level)  # AttributeError olur
