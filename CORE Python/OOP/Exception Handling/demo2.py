from userdefine import MyException
try:
    num1 = int(input("Enter the number 1:"))
    num2 = int(input("Enter the number 2:"))

    if num2 > 0 :
        print(num1 // num2)

    else:
        raise MyException ("Tune Second Number Zero Enter kiya Hain..")

except MyException as m:
    print(m)

except Exception as e:
    print(e)         