import random
import math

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
            difficulty = int(difficulty)
        except ValueError:
            continue
        if difficulty >= 5 and difficulty <= 25:
            break
    return difficulty

def make_board(size, difficulty):
    board = []
    for i in range(size**2+size):
        if (i+1)%(size+1) == 0:
            board.append("\n")
        else:
            board.append(" ")
    mines_planted = 0
    while True:
        if mines_planted <= math.floor(size**2*(difficulty/100)):
            mine = random.randint(0, size**2+size-1)
            if board[mine] == " ":
                board[mine] = "¤"
                mines_planted += 1
        else:
            break
    return board

def minesweeper(board_true):

while True:
    size = get_size()
    difficulty = get_difficulty()
    board_true = make_board(size, difficulty)
    minesweeper(board_true)