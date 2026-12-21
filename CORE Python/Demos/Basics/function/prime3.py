def prime():
    num =int(input('Enter number:'))

    for i in range(2, num):
        if num % i == 0:
            return False

    return True

res =  prime()

print(res)    
