#1. pass
#for i in range(1 , 10):

#2. break
#for i in range(1,10):
#   if(i == 4):
#     break

#3. continue: to stop perticular iteration
#for i in range(1,10):
#   if(i == 4):
#       continue

#4. else: will execute when loop executed successfully.
for i in range(1,10):
    if(i == 4):
        break
    print(i)
else:
    print('Else block executed')    