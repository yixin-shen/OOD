class Product:
    def __init__(self, product_name, pid, stock, price):
        self.product_name = product_name
        self.pid = pid
        self.stock = stock
        self.price = price

class VendingMachine:
    def __init__(self, products):
        self.products = {}
        self.select_item = None
        self.balance = 0
        self.insertmoney = 0

        for pid in products:
            product_name = products[pid][0]
            stock = products[pid][1]
            price = products[pid][2]
            self.products[pid] = Product(product_name, pid, stock, price)

    
    def select_product(self, pid):
        if pid not in self.products:
            print("Not Found")
            return False
        
        if self.products[pid].stock < 1:
            print("Sold out")
            return False
        self.select_item = pid
        return True

    def insert_money(self, amount):
        if amount <= 0:
            print("Invalid amount")
            return False
        self.insertmoney += amount
        return True
 
    def refund(self):
        refund_amount = self.insertmoney
        self.insertmoney = 0
        self.select_item = None
        return refund_amount

    def dispense(self):
        if self.insertmoney >= self.products[self.select_item].price:
            change = self.insertmoney  - self.products[self.select_item].price
            self.products[self.select_item].stock -= 1
            self.insertmoney = 0
            buy_product = self.select_item
            self.select_item = None
            return self.products[buy_product].product_name, change
        
        else:
            print("not enough")
            return None, None