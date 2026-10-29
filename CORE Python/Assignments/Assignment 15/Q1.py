class Product:
    def __init__(self, pid, pname, price = 35000, quantity = 1):
        self.pid = pid
        self.pname = pname
        self.price = price
        self.quantity = quantity

    def __del__(self):
        print('Object is destroyed') 

    def show(self):
        print(f'ProductId = {self.pid }\t ProductName = {self.pname}\t Price = {self.price}\t Quantity = {self.quantity} ')  

p1 = Product(10, 'Laptop')            
p2 = Product(20, 'Mobile', 20000, 25)
p1.show()
p2.show()
del p1