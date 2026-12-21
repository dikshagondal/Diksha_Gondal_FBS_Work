def prime(num):
    
    for i in range(2, num):
      if(num % i == 0):
        print(False)
        break
    
    else:
        print(True)    
num =int (input('Enter number:'))
prime(num)
