class Student:
    inName = 'FBS'
    @staticmethod
    def setInName(niname):
        Student.inName = niname

    def __init__(self,frn,name,bname,):
        self.frn = frn
        self.name = name
        self.bname = bname
        #self.inname = inname

    

    def display(self):
        print(f"FRN = {self.frn}\t Name = {self.name}\t Batch = {self.bname}\t InName = {Student.inName}")  

s1 = Student(4, 'Diksha', 'July/Aug')
s2 = Student(5, 'Dipika', 'July/Aug')

s1.display()
s2.display()

Student.setInName('First Bit Solutions')

s1.display()
s2.display()

