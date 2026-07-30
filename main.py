import pygame
import sys
import time

from settings import *
import maze
from player import Player

# Initialize Pygame
pygame.init()

# Create Window
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption(TITLE)

# Clock
clock = pygame.time.Clock()

# Fonts
font = pygame.font.SysFont("Arial", FONT_SIZE)
big_font = pygame.font.SysFont("Arial", 48)

# Create Player
player = Player()

# Start Timer
start_time = time.time()

# Game Loop
running = True

while running:

    clock.tick(FPS)

    # ==========================
    # EVENTS
    # ==========================
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            # Quit
            if event.key == pygame.K_ESCAPE:
                running = False

            # Restart
            if event.key == pygame.K_r:

                maze.generate_maze()

                player.reset()

                start_time = time.time()

            # Player Movement
            if not player.win:

                if event.key == pygame.K_LEFT:
                    player.move(-1, 0)

                elif event.key == pygame.K_RIGHT:
                    player.move(1, 0)

                elif event.key == pygame.K_UP:
                    player.move(0, -1)

                elif event.key == pygame.K_DOWN:
                    player.move(0, 1)

    # ==========================
    # DRAW BACKGROUND
    # ==========================

    screen.fill(WHITE)
    # Top Status Bar
    pygame.draw.rect(screen, (40, 40, 40), (0, 0, WIDTH, 50))

    # ==========================
    # DRAW MAZE
    # ==========================

    for row in range(ROWS):

        for col in range(COLS):

            if maze.maze[row][col] == 1:

                pygame.draw.rect(

                    screen,

                    BLACK,

                    (

                        col * CELL_SIZE,

                        row * CELL_SIZE,

                        CELL_SIZE,

                        CELL_SIZE

                    )

                )

    # ==========================
    # DRAW GOAL
    # ==========================

    pygame.draw.rect(

        screen,

        GREEN,

        (

            GOAL_COL * CELL_SIZE + 5,

            GOAL_ROW * CELL_SIZE + 5,

            CELL_SIZE - 10,

            CELL_SIZE - 10

        )

    )

    pygame.draw.circle(
    screen,
    (255, 255, 0),
    (
        GOAL_COL * CELL_SIZE + CELL_SIZE // 2,
        GOAL_ROW * CELL_SIZE + CELL_SIZE // 2
    ),
    6
    )

    # ==========================
    # DRAW PLAYER
    # ==========================

    player.draw(screen)

    # ==========================
    # TIMER
    # ==========================

    elapsed = int(time.time() - start_time)

    timer_text = font.render(
        f"Time : {elapsed}s",
        True,
        WHITE
    )

    screen.blit(timer_text, (15, 12))

    # ==========================
    # MOVE COUNTER
    # ==========================

    moves_text = font.render(

        f"Moves : {player.moves}",

        True,

        WHITE

    )

    screen.blit(moves_text, (WIDTH // 2 - 60, 12))

    # ==========================
    # WIN MESSAGE
    # ==========================

    if player.win:

      overlay = pygame.Surface((WIDTH, HEIGHT))
      overlay.set_alpha(170)
      overlay.fill((0, 0, 0))
      screen.blit(overlay, (0, 0))

      win_text = big_font.render(
          "YOU WIN!",
          True,
          GREEN
        )

      screen.blit(
          win_text,
          (
              WIDTH // 2 - win_text.get_width() // 2,
              HEIGHT // 2 - 80
          )
        )

      info = font.render(
          f"Moves: {player.moves}    Time: {elapsed}s",
          True,
          WHITE
        )

      screen.blit(
          info,
          (
              WIDTH // 2 - info.get_width() // 2,
              HEIGHT // 2
          )
        )

      restart = font.render(
          "Press R to Play Again",
          True,
          WHITE
        )

      screen.blit(
          restart,
          (
              WIDTH // 2 - restart.get_width() // 2,
              HEIGHT // 2 + 50
          )
       )
    # ==========================
    # GAME CONTROLS
    # ==========================

    help_text = font.render(
    "R: Restart   ESC: Quit",
    True,
    WHITE
    )

    screen.blit(help_text, (WIDTH - 260, 12))

    # ==========================
    # UPDATE DISPLAY
    # ==========================

    pygame.display.update()

# ==========================
# EXIT GAME
# ==========================

pygame.quit()
sys.exit()