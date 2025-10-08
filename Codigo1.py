import pygame
from gridworld.grid import Grid

# Inicialización de Pygame
pygame.init()

# Definición de las dimensiones de la cuadrícula
maxx = 5
maxy = 5
x = maxx // 2  # Inicia en el centro de la cuadrícula
y = maxy // 2  # Inicia en el centro de la cuadrícula

# Crear la cuadrícula con Grid, asumiendo que existe una clase Grid
grid = Grid(maxx, maxy, 90, 90, title='Gridworld', margin=1)

# Función para manejar los eventos de las teclas
def key_action(key):
    global x, y
    oldx, oldy = x, y

    # Movimiento hacia la izquierda
    if key == pygame.K_LEFT and x > 0:
        x = x - 1
    # Movimiento hacia la derecha
    elif key == pygame.K_RIGHT and x < maxx - 1:
        x = x + 1
    # Movimiento hacia arriba
    elif key == pygame.K_UP and y > 0:
        y = y - 1
    # Movimiento hacia abajo
    elif key == pygame.K_DOWN and y < maxy - 1:
        y = y + 1

    # Limpiar la celda anterior
    grid[oldx, oldy] = ''
    # Colocar el jugador en la nueva posición
    grid[x, y] = 'O'

# Establecer la acción de la tecla en la cuadrícula
grid.set_key_action(key_action)

# Ciclo principal del juego
running = True
while running:
    # Comprobación de eventos
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            # Llamar a la función de acción para cada tecla presionada
            key_action(event.key)

    # Redibujar la cuadrícula manualmente
    grid.redraw()

    # Actualizar la pantalla
    pygame.display.update()

# Cerrar Pygame correctamente
pygame.quit()
