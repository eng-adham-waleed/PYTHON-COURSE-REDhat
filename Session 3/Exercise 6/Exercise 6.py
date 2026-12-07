counts = {}
while True:
    text = input("Enter YOUR Text : ")
    if text == "end":
        break
    for word in text.lower().split():
        counts[word] = counts.get(word, 0) + 1

print("Alphabetic BROO :")
for word in sorted(counts.keys()):
    print(f"{word}: {counts[word]}")

print("frequency:")
for word in sorted(counts.keys(), key=counts.get, reverse=True):
    print(f"{word}: {counts[word]}")