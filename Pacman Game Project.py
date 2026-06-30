import pygame
import random
import sys

pygame.init()

# ---------------- SETTINGS ----------------
WIDTH = 600
HEIGHT = 600
FPS = 60
CELL = 30

BLACK = (0, 0, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("PAC-MAN")
clock = pygame.time.Clock()

# ---------------- MAZE ----------------
maze = [
"11111111111111111111",
"10000000011100000001",
"10111111011101111101",
"10000001000001000001",
"10111011111111011101",
"10001010000001010001",
"11101010111101010111",
"10000010000001000001",
"10111111101111111101",
"10000000001000000001",
"11111111111111111111"
]

walls = []
dots = []

for row in range(len(maze)):
    for col in range(len(maze[row])):
        if maze[row][col] == "1":
            walls.append(
                pygame.Rect(col*CELL, row*CELL,
                            CELL, CELL)
            )
        else:
            dots.append(
                (col*CELL + CELL//2,
                 row*CELL + CELL//2)
            )

# ---------------- PLAYER ----------------
player_x = CELL + CELL//2
player_y = CELL + CELL//2
player_speed = 3
radius = 12

dx = 0
dy = 0

# ---------------- GHOST ----------------
ghost_x = WIDTH//2
ghost_y = HEIGHT//2
ghost_speed = 2

ghost_dirs = [
    (ghost_speed,0),
    (-ghost_speed,0),
    (0,ghost_speed),
    (0,-ghost_speed)
]

ghost_dx, ghost_dy = random.choice(ghost_dirs)

# ---------------- SCORE ----------------
score = 0
font = pygame.font.SysFont(None, 36)

# ---------------- FUNCTIONS ----------------
def wall_collision(x,y):
    rect = pygame.Rect(
        x-radius,
        y-radius,
        radius*2,
        radius*2
    )

    for wall in walls:
        if rect.colliderect(wall):
            return True
    return False


# ---------------- GAME LOOP ----------------
running = True

while running:

    clock.tick(FPS)

    # EVENTS
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_RIGHT:
                dx = -player_speed
                dy = 0

            elif event.key == pygame.K_LEFT:
                dx = player_speed
                dy = 0

            elif event.key == pygame.K_DOWN:
                dx = 0
                dy = -player_speed

            elif event.key == pygame.K_UP:
                dx = 0
                dy = player_speed

    # PLAYER MOVE
    new_x = player_x + dx
    new_y = player_y + dy

    if not wall_collision(new_x, new_y):
        player_x = new_x
        player_y = new_y

    # EAT DOTS
    for dot in dots[:]:
        if ((player_x-dot[0])**2 +
            (player_y-dot[1])**2) < 15**2:
            dots.remove(dot)
            score += 10

    # GHOST MOVE
    next_x = ghost_x + ghost_dx
    next_y = ghost_y + ghost_dy

    if wall_collision(next_x, next_y):
        ghost_dx, ghost_dy = random.choice(ghost_dirs)
    else:
        ghost_x = next_x
        ghost_y = next_y

    # RANDOM DIRECTION CHANGE
    if random.randint(1,80) == 1:
        ghost_dx, ghost_dy = random.choice(ghost_dirs)

    # PLAYER-GHOST COLLISION
    distance = ((player_x-ghost_x)**2 +
                (player_y-ghost_y)**2)**0.5

    if distance < radius*2:
        screen.fill(BLACK)

        text = font.render(
            "GAME OVER",
            True,
            RED
        )

        screen.blit(
            text,
            (WIDTH//2-90, HEIGHT//2)
        )

        pygame.display.update()
        pygame.time.wait(3000)
        running = False

    # DRAW
    screen.fill(WHITE)

    # walls
    for wall in walls:
        pygame.draw.rect(
            screen,
            BLUE,
            wall
        )

    # dots
    for dot in dots:
        pygame.draw.circle(
            screen,
            BLACK,
            dot,
            4
        )

    # player
    pygame.draw.circle(
        screen,
        YELLOW,
        (player_x, player_y),
        radius
    )

    # ghost
    pygame.draw.circle(
        screen,
        RED,
        (ghost_y, ghost_x),
        radius
    )

    # score
    score_text = font.render(
        f"Score: {score}",
        True,
        WHITE
    )

    screen.blit(score_text, (10, HEIGHT-40))

    pygame.display.update()

pygame.quit()
sys.exit()