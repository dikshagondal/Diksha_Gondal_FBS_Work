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

    def __str__(self):
        return f'Name = {self.name}\t Model = {self.model}\t Color = {self.color}'

class Car(Vehicle):
    def __init__(self, name, model, color, price):
        super().__init__(name,model,color)
        self.price = price

    def getPrice(self):
        return self.price
    def setPrice(self, nPrice):
        self.price = nPrice

    def __str__(self):
        return super().__str__() + f'\tPrice = {self.price}' 

class Bike(Vehicle):
    def __init__(self, name, model, color, mileage):
        super().__init__(name, model, color)
        self.mileage = mileage

    def getMileage(self):
        return self.mileage
    def setMileage(self, nMileage):
        self.mileage = nMileage

    def __str__(self):
            return super().__str__() + f'\tMileage = {self.mileage}' 
    
v1 = Vehicle('Toyota', 'Fortuner', 'White')
c1 = Car('BMW', 'X5', 'Black', 60000)
b1 = Bike('Honda', 'Shine', 'Red', 60)                

print(v1)
print(c1)
print(b1)