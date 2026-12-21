class Animal:
    def __init__(self, name, age, color):
        self.name = name
        self.age = age
        self.color = color

    def getName(self):
        return self.name    
    def setName(self, nName):
        self.name = nName

    def getAge(self):
            return self.age   
    def setAge(self, nAge):
            self.age = nAge

    def getColor(self):
            return self.color    
    def setColor(self, nColor):
            self.color = nColor

    def __str__(self):
          return f'Name = {self.name}\t Age = {self.age}\t Color = {self.color}'  

class Dog(Animal):
    def __init__(self, name, age, color, breed):
            super().__init__(name, age, color)
            self.breed = breed

    def getBreed(self):
                return self.breed   
    def setBreed(self, nBreed):
                self.breed = nBreed

    def __str__(self):
          return super().__str__() + f'\t Breed = {self.breed}'
    
class Cat(Animal):
    def __init__(self, name, age, color, food):
        super().__init__(name, age, color)
        self.food = food

    def getFood(self):
        return self.food

    def setFood(self, nFood):
        self.food = nFood

    def __str__(self):
              return super().__str__() + f'\t Food = {self.food}'
        

a1 = Animal('Lion', 5, 'Golden')
d1 = Dog('Ruby',3,'Brown', 'Labrador') 
c1 = Cat('Kitty', 2, 'White', 'Fish')

print(a1)
print(d1)
print(c1)