import random
from settings import *

# 1 = Wall
# 0 = Path

maze = []


def create_empty_maze():
    global maze

    maze = []

    for row in range(ROWS):
        maze.append([1] * COLS)


def is_valid(row, col):
    return (
        row > 0
        and row < ROWS - 1
        and col > 0
        and col < COLS - 1
    )


def get_neighbors(row, col):

    neighbors = [

        (row - 2, col),

        (row + 2, col),

        (row, col - 2),

        (row, col + 2)

    ]

    random.shuffle(neighbors)

    return neighbors


def carve_passages(row, col, visited):

    visited.add((row, col))

    maze[row][col] = 0

    for next_row, next_col in get_neighbors(row, col):

        if not is_valid(next_row, next_col):
            continue

        if (next_row, next_col) in visited:
            continue

        wall_row = row + (next_row - row) // 2
        wall_col = col + (next_col - col) // 2

        maze[wall_row][wall_col] = 0

        carve_passages(next_row, next_col, visited)


def generate_maze():

    create_empty_maze()

    visited = set()

    carve_passages(1, 1, visited)

    # Open Start & Goal
    maze[START_ROW][START_COL] = 0
    maze[GOAL_ROW][GOAL_COL] = 0

    # Add some random openings
    for _ in range(25):

        r = random.randrange(1, ROWS - 1)
        c = random.randrange(1, COLS - 1)

        maze[r][c] = 0


# Generate maze when game starts
generate_maze()