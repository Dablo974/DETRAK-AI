import numpy as np
import pandas as pd
import random

board = np.array([[0, 0, 0,0,0],
                  [0, 0, 0,0,0],
                  [0, 0, 0,0,0],
                  [0, 0, 0,0,0],
                  [0, 0, 0,0,0]])
starting = (0,0)

np.random.seed(42)
def init_board():
    start_rand = random.randint(1,6)
    board[starting[0]][starting[1]] = start_rand
    print(f"Starting point initialized with value: {start_rand}")
    return board

def count_lines(line):
    score = 0
    for i in range(len(line) - 1):
        count = 1
        while i < len(line) - 1 and line[i] == line[i + 1]:
            count+=1
            i += 1
        if count > 1:
            match count:
                case 2:
                    score += 2
                case 3:
                    score += 3
                case 4:
                    score += 8
                case 5:
                    score += 10
        i += count - 1
        if i >= len(line) - 1:
            break
        count = 1
    return score

test_line = [1, 2, 2, 2, 1]
print(f"Score for test line: {count_lines(test_line)}")


def calculate_score_simple(board):
    score = 0
    for i in range(board.shape[0]):
        score += count_lines(board[i, :])  # Check rows
        score += count_lines(board[:, i])  # Check columns
    return score

test_matrix = np.array([[1, 2, 2, 2, 1],
                        [5, 5, 6, 6, 1],
                        [1, 1, 1, 2, 2],
                        [2, 1, 1, 2, 3],
                        [2, 2, 4, 4, 2]])      

print(f"Total score for test matrix: {calculate_score_simple(test_matrix)}")

def exist_neighboor(position, board):
    x, y = position
    if x == 0 :
        if y == 0:
            if board[x+1][y] != 0 or board[x][y+1] != 0:
                return True
        elif y == board.shape[1]-1:
            if board[x+1][y] != 0 or board[x][y-1] != 0:
                return True
        else:
            if board[x+1][y] != 0 or board[x][y-1] != 0 or board[x][y+1] != 0:
                return True
    elif x == board.shape[0]-1:
        if y == 0:
            if board[x-1][y] != 0 or board[x][y+1] != 0:
                return True
        elif y == board.shape[1]-1:
            if board[x-1][y] != 0 or board[x][y-1] != 0:
                return True
        else:
            if board[x-1][y] != 0 or board[x][y-1] != 0 or board[x][y+1] != 0:
                return True
    else:
        if y == 0:
            if board[x-1][y] != 0 or board[x+1][y] != 0 or board[x][y+1] != 0:
                return True
        elif y == board.shape[1]-1:
            if board[x-1][y] != 0 or board[x+1][y] != 0 or board[x][y-1] != 0:
                return True
        else:
            if board[x-1][y] != 0 or board[x+1][y] != 0 or board[x][y-1] != 0 or board[x][y+1] != 0:
                return True
    return False
def get_valid_moves(board):
    valid_moves = []
    for i in range(board.shape[0]):
        for j in range(board.shape[1]):
            if board[i][j] == 0:
                if exist_neighboor((i,j), board):
                    valid_moves.append((i, j))
    return valid_moves

def place_piece(board, position, value, valid_positions):
    board[position[0]][position[1]] = value
    valid_positions.remove(position)
    return board, valid_positions

def print_board(board):
    df = pd.DataFrame(board)
    print(df)

def launch_game():
    board = init_board()
    for i in range(12):
        valid_positions = get_valid_moves(board)
        value1 , value2 = random.randint(1,6), random.randint(1,6)
        print_board(board)
        input_user = input(f"Choose position to place value {value1} from valid positions {valid_positions}: ")
        pos = tuple(map(int, input_user.strip("()").split(",")))
        board, valid_positions = place_piece(board, pos, value1, valid_positions)
        print_board(board)
        input_user = input(f"Choose position to place value {value2} from valid positions {valid_positions}: ")
        pos = tuple(map(int, input_user.strip("()").split(",")))
        board, valid_positions = place_piece(board, pos, value2, valid_positions)
    print_board(board)
    final_score = calculate_score_simple(board)
    print(f"Final Score: {final_score}")

launch_game()