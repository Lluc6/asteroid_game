import pygame
from player import Player
from constants import *
from asteroid import Asteroid
from asteroidfield import AsteroidField
from circleshape import CircleShape
from shots import Shot


def main():
    pygame.init() #initialize pygame
    pygame.display.init() #initialize pygame display screen
    print("Starting Asteroids!")
    print (f"Screen width: {SCREEN_WIDTH}")
    print (f"Screen height: {SCREEN_HEIGHT}")

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT)) #sets size of display screen

    clock = pygame.time.Clock()
    dt = 0

#Creating two groups for updatable and drawsable objects:

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()

# Asteroid group - as above so below:

    destroyable = pygame.sprite.Group()

#Shot group:

    shootable = pygame.sprite.Group()

    AsteroidField.containers = (updatable) #puts ateroidfiled in the updatable group
    Asteroid.containers = (destroyable, updatable, drawable) #set asteroid to fall into destroyable, updatable, and drawable groups
    Player.containers = (updatable, drawable) #set player to fall into updatable and drawable groups
    Shot.containers = (drawable, updatable, shootable)

    AsteroidField()
    Player1 = Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2) #instantiate player object from player.py
    

#Beginning of game loop that uses a while loop to constantly update game screen, fill in black background
# and allow exit of game
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        screen.fill((0,0,0))
        dt = clock.tick(60)/1000
        updatable.update(dt)
        for object in destroyable:
           if CircleShape.worldscollide(object, Player1) == True:
            running = False #end game when player collides with asteroid
            print("Game Over!")
        for object in destroyable:
            for bullet in shootable:
                if CircleShape.worldscollide(object, bullet) == True:
                    object.split()
        for asset in drawable:
            asset.draw(screen) #redraw assets in drawable group with each loop
        
        
        pygame.display.flip() #screen is flipped in each loop BEFORE drawing the player - otherwise the player (triangle) wil not show
    

if __name__ == "__main__":
    main()
