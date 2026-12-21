class Shape:
    def __init__(self, color):
        self.color = color

    def getColor(self):
        return self.color
    def setColor(self, nColor):
        self.color = nColor

class Shape:
    def __init__(self, color):
        self.color = color

    def getColor(self):
        return self.color
    def setColor(self, nColor):
        self.color = nColor

    def calArea(self):
        print('Area is not defined')
    
    
    def display(self):
        print(f'Color = {self.color}')


class Circle(Shape):
    def __init__(self, color, radius):
        super().__init__(color)
        self.radius = radius

    def getRadius(self):
        return self.radius
    def setRadius(self, nRadius):
        self.radius = nRadius

    def calArea(self):
        print(f'Circle Area = {3.14 * self.radius * self.radius}')
    

    def display(self):
        super().display()
        print(f'Radius = {self.radius}')


class Rectangle(Shape):
    def __init__(self, color, length, width):
        super().__init__(color)
        self.length = length
        self.width = width

    def getLength(self):
        return self.length
    def setLength(self, nLength):
        self.length = nLength

    def getWidth(self):
        return self.width
    def setWidth(self, nWidth):
        self.width = nWidth

    def calArea(self):
        print(f'Rectangle Area = {self.length * self.width}')
    

    def display(self):
        super().display()
        print(f'Length = {self.length}\t Width = {self.width}')



s1 = Shape('Blue')
c1 = Circle('Red', 5)
r1 = Rectangle('Green', 10, 6)

s1.calArea()
c1.calArea()
r1.calArea()
    