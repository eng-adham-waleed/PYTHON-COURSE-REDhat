def bottle_phrase(count: int) -> str:
    if count == 0:
        return "No more bottles"
    if count == 1:
        return "1 bottle"
    return f"{count} bottles"


def sing_99_bottles(start: int = 99) -> None:
    for count in range(start, 0, -1):
        current = bottle_phrase(count)
        next_count = bottle_phrase(count - 1).lower()

        print(f"{current} of water on the wall!")
        print(f"{current} of water!")
        print("Take one down")
        print("And pass it around")
        print(f"{next_count} of water on the wall!")
        if count > 1:
            print()


if __name__ == "__main__":
    sing_99_bottles()