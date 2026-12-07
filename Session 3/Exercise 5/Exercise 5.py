numbers = {0:'zeroo',1:'onee',2:'twoo',3:'threee',4:'fourr',5:'fivee',6:"sixx",7:"sevenn",8:"eightt",9:'ninee'}
JAMES = input("Enter THE Number : ")
print(JAMES)
for i in range(len(JAMES)):
 print(numbers[int(JAMES[i])],end=' ')