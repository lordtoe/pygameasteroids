import pygame
from constants import *

def main():
    #Initializations
    pygame.init()
    

    #Initiialization text
    print("Starting Asteroids!")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    #Variables to be called in loop
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    black = (0, 0, 0)
    running = True
    clock = pygame.time.Clock()
    dt = 0


    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill((black))
        pygame.display.flip()
        dt = clock.tick(60) / 1000
        

    

if __name__ == "__main__":
    main()
