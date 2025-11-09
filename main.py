import pygame
from constants import *
from player import *
from asteroid import *
from asteroidfield import *
from logger import log_state, log_event
import sys
from shot import *

def main():
    pygame.init()

    print("Starting Asteroids!")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")


    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))


    clock = pygame.time.Clock()
    dt = 0

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable,)
    Shot.containers = (shots,updatable, drawable)

    Chungus = Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2)
    FIELD = AsteroidField()

    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        screen.fill("black")
        for sprite in drawable:
            sprite.draw(screen)
        dt = clock.tick(60)/1000
        updatable.update(dt)
        for i in asteroids:
            b = i.does_collide(Chungus)
            if b == True:
                log_event("player_hit")
                print("Game over!")
                sys.exit()
        for i in asteroids:
            for j in shots:
                if i.does_collide(j):
                     log_event("asteroid_shot")
                     i.split()
                     j.kill()
        pygame.display.flip()


if __name__ == "__main__":
    main()
