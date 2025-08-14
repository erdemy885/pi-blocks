import pygame
import sys

pygame.init()

WIDTH, HEIGHT = 1280, 720
MULTIPLE = 2
SQ1_SIZE, SQ2_SIZE = 50, 50*MULTIPLE
SQ1_MASS, SQ2_MASS = 1, 100**MULTIPLE
WALL_POS, FLOOR_POS = 6, 5

sq1_pos, sq2_pos = WALL_POS + (WIDTH-WALL_POS)/4 + SQ1_SIZE, WALL_POS + (WIDTH-WALL_POS)/2


screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Colliding Pi Blocks")

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill("black")

    pygame.draw.line(screen, "grey", (0, 0), (0, HEIGHT), 10)
    pygame.draw.line(screen, "grey", (0, HEIGHT-1), (WIDTH, HEIGHT-1), 10)
    
    
    # sq2_pos -= 0.25
    pygame.draw.rect(screen, "white", (WALL_POS+sq1_pos-SQ1_SIZE, HEIGHT-FLOOR_POS-SQ1_SIZE, SQ1_SIZE, SQ1_SIZE), 5)
    pygame.draw.rect(screen, "white", (WALL_POS+sq2_pos, HEIGHT-FLOOR_POS-SQ2_SIZE, SQ2_SIZE, SQ2_SIZE), 5)

    pygame.display.flip()

pygame.quit()
sys.exit()
