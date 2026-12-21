def palindrome(n):
    temp = n
    rev = 0
    while temp > 0:
        d = temp % 10
        temp = temp // 10
        rev = rev * 10 + d

    if rev == n:  
        return True 

    else:
        return False

numbers = [10, 11, 32, 121, 101, 1445,]

res = list(filter(palindrome,numbers))

print(res)
    