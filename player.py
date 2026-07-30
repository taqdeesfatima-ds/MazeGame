import pygame
from settings import *
import maze

class Player:

    def __init__(self):

        self.row = START_ROW
        self.col = START_COL

        self.moves = 0

        self.win = False

    def draw(self, screen):

        pygame.draw.rect(

            screen,

            BLUE,

            (

                self.col * CELL_SIZE + 5,

                self.row * CELL_SIZE + 5,

                CELL_SIZE - 10,

                CELL_SIZE - 10

            )

        )

    def move(self, dx, dy):

        new_col = self.col + dx
        new_row = self.row + dy

        # Check boundaries
        if new_row < 0 or new_row >= ROWS:
            return

        if new_col < 0 or new_col >= COLS:
            return

        # Collision Detection
        if maze.maze[new_row][new_col] == 1:
            return

        # Move Player
        self.row = new_row
        self.col = new_col

        # Count Moves
        self.moves += 1

        # Goal Check
        if self.row == GOAL_ROW and self.col == GOAL_COL:
            self.win = True

    def reset(self):

        self.row = START_ROW
        self.col = START_COL
        self.moves = 0
        self.win = False