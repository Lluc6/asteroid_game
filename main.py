import pygame
from player import *

#imports all variables from constants.py
from constants import *


def main():
    pygame.init() #initialize pygame
    pygame.display.init() #initialize pygame display screen
    print("Starting Asteroids!")
    print (f"Screen width: {SCREEN_WIDTH}")
    print (f"Screen height: {SCREEN_HEIGHT}")

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT)) #sets size of display screen

    clock = pygame.time.Clock()
    dt = 0

    Player1 = Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2) #instantiate player object from player.py

#Beginning of game loop that uses a while loop to constantly update game screen, fill in black bankground
# and allow exit of game
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill((0,0,0))
        dt = clock.tick(60)/1000
        Player1.draw(screen) #redraw player with each loop
        pygame.display.flip()
    



if __name__ == "__main__":
    main()
