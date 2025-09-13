# this allows us to use code from
# the open-source pygame library
# throughout this file
import pygame
from constants import *
from player import *
from asteroid import *
from asteroidfield import *
from bullets import *



def main():
    print("Starting Asteroids!")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    pygame.init()

    updatable = pygame.sprite.Group()   # everything that has update()
    drawable  = pygame.sprite.Group()   # everything we want to draw()
    asteroids = pygame.sprite.Group() # all asteroids
    shots = pygame.sprite.Group() # all shots

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt=0
    
    

    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable,)
    Shot.containers = (shots, updatable, drawable)

    player = Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2, 0)
    asteroid_field = AsteroidField()
     

    while 1 == 1:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill(("black"))
        
        updatable.update(dt)
        #iterate of all object to detect collisions
        for asteroid in asteroids:
            if player.detect_collision(asteroid):
                print("Game Over!")
                exit()
            for shot in shots:
                if shot.detect_collision(asteroid):
                    asteroid.split()
                    shot.kill()
                    print("Asteroid hit!")
        for thing in drawable:
            thing.draw(screen)
        
        pygame.display.flip()
        
        dt = clock.tick(60) / 1000
        
if __name__ == "__main__":
    main()
