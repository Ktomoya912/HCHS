"""STEP 05：上下左右。TODOを埋めてGUIで確認しよう。"""

import random

SIZE = 4
EXAMPLE = [[2, 0, 4, 0], [0, 8, 0, 16], [32, 0, 0, 0], [0, 0, 0, 0]]
WIN_EXAMPLE = [[1024, 1024, 0, 0], [2, 4, 8, 16], [32, 64, 128, 256], [0, 0, 0, 0]]
LOSE_EXAMPLE = [[2, 4, 2, 4], [4, 2, 4, 2], [2, 4, 2, 4], [4, 2, 4, 2]]

def empty_board():
    return [[0 for _ in range(SIZE)] for _ in range(SIZE)]

def load_example():
    return [row[:] for row in EXAMPLE]

def add_random_tile(board):
    empty = []
    for r in range(SIZE):
        for c in range(SIZE):
            if board[r][c] == 0:
                empty.append((r, c))
    if not empty:
        return False
    r, c = random.choice(empty)
    board[r][c] = 4 if random.random() < 0.1 else 2
    return True

def compress_left(row):
    result = []
    for number in row:
        if number != 0:
            result.append(number)
    while len(result) < SIZE:
        result.append(0)
    return result

def merge_left(row):
    values = [v for v in row if v != 0]
    result = []
    score = 0
    i = 0
    while i < len(values):
        if i + 1 < len(values) and values[i] == values[i + 1]:
            value = values[i] * 2
            result.append(value)
            score += value
            i += 2
        else:
            result.append(values[i])
            i += 1
    while len(result) < SIZE:
        result.append(0)
    return result, score

def move_board(board, direction):
    # TODO 05: 行の左右反転・列の取り出しを使って4方向へ移動しよう
    # まずは左移動以外の処理をここに実装してみよう
    new = empty_board()
    total = 0
    for index in range(SIZE):
        if direction in ("left", "right"):
            line = board[index][:]
        else:
            line = [board[r][index] for r in range(SIZE)]
        if direction in ("right", "down"):
            line.reverse()
        line, points = merge_left(line)
        if direction in ("right", "down"):
            line.reverse()
        total += points
        for pos, value in enumerate(line):
            if direction in ("left", "right"):
                new[index][pos] = value
            else:
                new[pos][index] = value
    return new, total

def apply_move(board, direction):
    new, points = move_board(board, direction)
    if new == board:
        return board, 0, False
    add_random_tile(new)
    return new, points, True

def is_won(board):
    return any(value >= 2048 for row in board for value in row)

def is_game_over(board):
    if any(0 in row for row in board):
        return False
    for r in range(SIZE):
        for c in range(SIZE):
            if c + 1 < SIZE and board[r][c] == board[r][c + 1]:
                return False
            if r + 1 < SIZE and board[r][c] == board[r + 1][c]:
                return False
    return True

if __name__ == "__main__":
    try:
        from . import ui
    except ImportError:
        import ui
    ui.launch(__import__("sys").modules[__name__], 5)
