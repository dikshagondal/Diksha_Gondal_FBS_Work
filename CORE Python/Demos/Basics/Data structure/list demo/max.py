li = [40, 50, 30, 60, 20, 10]
max_number = li[0]

for ind in range(1, len(li)):
    if (li[ind] > max_number) :
        
        max_number = li[ind]

print('Maximum number:', max_number)        