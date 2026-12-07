def get_positive_int():
    t = input("Enter a Positive PERSON : ").strip()

    if t.isdigit():
        number = int(t)
        if number > 0:
            return number

    return 0

result = get_positive_int()

if result == 0:
    print(" GIVE ME A LARGER POSITIVE PERSON BIGGER THAN ZEROO.")
else:
    print(f"Valid Positive PERSONN : {result}")