def armstrong(num):
    temp = num
    sum = 0

    while temp > 0:
        d = temp % 10
        temp = temp // 10
        sum = sum + d ** 3

    return sum == num

numbers = [100, 153, 200, 370, 400, 407]

res = list(filter(armstrong, numbers))

print(res)