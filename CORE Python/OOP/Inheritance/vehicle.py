class Vehicle:
    def __init__(self, name, model, color):
        self.name = name
        self.model = model
        self.color = color

    def getName(self): 
        return self.name
    def setName(self, nName):
        self. name = nName

    def getModel(self):
        return self.model
    def setModel(self, nModel):
        self.model = nModel

    def getColor(self):
        return self.color
    def setColor(self,nColor):
        self.color = nColor

    def display(self):
        print(f'Name = {self.name}\t Model = {self.model}\t Color = {self.color}') 

class Car(Vehicle):
    def __init__(self, name, model, color, price):
        super().__init__(name,model,color)
        self.price = price

    def getPrice(self):
        return self.price
    def setPrice(self, nPrice):
        self.price = nPrice

    def display(self):
        super().display()
        print(f'Price = {self.price}\t')  

class Bike(Vehicle):
    def __init__(self, name, model, color, mileage):
        super().__init__(name, model, color)
        self.mileage = mileage

    def getMileage(self):
        return self.mileage
    def setMileage(self, nMileage):
        self.mileage = nMileage

    def display(self):
        super().display()
        print(f'Mileage = {self.mileage}\t')

v1 = Vehicle('Toyota', 'Fortuner', 'White')
c1 = Car('BMW', 'X5', 'Black', 60000)
b1 = Bike('Honda', 'Shine', 'Red', 60)                

v1.display()
c1.display()
b1.display()
                                   