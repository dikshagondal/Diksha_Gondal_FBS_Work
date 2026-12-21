try:
  num1 = int(input("Enter num1:"))
  num2 = int(input("Enter num2:"))
  print(num1 // num2)

except ZeroDivisionError as e:
  print(f"Zero Division {e}")

except ValueError as v:
  print(f"Value Error {v}") 
  
except Exception as e:
  print("Exception {e}")

else:
  print("I am in else Block.")     

finally:
  print("I am in finally Block.")