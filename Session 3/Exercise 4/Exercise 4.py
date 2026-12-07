JAMES=0
BOND = set()
while True:
    JAMES = input('enter a text: ')
    if JAMES == 'end':
        break
    text= JAMES
    if text in BOND:
        JAMES+=1
    else:
     BOND.add(BOND)
print(sorted(JAMES))
print(JAMES)