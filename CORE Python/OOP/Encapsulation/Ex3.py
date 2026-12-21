class Student:
    def __init__(self,name,rollno,marks):
        self.name = name
        self.rollno = rollno
        self.marks = marks

    def getName(self):
        return self.name
    def setName(self, newname):
        self.name = newname  

    def getRollno(self):
        return self.rollno
    def setRollno(self, newrollno):
        self.rollno = newrollno

    def getMarks(self):
        return self.marks 
    def setMarks(self, newmarks):
        self.marks = newmarks

    def display(self):
        print(f"Name = {self.name}\t Rollno = {self.rollno}\t Marks = {self.marks}")  

s1 = Student("Diksha", 4, 90)
s2 = Student("Sakshi", 5, 98) 
print(s1.getName())       
s1.display()
s2.display()
s2.setRollno(6)
s2.display()            