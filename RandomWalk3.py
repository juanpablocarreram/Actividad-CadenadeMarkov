import pygame
import random

# Inicialización de pygame
pygame.init()

# Dimensiones de la pantalla y del tablero
screen_width = 600
screen_height = 600
board_width = 10
board_height = 10
cell_size = screen_width // board_width  # Calculamos el tamaño de cada celda

# Colores
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)  # Color de la celda de salida
GRAY = (169, 169, 169)  # Color para las paredes

# Crear la ventana
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Laberinto de Batman")

# Posición inicial de Batman
x = 5
y = 5

# Laberinto: 0 es espacio libre, 1 es pared, 2 es la salida
maze = [
    [0, 1, 0, 0, 0, 0, 0, 1, 0, 0],
    [0, 1, 0, 1, 0, 1, 0, 1, 0, 0],
    [0, 1, 0, 1, 0, 0, 0, 1, 0, 0],
    [0, 0, 0, 1, 1, 0, 1, 1, 1, 0],
    [0, 1, 0, 0, 0, 0, 1, 0, 0, 0],
    [0, 1, 1, 1, 0, 1, 0, 1, 1, 0],
    [0, 0, 0, 1, 0, 0, 0, 0, 0, 0],
    [0, 1, 1, 1, 0, 1, 1, 1, 0, 0],
    [0, 0, 0, 0, 0, 1, 0, 0, 0, 2],  # 2 es la celda de salida
    [0, 0, 1, 1, 0, 0, 0, 1, 0, 0]
]

# Función para mover a Batman
def move_batman(x, y):
    # Direcciones posibles
    directions = ['up', 'down', 'left', 'right']
    
    # Elige una dirección aleatoria
    move = random.choice(directions)
    
    # Actualizar la posición según la dirección elegida, asegurando que no se salga del tablero
    if move == 'up' and y > 0 and maze[y - 1][x] != 1:  # Asegurarse de no mover a través de las paredes
        y -= 1
    elif move == 'down' and y < board_height - 1 and maze[y + 1][x] != 1:
        y += 1
    elif move == 'left' and x > 0 and maze[y][x - 1] != 1:
        x -= 1
    elif move == 'right' and x < board_width - 1 and maze[y][x + 1] != 1:
        x += 1
    
    return x, y

# Función para dibujar el tablero y Batman en la pantalla
def draw_board():
    # Dibujar el fondo
    screen.fill(BLACK)
    
    # Dibujar las celdas del tablero
    for i in range(board_width):
        for j in range(board_height):
            # Paredes en gris
            if maze[j][i] == 1:
                pygame.draw.rect(screen, GRAY, (i * cell_size, j * cell_size, cell_size, cell_size))
            # Salida en verde
            elif maze[j][i] == 2:
                pygame.draw.rect(screen, GREEN, (i * cell_size, j * cell_size, cell_size, cell_size))
            else:
                pygame.draw.rect(screen, WHITE, (i * cell_size, j * cell_size, cell_size, cell_size), 1)

# Función para dibujar a Batman en la posición actual
def draw_batman(x, y):
    # Dibujar a Batman como un círculo rojo
    pygame.draw.circle(screen, RED, (x * cell_size + cell_size // 2, y * cell_size + cell_size // 2), cell_size // 3)

# Función para el ciclo del juego
def game_loop():
    global x, y
    clock = pygame.time.Clock()
    
    running = True
    while running:
        # Gestionar los eventos (como cerrar la ventana)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        
        # Mover a Batman
        x, y = move_batman(x, y)
        
        # Verificar si Batman ha llegado a la salida
        if maze[y][x] == 2:
            print("¡Batman ha llegado a la salida!")
            running = False  # Terminar el juego
        
        # Dibujar el tablero y Batman
        draw_board()
        draw_batman(x, y)
        
        # Actualizar la pantalla
        pygame.display.flip()
        
        # Controlar la tasa de fotogramas (FPS)
        clock.tick(5)  # Cambia el valor para hacer el movimiento más rápido o lento
    
    # Finalizar pygame
    pygame.quit()

# Iniciar el ciclo del juego
game_loop()
