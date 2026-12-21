rev_num = lambda n :(n % 10) * 100 + ((n // 10) % 10) * 10 + (n // 100)

print(rev_num(123))