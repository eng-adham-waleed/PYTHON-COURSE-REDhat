XX = 0
YY = set()
while True:
   x= input('Enter YOURR Number :' ) 
   if x == 'end':
      break
   num = int(x)
   if num in YY:
      XX+=1
   else: 
    YY.add(int(x))
print(YY)
print('duplicates:',XX)