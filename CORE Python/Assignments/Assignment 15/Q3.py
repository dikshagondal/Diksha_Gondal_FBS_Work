class Shirt:
    def __init__(self, sid, sname, type, price = 250, size = 'Large'):
        self.sid = sid
        self.name = sname
        self.type = type
        self.price = price
        self.size = size

    def __del__(self):
            print('Object is destroyed') 
    
    def show(self): 
         print(f'ShirtId = {self.id}\t ShirtName = {self.sname}\t Type = {self.type}\t Price = {self.price}\t Size = {self.size}')

s1 = Shirt(101, 'Peter England', 'Formal' )
s2 = Shirt(102, 'T-Shirt', 'Casual', 700, 'Small')

s1.show()
s2.show()

del s2