class Car:
    def __init__(self,model,color,company):
        self.model = model
        self.color = color
        self.company = company

    def getModel(self):
        return self.model
    def setModel(self, newmodel):
        self.model = newmodel  

    def getColor(self):
        return self.color
    def setColor(self, newcolor):
        self.color = newcolor

    def getCompany(self):
        return self.company 
    def getCompany(self, newcompany):
        self.company = newcompany

    def display(self):
        print(f"Model = {self.model}\t Color = {self.color}\t Company = {self.company}")  

c1 = Car("Swift", "Red", "Maruti")
c2 = Car("Sierra", "Yellow", "TATA") 
print(c1.getModel())       
c1.display()
c2.display()
c2.setColor("Red")
c2.display()            