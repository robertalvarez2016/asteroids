import pygame
import time
from constants import *
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot


def main():
    pygame.init() # initialize pygame
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT)) # create the screen
    clock = pygame.time.Clock() # create the clock

    updatable = pygame.sprite.Group() # create the updatable group
    drawable = pygame.sprite.Group() # create the drawable group
    asteroids = pygame.sprite.Group() # create the asteroids group
    shots = pygame.sprite.Group() # create the shots grouŵ

    Asteroid.containers = (asteroids, updatable, drawable) # set the containers for the asteroids
    AsteroidField.containers = updatable # set the containers for the asteroid field
    asteroid_field = AsteroidField() # create the asteroid field

    Shot.containers = (shots, updatable, drawable) # set the containers for the shots

    Player.containers = (updatable, drawable) # set the containers for the player

    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2) # create the player
    
    dt = 0 # create the time delta
    running = True # create the running variable
    while running: # main game loop
        for event in pygame.event.get(): # get the events
            if event.type == pygame.QUIT: # if the event is the quit event
                running = False # set the running variable to False

        updatable.update(dt) # update the player

        for asteroid in asteroids:
            for shot in shots:
                if asteroid.is_colliding(shot):
                    asteroid.split()
                    shot.kill()

        for asteroid in asteroids:
            if player.is_colliding(asteroid):
                print('Game Over!')
                time.sleep(2)
                running = False
        
        screen.fill("black") # fill the screen with black

        for sprite in drawable:
            sprite.draw(screen) # draw the player

        pygame.display.flip() # flip the display

        dt = clock.tick(60) / 1000 # dt is the time delta in seconds
    pygame.quit() # quit the game


if __name__ == "__main__":
    main() # run the main function
