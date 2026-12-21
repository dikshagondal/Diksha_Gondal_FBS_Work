class Student:
    inName = 'FBS'

    def __init__(self,frn,name,bname,):
        self.frn = frn
        self.name = name
        self.bname = bname
        
    

    def display(self):
        print(f"FRN = {self.frn}\t Name = {self.name}\t Batch = {self.bname}\t InName = {self.inName}")  

s1 = Student(4, 'Diksha', 'July/Aug')
s2 = Student(5, 'Dipika', 'July/Aug')

s1.display()
s2.display()

