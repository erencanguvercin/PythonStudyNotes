from abc import ABC, abstractmethod

class PaymentMethod(ABC):
    @abstractmethod 
    def pay(self,amount):
        pass

class CreditCard(PaymentMethod):
    def __init__(self,card_number):
        self.card_number = card_number
    def pay(self,amount):
        fee = amount * 1.02
        print(f"Kredi kartı ile {fee}₺ ödendi.")


class PayPal(PaymentMethod):
    def __init__(self,email):
        self.email = email
    def pay(self,amount):
        fee = amount * 1.03
        print(f"PayPal ile {fee}₺ ödendi.")
        
class Crypto(PaymentMethod):
    def __init__(self,wallet_address):
        self.wallet_address = wallet_address
    def pay(self,amount):
        fee = amount * 1.01
        print(f"Kripto ile {fee}₺ ödendi.")
        
        
payments = [
    CreditCard("1234 5678 9999 0000"),
    PayPal("user@example.com"),
    Crypto("0xABC123FFF")
]

for method in payments:
    method.pay(100)
