import random
import math

RED = "\033[31m"
GREEN = "\033[32m"
BOLD = "\033[1m"
RESET = "\033[0m"

MINE = f"{RED}¤{RESET}"
EXPLOSION = f"{BOLD}{RED}@{RESET}"
FLAG = f"{BOLD}{GREEN}P{RESET}"
HIDDEN = "#"
NEWLINE = "\n"
BLANK = " "

def get_size():
    while True:
        size = input("Vilken storlek ska spelplanen vara? ")
        try:
            size = int(size)
        except ValueError:
            continue
        if size < 1 or size >= 1000:
            continue
        break
    return size

def get_difficulty():
    while True:
        difficulty = input("Hur många procent av rutorna ska ha minor? ")
        try:
            difficulty = int(difficulty)
        except ValueError:
            continue
        if difficulty >= 5 and difficulty <= 25:
            break
    return difficulty

def get_adjacent(c, s, board_true):
    adjacent = []
    for i in [c-s-2, c-s-1, c-s, c-1, c+1, c+s, c+s+1, c+s+2]:
        if 0 <= i < len(board_true) and board_true[i] != NEWLINE:
            adjacent.append(i)
    return adjacent

def make_board(size, difficulty, guess):
    while True:
        board = []
        for i in range(size**2+size):
            if (i+1)%(size+1) == 0:
                board.append(NEWLINE)
            else:
                board.append(BLANK)
        mines_planted = 0
        while True:
            if mines_planted < math.floor(size**2*(difficulty/100)):
                mine = random.randint(0, size**2+size-1)
                if board[mine] == BLANK:
                    board[mine] = MINE
                    mines_planted += 1
            else:
                break
        for i in range(len(board)):
            if not board[i] == NEWLINE and not board[i] == MINE:
                number = 0
                for j in get_adjacent(i, size, board):
                    if board[j] == MINE:
                        number += 1
                if number == 0:
                    board[i] = BLANK
                else:
                    board[i] = str(number)
        if board[guess] == BLANK:
            break
    return board

def get_coord(old, size):
    if not isinstance(old, list):
        raise TypeError("Cartesian coordinates are not a list.")
    elif (
        len(old) != 2 or not isinstance(old[0],int) or not isinstance(old[1],int)
        or isinstance(old[0],bool) or isinstance(old[1],bool)):
        raise TypeError("Cartesian coordinates are not two integers.")
    elif old[0] > size or old[1] > size or old[0] < 1 or old[1] < 1:
        raise ValueError("Coordinates are outside the board.")
    new = (old[1]-1)*(size+1)+old[0]-1
    return new

def feedback(guess, board_true, board_shown, size):
    if board_true[guess] == MINE:
        return "loss"
    elif board_true[guess] == BLANK:
        to_check = [guess]
        board_shown[guess] = board_true[guess]
        while len(to_check) > 0:
            current = to_check.pop(0)
            for adjacent in get_adjacent(current, size, board_true):
                if board_shown[adjacent] == HIDDEN:
                    board_shown[adjacent] = board_true[adjacent]
                    if board_true[adjacent] == BLANK:
                        to_check.append(adjacent)
    else:
        board_shown[guess] = board_true[guess]
    return board_shown

def print_board(board, size):
    width = len(str(size))
    header = " "*(width+1)+''.join(f"{col:>{width}} " for col in range(1,size+1))
    print(header)
    row = 1
    output = [f"{row:>{width}} "]
    for i in board:
        if i == NEWLINE:
            output.append(NEWLINE)
            row+=1
            if row <= size:
                output.append(f"{row:>{width}} ")
        else:
            output.append(f"{' '*(width - 1)}{i} ")
    print(''.join(output), end='')

def game_over(outcome, board_true, size, guess=None):
    if outcome == "win":
        print_board(board_true, size)
        print("Du vann!")
    else:
        board_true[guess] = EXPLOSION
        print_board(board_true, size)
        print("Du förlorade!")

def minesweeper(size):
    first_guess = True
    previous_guesses = []
    board_shown = []
    for i in range(size**2+size):
        if (i+1)%(size+1) == 0:
            board_shown.append(NEWLINE)
        else:
            board_shown.append(HIDDEN)
    while True:
        if not first_guess:
            if board_shown == "loss":
                game_over("loss", board_true, size, guess)
                break
            won = True
            for i in range(len(board_true)):
                if not board_true[i] == MINE:
                    if not board_true[i] == board_shown[i]:
                        won = False
                        break
            if won:
                game_over("win", board_true, size)
                break
        print_board(board_shown, size)
        while True:
            guess = input('Skriv koordinaterna för din gissning (från övre vänstra hörnet) samt "f" för flagga: ')
            guess = guess.split()
            if len(guess) == 3 and (guess[2].lower() == "f" or guess[2].lower() == "p"):
                flag = True
                guess.pop(2)
            else:
                flag = False
            if len(guess) != 2:
                continue
            try:
                guess[0] = int(guess[0])
                guess[1] = int(guess[1])
            except ValueError:
                continue
            try:
                guess = get_coord(guess, size)
            except (ValueError, TypeError):
                continue
            if (guess+1)%(size+1) == 0:
                continue
            if guess in previous_guesses:
                if flag and board_shown[guess] == FLAG:
                    board_shown[guess] = HIDDEN
                    previous_guesses.remove(guess)
                    break
                else:
                    continue
            if flag:
                board_shown[guess] = FLAG
                previous_guesses.append(guess)
                break
            previous_guesses.append(guess)
            if first_guess:
                board_true = make_board(size, difficulty, guess)
            board_shown = feedback(guess, board_true, board_shown, size)
            first_guess = False
            break

while True:
    size = get_size()
    difficulty = get_difficulty()
    minesweeper(size)
    while True:
        igen = input("Vill du spela igen? (j/n) ")
        if igen.lower() == "j" or igen.lower() == "n":
            break
    if igen.lower() == "n":
        break
print("Programmet avslutades normalt.")