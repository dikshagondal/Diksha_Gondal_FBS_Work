class Student:
    def __init__(self, StudentId, name, age, percentage):
        self.StudentId = StudentId
        self.name = name
        self.age = age
        self.percentage = percentage

    def display(self):
        print(f'StundId = {self.StudentId}\t Name = {self.name}\t Age = {self.age}\t Percentage = {self.percentage}')  

    def Accept(self): 
        self.StudentId = int(input('Enter Student Id: '))  
        self.name = input('Enter Name: ')   
        self.age = int(input('Enter Age: '))
        self.percentage = float(input('Enter Percentage: '))

    def CalculateRank(self):
       if self.percentage >= 75:
           return "Distinction"
       elif self.Percentage >= 60:
           return "First Class"
       elif self.Percentage >= 50:
          return "Second Class"
       else:
          return "Fail"   

    def __str__(self):
       return f"Student ID: {self.StudentId}, Name: {self.name}, Age: {self.age}, Percentage: {self.percentage}, Rank = {self.CalculateRank()}"  

class EnggStudent(Student):
    def __init__(self, StudentId, name, age, percentage, Branch, InternalMarks):
        super().__init__(StudentId, name, age, percentage)
        self.Branch = Branch 
        self.InternalMarks = InternalMarks

    def display(self):
               super().display()
               print(f'Branch = {self.Branch}\t Internal Marks = {self.InternalMarks}')

    def Accept(self): 
            super().Accept()
            self.Branch = input('Enter Branch: ') 
            self.InternalMarks = int(input('Enter Internal Marks: ') )  

    def CalculateRank(self):
        total = (self.percentage + self.InternalMarks) / 2

        if total >= 75:
            return "Distinction"
        elif total >= 60:
            return "First Class"
        elif total >= 50:
            return "Second Class"
        else:
            return "Fail"
        
    def __str__(self):
        return super().__str__() + f'Branch: {self.Branch}, Internal Marks: {self.InternalMarks}'          

class MedicalStudent(Student):
    def __init__(self, StudentId, name, age, percentage, Specialization, InternshipMarks):
        super().__init__(StudentId, name, age, percentage)
        self.Specialization = Specialization 
        self.InternshipMarks = InternshipMarks

    def display(self):
               super().display()
               print(f'Specialization = {self.Specialization}\t Internship Marks = {self.InternshipMarks}')

    def Accept(self): 
            super().Accept()
            self.Specialization = input('Enter Specialization: ')  
            self.InternshipMarks = int(input('Enter Internship Marks: ') )  

    def CalculateRank(self):
        total = (self.percentage + self.InternshipMarks) / 2

        if total >= 75:
            return "Distinction"
        elif total >= 60:
            return "First Class"
        elif total >= 50:
            return "Second Class"
        else:
            return "Fail"
        
    def __str__(self):
        return super().__str__() + f'Specialization: {self.Specialization}, Internship  Marks: {self.InternshipMarks}'          
        
class College:        
    def __init__(self, n):
         self.n = n
         self.students = []

    def AddStudent(self, student):
         if len(self.students) < self.n:
              self.students.append(student) 
              print("Student added successfully")
     
         else:
              print('Collage is full') 

    def GetStudent(self, sid):
      for student in self.students:
        if student.StudentId == sid:
            return student
        
      return None    

    def RemoveStudent(self, sid):
     student = self.GetStudent(sid)

     if student is not None:
        self.students.remove(student)
        print("Student removed")
     else:
        print("Student not found")           

    def __str__(self):
        if len(self.students) == 0:
            return "No students in college"

        return "\n".join(str(student) for student in self.students)

c1 = College(3)

s1 = Student(101, "Diksha", 23, 85)
s2 = EnggStudent(102, "Priya", 22, 80, "IT", 90)
s3 = MedicalStudent(103, "Neha", 23, 75, "Surgery", 85)

c1.AddStudent(s1)
c1.AddStudent(s2)
c1.AddStudent(s3)

print("\t All Students:")
print(c1)

print("\t Search Student:")
student = c1.GetStudent(102)

if student is not None:
    student.display()
else:
    print("Student not found")

print("\t Remove Student:")
c1.RemoveStudent(103)

print("\t Students After Removal:")
print(c1)
     