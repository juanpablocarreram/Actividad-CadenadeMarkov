import pygame
import sys
import random
from gridworld.grid import Grid

# Initialize Pygame
pygame.init()

# Grid dimensions
grid_width = 5
grid_height = 5

# Load the Batman image
batman_image = pygame.image.load("assets/batman.png")
batman_image = pygame.transform.scale(batman_image, (90, 90))  # Scale image to fit the grid cells

# Initialize the grid
grid = Grid(grid_width, grid_height, 90, 90, title='Batman Random Walk', margin=1, framerate=1)

# Initial position of Batman (center of the grid)
x, y = grid_width // 2, grid_height // 2
grid[x, y] = 'O'

def draw_batman(grid, cell_dimensions):
    """Function to draw the Batman image in the given grid cell."""
    grid.screen.blit(batman_image, cell_dimensions)

# Set the drawing function for the 'O' character
grid.set_drawaction('O', draw_batman)

def tick():
    global x, y
    old_x, old_y = x, y
    # Generate a random number to decide the direction of movement
    value = random.random()
    
    if value < 0.25 and y > 0:  # Move up
        y -= 1
    elif value >= 0.25 and value < 0.5 and y < grid_height - 1:  # Move down
        y += 1
    elif value >= 0.5 and value < 0.75 and x > 0:  # Move left
        x -= 1
    elif value >= 0.75 and x < grid_width - 1:  # Move right
        x += 1

    # Clear the previous position
    grid[old_x, old_y] = ''
    
    # Set the new position with Batman ('O')
    grid[x, y] = 'O'

# Set the tick function to be called periodically
grid.set_timer_action(tick)

# Main loop
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    grid.run()
