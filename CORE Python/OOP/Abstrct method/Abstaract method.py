from abc import ABC,abstractmethod
class Employee(ABC):
    def __init__(self,id,name,sal):
        self.id = id
        self.name = name
        self.sal = sal


    def getId(self):
        return self.id
    def setId(self,newid):
        self.id = newid


    def getName(self):
        return self.name
    def setName(self,newname):
        self.name = newname


    def getSal(self):
        return self.sal
    def setSal(self,newsal):
        self.sal = newsal

    @abstractmethod
    def calSal(self):
            pass

    def display(self):
        print(f"Id = {self.id}\t Name = {self.name}\t Sal = {self.sal}")

class Hr(Employee):
    def __init__(self,id,name,sal,com):
        super().__init__(id,name,sal)
        self.com = com
    def getCom(self):
        return self.com   
    def setCom(self,ncom):
        self.com = ncom

    def calSal(self):
        print(f'Final salary = {self.sal + self.com}')    
    def display(self):
        super().display() 
        
        print(f'Com = {self.com}\t') 
        

class Developer(Employee):
    def __init__(self,id,name,sal,bonus):
        super().__init__(id,name,sal)
        self.bonus = bonus

    def getBonus(self):
        return self.bonus   
    def setBonus(self,nbonus):
        self.bonus = nbonus

    def calSal(self):
            print(f'Final salary = {self.sal + self.bonus}')     
    def display(self):
        print(f'Bonus = {self.bonus}\t') 
        super().display()    

#e1 = Employee(10, "Sachin", 20000)        
h1 = Hr(18, "Virat", 50000, 1500)
d1 = Developer(63,'Surya',20000,563)

#e1.calSal()
h1.calSal()
d1.calSal()
