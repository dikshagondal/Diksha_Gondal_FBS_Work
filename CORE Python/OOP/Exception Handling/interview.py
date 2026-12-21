#try:
#    print("A")
#    raise Exception("I am in try block")
#    print("B")
#except Exception as e:
#    print(e)
#else:
#   print("I am in Else")


#def add():
#    try:
#       return"ABC"
#    finally:
#        print("I am in Finally")

#print(add())


#try:
#    print("Start")
#    try:
#        print(10 // 0)
#    except Exception as e:
#        print("I am in inner Exception" ,e)
#except Exception as e:
#     print("I am in outer Exception=" ,e)
             
try:
    print(10 // 5)
except Exception as e:
    print(e)
else:
    print(10 // 0)
finally:
    print("I am in finally")        
