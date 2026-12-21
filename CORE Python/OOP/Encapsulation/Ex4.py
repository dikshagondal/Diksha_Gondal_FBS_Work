class Mobile:
    def __init__(self,model,company,color):
        self.model = model
        self.company = company
        self.color = color

    def getModel(self):
            return self.model
    def setModel(self, newmodel):
            self.model = newmodel
        

    def getCompany(self):
        return self.company
    def setCompany(self, newcompany):
        self.company = newcompany  

    
    def getColor(self):
        return self.color 
    def setColor(self, newcolor):
        self.color = newcolor

    def display(self):
        print(f"Model = {self.model}\t Company = {self.company}\t Color = {self.color}")  

m1 = Mobile('iPhone16', 'Apple', 'Black')
m2 = Mobile('Z Flip7', 'Samsung', 'Silver') 
print(m1.getCompany())       
m1.display()
m2.display()
m2.setColor("Mint")
m2.display()            