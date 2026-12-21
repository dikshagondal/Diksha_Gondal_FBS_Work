li = [40, 50, 30, 60, 20, 10]
max_number = li[0]
sec_max = 0

for ind in range(1, len(li)):
    if (li[ind] > max_number) :
        sec_max = max_number
        max_number = li[ind]

    elif (li[ind] > sec_max):

         sec_max = li[ind]
        
print(max_number)
print(sec_max)