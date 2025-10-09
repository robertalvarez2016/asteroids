import pygame
from constants import *
from circleshape import CircleShape
from shot import Shot


class Player(CircleShape): # player class
    def __init__(self, x, y): # initialize the player class
        super().__init__(x, y, PLAYER_RADIUS) 
        self.rotation = 0
        self.shot_cooldown = 0

    def draw(self, screen): # draw the player
        pygame.draw.polygon(screen, "white", self.triangle(), 2) 

    def triangle(self): # draw the triangle
        forward = pygame.Vector2(0, 1).rotate(self.rotation) # forward vector
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5 # right vector
        a = self.position + forward * self.radius # a vector
        b = self.position - forward * self.radius - right # b vector
        c = self.position - forward * self.radius + right # c vector
        return [a, b, c]
        
    def rotate(self, dt): # rotate the player
        self.rotation += PLAYER_TURN_SPEED * dt
    
    def move(self, dt): # move the player
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        self.position += forward * PLAYER_SPEED * dt 

    
    def shoot(self): # shoot the player
        if self.shot_cooldown > 0:
            return
        self.shot_cooldown = PLAYER_SHOT_COOLDOWN
        shot = Shot(self.position.x, self.position.y)
        shot.velocity = pygame.Vector2(0, 1).rotate(self.rotation) * PLAYER_SHOT_SPEED

    
    def update(self, dt): # update the player
        self.shot_cooldown -= dt
        keys = pygame.key.get_pressed() # get the keys

        if keys[pygame.K_a]: # rotate the player left
            self.rotate(-dt)
        if keys[pygame.K_d]: # rotate the player right
            self.rotate(dt) 
        if keys[pygame.K_w]: # move the player forward
            self.move(dt) 
        if keys[pygame.K_s]: # move the player backward
            self.move(-dt)
        if keys[pygame.K_SPACE]: # shoot the player
            self.shoot()