class Laptop:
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
    
l1 = Laptop('iPhone16', 'HP', 'Black')
l2 = Laptop('Z Flip7', 'Lenovo', 'Silver') 
print(l1.getCompany())       
l1.display()
l2.display()
l2.setColor("Mint")
l2.display()            