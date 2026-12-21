def prime(n):
    if n < 2:
        return False

    for i in range(2, n):
        if n % i == 0:
            return False

    return True

numbers = [2, 3, 4, 5, 6, 7, 8, 9, 10, 11]

result = list(filter(prime, numbers))

print(result)