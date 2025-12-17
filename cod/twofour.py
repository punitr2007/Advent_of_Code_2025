"""2048 Game (Simplified & Clean Version)
   Based on Al Sweigart's version from 'The Big Book of Small Python Projects'.
"""

import random
import sys

BLANK = ''  # Represents an empty space


def main():
    print("""
2048 Game
---------
Slide all the tiles on the board in one of four directions.
Tiles with the same number combine into larger-numbered tiles.
A new 2 tile is added to the board after each move.
You win if you can create a 2048 tile.
You lose if the board fills up before then.
""")

    input("Press Enter to start...")

    gameBoard = getNewBoard()

    while True:
        drawBoard(gameBoard)
        print("Score:", getScore(gameBoard))

        move = askForPlayerMove()
        gameBoard = makeMove(gameBoard, move)
        addTwoToBoard(gameBoard)

        if isFull(gameBoard):
            drawBoard(gameBoard)
            print("Game Over! Thanks for playing.")
            sys.exit()


def getNewBoard():
    """Creates and returns a new 4x4 game board."""
    board = {}

    # Initialize all spaces to blank
    for x in range(4):
        for y in range(4):
            board[(x, y)] = BLANK

    # Add two starting tiles
    placed = 0
    while placed < 2:
        pos = (random.randint(0, 3), random.randint(0, 3))
        if board[pos] == BLANK:
            board[pos] = 2
            placed += 1

    return board


def drawBoard(board):
    """Displays the 4x4 board."""
    labels = []
    for y in range(4):
        for x in range(4):
            tile = board[(x, y)]
            labels.append(str(tile).center(5))

    print("""
+-----+-----+-----+-----+
|{}|{}|{}|{}|
+-----+-----+-----+-----+
|{}|{}|{}|{}|
+-----+-----+-----+-----+
|{}|{}|{}|{}|
+-----+-----+-----+-----+
|{}|{}|{}|{}|
+-----+-----+-----+-----+
""".format(*labels))


def getScore(board):
    """Returns the sum of all tiles on the board."""
    score = 0
    for x in range(4):
        for y in range(4):
            if board[(x, y)] != BLANK:
                score += board[(x, y)]
    return score


def combineTilesInColumn(column):
    """Combines tiles within a column list."""
    combined = [tile for tile in column if tile != BLANK]
    while len(combined) < 4:
        combined.append(BLANK)

    for i in range(3):
        if combined[i] == combined[i + 1] and combined[i] != BLANK:
            combined[i] *= 2
            for j in range(i + 1, 3):
                combined[j] = combined[j + 1]
            combined[3] = BLANK

    return combined


def makeMove(board, move):
    """Moves tiles in the given direction ('W', 'A', 'S', 'D')."""
    if move == 'W':
        directions = [[(x, y) for y in range(4)] for x in range(4)]
    elif move == 'A':
        directions = [[(x, y) for x in range(4)] for y in range(4)]
    elif move == 'S':
        directions = [[(x, y) for y in reversed(range(4))] for x in range(4)]
    elif move == 'D':
        directions = [[(x, y) for x in reversed(range(4))] for y in range(4)]

    newBoard = {}

    for spaces in directions:
        column = [board[space] for space in spaces]
        combined = combineTilesInColumn(column)
        for i in range(4):
            newBoard[spaces[i]] = combined[i]

    return newBoard


def askForPlayerMove():
    """Prompts user for the next move."""
    print("Enter move (W/A/S/D) or Q to quit:")
    while True:
        move = input("> ").upper()
        if move == 'Q':
            print("Thanks for playing!")
            sys.exit()
        if move in ('W', 'A', 'S', 'D'):
            return move
        print('Invalid input. Enter W, A, S, D, or Q.')


def addTwoToBoard(board):
    """Adds a new tile with value 2 at a random empty position."""
    while True:
        pos = (random.randint(0, 3), random.randint(0, 3))
        if board[pos] == BLANK:
            board[pos] = 2
            return


def isFull(board):
    """Returns True if there are no blank spaces."""
    for x in range(4):
        for y in range(4):
            if board[(x, y)] == BLANK:
                return False
    return True


# Run the game
if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        sys.exit()
