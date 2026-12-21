#result = []

#for i in range(1, 4):
#    row = []

#    for j in range(1, 4):
#        row.append(i * j)

#    result.append(row)

#print(result)

result = [[i * j for j in range(1, 4)]for i in range(1, 4)]
print(result)