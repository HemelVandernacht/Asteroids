import pygame
print("Starting Asteroids with pygame version: 2.6.1")
from constants import SCREEN_WIDTH
from constants import SCREEN_HEIGHT
from logger import log_state
print(f"Screen width: {SCREEN_WIDTH}")
print(f"Screen height: {SCREEN_HEIGHT}")


def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH,SCREEN_HEIGHT))
    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill((0, 0, 0))
        pygame.display.flip()





if __name__ == "__main__":
    main()
