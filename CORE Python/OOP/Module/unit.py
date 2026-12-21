#1. Direct import.
#import demo1
#demo1.add(12, 4)
#print(demo1.a)

#2. from module name.
#from demo1 import add
#from demo1 import a
#add(12, 4)
#print(a)

#3. From module name import members.
#from demo1 import add, a
#print(a)
#add(12, 3)

#4. From module name import all.
#from demo1 import*
#add(12, 3)

#5. Alice Name.
import demo1 as d
print(d)
