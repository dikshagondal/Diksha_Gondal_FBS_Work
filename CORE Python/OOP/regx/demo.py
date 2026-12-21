import re
txt = input("enter the contact No ")
res = re.search("[89]{1} + [0-9]{9}", txt)
if res:
    print("Valid")
else:
    print("Not Valid")    