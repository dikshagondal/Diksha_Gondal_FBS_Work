
class Shirt:
    increase = 10

    def __init__(self, sid=0, sname="Unknown",
                 type="Casual", price=0, size="Small"):
        self.sid = sid
        self.sname = sname
        self.type = type
        self.price = price
        self.size = size

    def calculate_price(self):
        sizes = {"Small": 0, "Medium": 1, "Large": 2, "XLarge": 3}
        level = sizes[self.size]
        return self.price + (self.price * Shirt.increase * level / 100)

    def ShowBook(self):
        print("Shirt ID:", self.sid)
        print("Shirt Name:", self.sname)
        print("Type:", self.type)
        print("Size:", self.size)
        print("Final Price:", self.calculate_price())

    def __del__(self):
        print("Shirt object destroyed:", self.sname)


s1 = Shirt(1, "Formal Shirt", "Formal", 1000, "Small")
s2 = Shirt(2, "Formal Shirt", "Formal", 1000, "Medium")
s3 = Shirt(3, "Formal Shirt", "Formal", 1000, "Large")
s4 = Shirt(4, "Formal Shirt", "Formal", 1000, "XLarge")

s1.ShowBook()
s2.ShowBook()
s3.ShowBook()
s4.ShowBook()
