import random
import math

RED = "\033[31m"
GREEN = "\033[32m"
RESET = "\033[0m"

MINE = f"{RED}¤{RESET}"
FLAG = f"{GREEN}⚑{RESET}"
NEWLINE = "\n"
BLANK = " "

def get_size():
    while True:
        size = input("Vilken storlek ska spelplanen vara? ")
        try:
            size = int(size)
        except ValueError:
            continue
        if size < 1:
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

def make_board(size, difficulty):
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

def feedback(guess, board_true, board_shown):
    print(guess)
    print(board_true[guess])

def minesweeper(board_true, size):
    board_shown = board_true.copy()
    previous_guesses = []
    while True:
        print(''.join(board_shown))
        while True:
            guess = input("Skriv koordinaterna för din gissning (från övre vänstra hörnet): ")
            guess = guess.split()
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
            if board_true[guess] == NEWLINE or guess in previous_guesses:
                continue
            previous_guesses.append(guess)
            board_shown = feedback(guess, board_true, board_shown)
            break

while True:
    size = get_size()
    difficulty = get_difficulty()
    board_true = make_board(size, difficulty)
    minesweeper(board_true, size)