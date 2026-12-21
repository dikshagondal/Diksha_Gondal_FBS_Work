list1 = list(range(1, 100001))
list2 = list(range(1, 100001))

result = []

for i in range(len(list1)):
    result.append(list1[i] + list2[i])

print(result)

