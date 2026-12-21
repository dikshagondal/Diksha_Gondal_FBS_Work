li = [1, 3, 2, 5, 8, 16]
newli = []
for x in li:
    if x % 2 == 0:
        newli.append('Even')
    else:
        newli.append('Odd')  
print(newli)          

li = [1, 3, 2, 5, 8, 16]
newli = ['even' if x % 2 == 0 else 'odd' for x in li]
print(newli)

