class Student:
    stCount = 0

    def __init__(self,frn,name,bname):
        self.frn = frn
        self.name = name
        self.bname = bname
        Student.stCount += 1

    def display(self):
        print(f'FRN = {self.frn}\t Name = {self .name}\t Batch = {self.bname}\t Student Count = {Student.stCount}')

class PlacedStudent(Student):
    def __init__(self,frn,name,bname,cName):
        super().__init__(frn,name,bname)
        self.cName = cName

    def setCname(self,cName):
        self.cName = cName
    def getCname(self):
        return self.cName
    def display(self):

        print(f'Company name = {self.cName}')
        super().display()
s1 = Student(12,'Gaurav','April')
s2 = Student(1,'Atharv','July/Aug')
s3 = Student(53,'Rutika','July/Aug')
s4 = PlacedStudent(37,'Shivraj','July/Aug','TCS')
s5 = PlacedStudent(18,'Virat','July/Aug','One8')
print(Student.stCount)
          
