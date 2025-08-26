import pygame
import random
from circleshape import CircleShape
from constants import *

#will game break if i remove the above? - Answer: YES

class Asteroid(CircleShape):

    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, (255, 255, 255),(self.position.x, self.position.y), self.radius, 2)

    def update(self, dt):
        self.position += (self.velocity * dt)

    def split(self):
        self.kill()
        if self.radius < ASTEROID_MIN_RADIUS:
            return
        else:
            ang = random.uniform(20, 50)
            
            new_RAD = self.radius - ASTEROID_MIN_RADIUS

            basteroid01 = Asteroid(self.position.x, self.position.y, new_RAD)
            basteroid02 = Asteroid(self.position.x, self.position.y, new_RAD)

            basteroid01.velocity = self.velocity.rotate(ang) * 1.9
            basteroid02.velocity = self.velocity.rotate(-ang) * 1.9

            
            


    

    

