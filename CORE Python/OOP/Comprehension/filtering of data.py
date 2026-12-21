li = [9, 8, 1, 3, 5]
result = []
#for i in li:
   # result.append(i ** 2)
print(result) 

#WAP to add 10 in esch element of list.
li = [10, 1, 20, 11, 13, 14]
newli =  []
for i in li:
    newli.append( i + 10)
print(newli)

#WAP to print square of odd number from list.
li = [3, 9, 10, 22, 11, 7, 2, 5]
newli = []
for i in li:
    if i % 2 != 0:
        newli.append(i * i)

print(newli)

li = [3, 9, 10, 22, 11, 7, 2, 5]
newli = [x * x for x in li if x % 2 != 0]
print(newli)

li = [1, 3, 5, 7]
dict = {}
for i in li:
    dict[i] = i * i
print(dict)

li =  [1, 3, 5, 7]
dict = {i : i * i for i in range(1, 8)}
print(dict)

