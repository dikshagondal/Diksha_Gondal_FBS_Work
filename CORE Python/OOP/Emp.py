class Employee:

    def __init__(self):
        print('Iam in constructor of employee',id(self))
    def display(self):
        print('I am from display of of employee')
e1 = Employee() #employee.display(e1)
e2 = Employee()         
     