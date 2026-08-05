# ----------------------------------------
# Tic-Tac-Toe with Simple AI
# CodeOrbit Tech AI Internship
# ----------------------------------------

import random

# Create the board
board = [" " for _ in range(9)]

# Display the board
def print_board():
    print("\n")
    print(board[0] + " | " + board[1] + " | " + board[2])
    print("--+---+--")
    print(board[3] + " | " + board[4] + " | " + board[5])
    print("--+---+--")
    print(board[6] + " | " + board[7] + " | " + board[8])
    print("\n")

# Check winner
def check_winner(player):

    win_positions = [

        [0,1,2],
        [3,4,5],
        [6,7,8],

        [0,3,6],
        [1,4,7],
        [2,5,8],

        [0,4,8],
        [2,4,6]

    ]

    for position in win_positions:
        if all(board[i] == player for i in position):
            return True

    return False

# Check draw
def check_draw():
    return " " not in board

# Player move
def player_move():

    while True:

        try:
            move = int(input("Enter your move (1-9): ")) - 1

            if move < 0 or move > 8:
                print("Invalid position.")
                continue

            if board[move] == " ":
                board[move] = "X"
                break
            else:
                print("Cell already occupied.")

        except ValueError:
            print("Enter numbers only.")

# Simple AI
def computer_move():

    # Try to win
    for i in range(9):
        if board[i] == " ":
            board[i] = "O"
            if check_winner("O"):
                return
            board[i] = " "

    # Block player
    for i in range(9):
        if board[i] == " ":
            board[i] = "X"
            if check_winner("X"):
                board[i] = "O"
                return
            board[i] = " "

    # Take center
    if board[4] == " ":
        board[4] = "O"
        return

    # Take corner
    corners = [0,2,6,8]
    random.shuffle(corners)

    for corner in corners:
        if board[corner] == " ":
            board[corner] = "O"
            return

    # Take remaining
    remaining = []

    for i in range(9):
        if board[i] == " ":
            remaining.append(i)

    if remaining:
        board[random.choice(remaining)] = "O"

# Main Game
print("="*40)
print("     TIC TAC TOE WITH SIMPLE AI")
print("="*40)

print("\nPositions")

print("1 | 2 | 3")
print("--+---+--")
print("4 | 5 | 6")
print("--+---+--")
print("7 | 8 | 9")

print_board()

while True:

    player_move()
    print_board()

    if check_winner("X"):
        print("Congratulations! You Win.")
        break

    if check_draw():
        print("Match Draw.")
        break

    print("Computer is thinking...\n")

    computer_move()
    print_board()

    if check_winner("O"):
        print("Computer Wins.")
        break

    if check_draw():
        print("Match Draw.")
        break