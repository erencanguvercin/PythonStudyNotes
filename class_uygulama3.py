class Order:
    id:int
    side: str
    price: float
    qty: int
    timestamp: int
    def __init__(self, id:int, side:str, price:float, qty:int, timestamp:int):
        self.id = id
        self.side = side      # "BUY" or "SELL"
        self.price = price
        self.qty = qty
        self.timestamp = timestamp
    
    def __str__(self):
        return f"{self.side} #{self.id} | {self.price} x {self.qty} @ t={self.timestamp}"


class OrderBook:
    def __init__(self) -> None:
        self.bids = []  # list of BUY orders
        self.asks = []  # list of SELL orders

    def add(self, order:Order) -> None:
        # TODO: BUY emirleri bids listesine, SELL emirleri asks listesine ekle
        if order.side == "BUY":
            self.bids.append(order)
            self.bids.sort(key= lambda o: (-o.price,o.timestamp))
        elif order.side == 'SELL':
            self.asks.append(order)
            # Küçükten büyüğe price'a göre sıralıyor. Eşitse emrin geliş önceliğine göre
            self.asks.sort(key=lambda o: (o.price,o.timestamp))
        # TODO: bids fiyat büyük→küçük sıralı, asks fiyat küçük→büyük sıralı olsun
        else:
            raise ValueError("side BUY veya SELL olmalı")

    def best_bid(self) -> Order | None:
        # TODO: eğer emir yoksa None döndür
        return self.bids[0] if self.bids else None
        
    
    def best_ask(self) -> Order | None:
        # TODO: eğer emir yoksa None döndür
        return self.asks[0] if self.asks else None

    def match(self) -> None:
        while True:
            bid = self.best_bid()
            ask = self.best_ask()
        
            if bid is None or ask is None or bid.price<=ask.price:
                break
            traded= min(bid.qty,ask.qty)
            # Resting (önce gelen) tarafın fiyatı ile yaz
            trade_price= bid.price if bid.timestamp<=ask.timestamp else ask.price
            
            # Miktarları düş
            bid.qty-=traded
            ask.qty-=traded
            print(f"Trade: buy#{bid.id} vs sell#{ask.id} @ {trade_price} qty={traded}")
            
            #Sıfırlananları defterden kaldır.
            if bid.qty==0:
                self.bids.pop(0)
            if ask.qty==0:
                self.asks.pop(0)

    def top(self, n : int = 5) -> None:
        # TODO: en iyi ilk n seviye fiyat ve toplam qty göster
        def levels(orders: list[Order],side:str) -> list[tuple[float,int]]:
            agg: dict[float,int] = {}
            for o in orders:
                agg[o.price] = agg.get(o.price,0) + o.qty
            keys = sorted(agg.keys(),reverse=(side=="BID"))
            return [(p,agg[p]) for p in keys[:n]]
        bid_lvls=levels(self.bids,"BID")
        ask_lvls=levels(self.asks,"ASK")
        print(f"OrderBook TOP {n}:")
        for p,q in bid_lvls:
            print(f"BID: {p} x {q}")
        for p,q in ask_lvls:
            print(f"ASK: {p} x {q}")
        


# --- Test Senaryosu ---
ob = OrderBook()
ob.add(Order(1, "BUY", 100.0, 10, 1))
ob.add(Order(2, "BUY", 101.0, 5, 2))
ob.add(Order(3, "SELL", 102.0, 7, 3))
ob.add(Order(4, "SELL", 99.0, 8, 4))

ob.match()
ob.top()
