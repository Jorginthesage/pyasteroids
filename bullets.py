from circleshape import *
import constants
import pygame

class Shot(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, (255, 255, 255), self.position, constants.SHOT_RADIUS, width=2)

    def update(self, dt):
        self.position += self.velocity * dt
        super().update(dt)