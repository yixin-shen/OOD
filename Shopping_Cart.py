class Product:
    def __init__(self, product_name, pid, stock, price):
        self.product_name = product_name
        self.pid = pid
        self.stock = stock
        self.price = price

class Shopping:
    def __init__(self, products, coupons):
        self.products = {}
        for pid in products:
            product_name = products[pid][0]
            stock = products[pid][1]
            price = products[pid][2]
            self.products[pid] = Product(product_name, pid, stock, price)
        self.items = {}
        self.coupons = coupons
        self.coupon_code = None
    def add_item(self, pid, quantity):
        if pid not in self.products:
            print("item did not found")
            return False
        if self.products[pid].stock < quantity:
            print("item not enough")
            return False
        self.items[pid] = self.items.get(pid, 0) + quantity
        self.products[pid].stock -= quantity
        return True
    def delete_item(self, pid, quantity):
        if pid not in self.items:
            print("item did not found in cart")
            return False
        if pid not in self.products:
            print("item did not found in system")
            return False
        if quantity > self.items[pid]:
            print("wrong operation. must less than current quantity")
            return False

        self.items[pid] -= quantity
        if self.items[pid] == 0:
            del self.items[pid]
        self.products[pid].stock += quantity
        return True
    
    def get_subtotal(self):
        total = 0
        for pid in self.items:
            product = self.products[pid].price
            amount = self.items[pid]
            total += product * amount
        return total
    
    def get_discount(self):
        subtotal = self.get_subtotal()
        if not self.coupons or self.coupon_code is None:
            return 0
        coupon = self.coupons[self.coupon_code]
        if coupon["type"] == "precent":
            discount = (coupon["value"] /100) * subtotal
        
        elif coupon["type"] == "fix":
            discount = coupon["value"] 
        
        else:
            discount = 0
        return discount
    def get_total(self):
        return self.get_subtotal() - self.get_discount()

    def checkout(self):
        if not self.items:
            print("cart is empty")
            return None

        order = {
            "items": self.items.copy(),
            "subtotal": self.get_subtotal(),
            "discount": self.get_discount(),
            "total": self.get_total()
        }

        self.items = {}
        self.coupon_code = None

        return order
    def apply_coupon(self, coupon_code):
        if coupon_code not in self.coupons:
            print("invalid coupon")
            return False
        self.coupon_code = coupon_code
        return True
        