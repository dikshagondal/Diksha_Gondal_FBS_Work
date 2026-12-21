class Employee:
    def __init__(self, id, name, sal):
        self.__id = id
        self.__name = name
        self.__sal = sal

    def getId(self):
        return self.__id
    def setId(self, nid):
        self.__id = nid

    def __str__(self):
        return f'Id = {self.__id} Name = {self.__name} Sal = {self.__sal}'

class Hr(Employee):  
    def __str__ (self):
        print(self.__id)    
        return super().__str__()

e1 = Employee(12, "Swaraj", 1234)
print(e1.getId())
e1.setId(19)
print(e1.getId())    