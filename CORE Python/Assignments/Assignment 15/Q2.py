class Book:
    def __init__(self, bid, bname, price = 350 ,author = 'javaharlal nehru'):
        self.bid = bid
        self.bname = bname
        self.price = price
        self.author = author

    def __del__(self):
        print('Object is destroyed') 

    def show(self):
        print(f'Book Id = {self.bid}\t Book Name = {self.bname}\t Price = {self.price}\t Author = {self.author} ')  

b1 = Book( 10, 'The Discovery of India')            
b2 = Book(12, 'Wings of Fire', 250, 'A.P.J. Abdul Kalam')
b1.show()
b2.show()
del b1