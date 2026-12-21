from hr import Hr
from dev import Devloper
class  Empmanage:
    empDetail={}
    def addEmp(self):
        emp=None
        eid=int(input("Enter the Id of Emp= "))
        if eid in Empmanage.empDetail:
            print("Employee with this id is Allredy Exist ")
        else:
            ename=input("enter the Name= ")
            sal=float(input("enter the Sal= "))
            print("1.HR \n2.Devloper")
            choise=int(input("enter the Choice= "))
            if choise==1:
                com=float(input("Enter the Com of Hr "))
                emp=Hr(eid,ename,sal,com)
            elif choise==2:
                bonus=float(input("Enter the Bonus of Dev  "))
                emp=Devloper(eid,ename,sal,bonus)
            else:
                print("Inavalid choice")
                return
            Empmanage.empDetail[eid]=emp
    def displayEmp(self):
        for i,j in Empmanage.empDetail.items():
            print(f"{i} :{j}")
    def updateEmp(self):
        eid=int(input("Enter the Id of Emp= "))
        if eid  not in Empmanage.empDetail:
            print("Employee with this id is not Exist ")
        else:
            emp = Empmanage.empDetail[eid]
            ch = int(input('1. for Name 2. for sal'))

            if ch == 1:
             name = input("Enter the updated name of employee.")  
             emp.setName(name)
            elif ch == 2:
                sal = float(input('Enter the Number')) 
                emp.setSal(sal)
            print("Emplpoyee name updated successfully.....")
    def searchEmp(self):
        eid=int(input("Enter the Id of Emp= "))
        if eid in Empmanage.empDetail:
            print(f"Your Employee Details = {Empmanage.empDetail[eid]}")
        else:
           print("Employee not exist.....")
    def delEmp(self):
        eid=int(input("Enter the Id of Emp= "))
        if eid in Empmanage.empDetail:
           print(f"Employee with this {eid} deleted Successfully")
           del Empmanage.empDetail[eid]
        else:
            print("Employee with this id is not found.")   