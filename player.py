import pygame
from circleshape import *
from constants import *
from shots import Shot

class Player(CircleShape):
    def __init__(self, x, y):        
        super().__init__(x, y, PLAYER_RADIUS)
        self.x = x
        self.y = y

    rotation = 0
    timer = 0
    

    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]
    
    def draw (self, screen):
        t_points = self.triangle()
        pygame.draw.polygon(screen, (255, 255, 255), t_points, 2)

    def rotate1 (self, dt):
        self.rotation += PLAYER_TURN_SPEED * dt
    
    def update(self, dt):
        keys = pygame.key.get_pressed()

        if keys[pygame.K_a]:
            self.rotate1(0 - dt)

        if keys[pygame.K_d]:
            self.rotate1(dt)

        if keys[pygame.K_w]:
            self.move(dt)

        if keys[pygame.K_s]:
            self.move(0 - dt)

        if keys[pygame.K_SPACE]:
            if keys[pygame.K_w]:
                self.move_faster(dt)
            elif keys[pygame.K_s]:
                self.move_faster(0 - dt)

        if self.timer > 0:
            self.timer -= dt

        if keys[pygame.K_0] and self.timer <= 0:
            self.shoot(dt)
            self.timer = PLAYER_SHOOT_COOLDOWN
            


    def move(self, dt):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        self.position += forward * PLAYER_SPEED * dt
    
    def move_faster(self, dt):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        self.position += forward * (PLAYER_SPEED * 2) * dt

    def shoot(self, dt):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        shot = Shot(self.position.x, self.position.y, SHOT_RADIUS)
        shot.velocity = forward * PLAYER_SHOOT_SPEED

    

    


    

    