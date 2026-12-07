st = int(input("enter 1ST Number: "))
en = int(input('enter 2ST Number: '))

start = min(st , en)
end = max(st , en)
total = 0
for i in range(start , end+1):
    total+= i
print(total)
