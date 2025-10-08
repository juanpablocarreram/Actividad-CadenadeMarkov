import pygame
import sys
import random

pygame.init()

GRID_WIDTH = 3
GRID_HEIGHT = 3
CELL_SIZE = 100
IMAGE_WIDTH = 50
IMAGE_HEIGHT = 50

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

x_image = pygame.image.load("assets/batman.png")
o_image = pygame.image.load("assets/Superman.png")
x_image = pygame.transform.scale(x_image, (IMAGE_WIDTH, IMAGE_HEIGHT))
o_image = pygame.transform.scale(o_image, (IMAGE_WIDTH, IMAGE_HEIGHT))

screen = pygame.display.set_mode((GRID_WIDTH * CELL_SIZE, GRID_HEIGHT * CELL_SIZE))
pygame.display.set_caption("Tic-Tac-Toe")

grid = [[None for _ in range(GRID_WIDTH)] for _ in range(GRID_HEIGHT)]
turn = "X"
game_over = False
winner = None

def draw_grid():
    for row in range(GRID_HEIGHT):
        for col in range(GRID_WIDTH):
            rect = pygame.Rect(col * CELL_SIZE, row * CELL_SIZE, CELL_SIZE, CELL_SIZE)
            pygame.draw.rect(screen, WHITE, rect, 3)
            if grid[row][col] == "X":
                screen.blit(x_image, (col * CELL_SIZE + (CELL_SIZE - IMAGE_WIDTH) // 2, row * CELL_SIZE + (CELL_SIZE - IMAGE_HEIGHT) // 2))
            elif grid[row][col] == "O":
                screen.blit(o_image, (col * CELL_SIZE + (CELL_SIZE - IMAGE_WIDTH) // 2, row * CELL_SIZE + (CELL_SIZE - IMAGE_HEIGHT) // 2))

def check_winner():
    global winner
    for i in range(GRID_HEIGHT):
        if grid[i][0] == grid[i][1] == grid[i][2] and grid[i][0] is not None:
            winner = grid[i][0]
            return winner
    for j in range(GRID_WIDTH):
        if grid[0][j] == grid[1][j] == grid[2][j] and grid[0][j] is not None:
            winner = grid[0][j]
            return winner
    if grid[0][0] == grid[1][1] == grid[2][2] and grid[0][0] is not None:
        winner = grid[0][0]
        return winner
    if grid[0][2] == grid[1][1] == grid[2][0] and grid[0][2] is not None:
        winner = grid[0][2]
        return winner
    return None

def reset_game():
    global grid, turn, game_over, winner
    grid = [[None for _ in range(GRID_WIDTH)] for _ in range(GRID_HEIGHT)]
    turn = "X"
    game_over = False
    winner = None

while True:
    screen.fill(BLACK)
    
    draw_grid()

    if winner:
        font = pygame.font.Font(None, 36)
        text = font.render(f"{winner} wins!", True, WHITE)
        screen.blit(text, (GRID_WIDTH * CELL_SIZE // 4, GRID_HEIGHT * CELL_SIZE // 2))
    elif game_over:
        font = pygame.font.Font(None, 36)
        text = font.render("It's a tie!", True, WHITE)
        screen.blit(text, (GRID_WIDTH * CELL_SIZE // 4, GRID_HEIGHT * CELL_SIZE // 2))
    else:
        font = pygame.font.Font(None, 36)
        text = font.render(f"Player {turn}'s turn", True, WHITE)
        screen.blit(text, (GRID_WIDTH * CELL_SIZE // 4, GRID_HEIGHT * CELL_SIZE // 2))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.MOUSEBUTTONDOWN and not game_over:
            x, y = event.pos
            row, col = y // CELL_SIZE, x // CELL_SIZE
            if grid[row][col] is None:
                grid[row][col] = turn
                if check_winner():
                    game_over = True
                else:
                    turn = "O" if turn == "X" else "X"

        if event.type == pygame.MOUSEBUTTONDOWN and game_over:
            reset_game()

    pygame.display.update()
