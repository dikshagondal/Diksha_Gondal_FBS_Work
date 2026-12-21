def strong(n):
    sum = 0
    temp = n

    while temp > 0:
        d = temp % 10

        fact = 1
        for i in range(1, d + 1):
            fact = fact * i

        sum = sum + fact
        temp = temp // 10

    return sum == n

numbers = [10, 145, 20, 405, 2, 145]

res = list(filter(strong, numbers))

print(res)