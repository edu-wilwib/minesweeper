def get_size():
    while True:
        size = input("Vilken storlek ska spelplanen vara? ")
        try:
            size = int(size)
        except ValueError:
            continue
        break
    return size

def get_difficulty():
    while True:
        difficulty = input("Hur många procent av rutorna ska ha minor? ")
        try:
            difficulty = int(size)
        except ValueError:
            continue
        if difficulty >= 5 and difficulty <= 25:
            break
    return difficulty

