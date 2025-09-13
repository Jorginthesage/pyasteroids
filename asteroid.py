from circleshape import *
import constants
import pygame
import random

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, (255, 255, 255), self.position, self.radius, width=2)

    def update(self, dt):
        self.position += self.velocity * dt
        super().update(dt)

    def split(self):
        self.kill()
        new_angle = random.uniform(20,50)
        inv_new_angle = new_angle * -1
        if self.radius == constants.ASTEROID_MIN_RADIUS:
            return
        new_spawn = self.radius - constants.ASTEROID_MIN_RADIUS
        
        new_asteroid1 = Asteroid(self.position.x, self.position.y, new_spawn)
        new_asteroid1.velocity = self.velocity.rotate(new_angle)
        new_asteroid1.velocity * 1.2

        
        new_asteroid2 = Asteroid(self.position.x, self.position.y, new_spawn)
        new_asteroid2.velocity = self.velocity.rotate(inv_new_angle)
        new_asteroid2.velocity * 1.2

        #return new_asteroid1, new_asteroid2    