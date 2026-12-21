#1. Direct import 
# import MyPackage.module1
# import MyPackage.module2
# MyPackage.module1.greet('Aswin', 'WelCome')
# MyPackage.module2.add(12, 2)



#2 From package name .module name import member.
#From MyPackage.module1 import greet.
# greet("Sachin", "Good Morning")

#3 From packagename.modulename import members.
# from MyPackage.module2 import add,data
#add(12, 3)
#print(data)


#4 From package name.modulename impport all.
# from MyPackage.module2 import *
#add(12, 3)
#print(data)

#1. Alice Name
import MyPackage.module1 as mi
import MyPackage.module2 as m2
m2.add(9, 1)
print(m2.data)