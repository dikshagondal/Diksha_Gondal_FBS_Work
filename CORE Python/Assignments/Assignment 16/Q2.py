
class Product:
    discount = 10

    def __init__(self, pid=0, pname="Unknown", price=0, quantity=0):
        self.pid = pid
        self.pname = pname
        self.price = price
        self.quantity = quantity

    def apply_discount(self):
        discount_amount = self.price * Product.discount / 100
        return self.price - discount_amount

    def ShowProduct(self):
        print("Product ID:", self.pid)
        print("Product Name:", self.pname)
        print("Price:", self.price)
        print("Quantity:", self.quantity)
        print("Price after discount:", self.apply_discount())

    def __del__(self):
        print("Product object destroyed:", self.pname)


p1 = Product()
p2 = Product(101, "Laptop", 50000, 2)

p1.ShowProduct()
p2.ShowProduct()
