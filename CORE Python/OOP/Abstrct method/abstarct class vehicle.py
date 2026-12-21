from abc import ABC , abstractmethod
class Vehicle(ABC):
    def __init__(self, cNo, color):
        self.cno = cNo
        self.color = color

    def getCno(self):
         return self.cno  
    def setCno(self , nno):
        self.cno = nno

    def getColor(self):
             return self.color 
    def setColor(self , ncolor):
            self.color = ncolor

    @abstractmethod
    def brake(self):
         pass

    def __str__(self):
          return f' Che No = {self.cno} Color = {self.color}'

class Car(Vehicle):
      def brake(self):
       print('This is the Brake of car')

c1 = Car(12 , 'White')
print(c1)
c1.brake()
                       
