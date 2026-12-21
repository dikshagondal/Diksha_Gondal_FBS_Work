class Employee:
    def __init__(self, id, name, sal):
        self._id = id
        self._name = name
        self.__sal = sal

    def getId(self):
        return self._id
    def setId(self, nid):
        self._id = nid

    def __str__(self):
        return f'Id = {self._id} Name = {self._name} Sal = {self._sal}'

class Hr(Employee):  
    def __str__ (self):
        print(self._id)    
        return super().__str__()

e1 = Employee(12, "Swaraj", 1234)
print(e1.getId())
e1.setId(19)
print(e1.getId())    