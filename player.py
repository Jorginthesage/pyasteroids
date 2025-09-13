from circleshape import *
import constants
import pygame
import bullets

class Player(CircleShape):
    def __init__(self, x, y, shot_timer):
        self.x = x
        self.y = y
        self.shot_time = shot_timer
        self.radius = constants.PLAYER_RADIUS
        super().__init__(self.x, self.y, self.radius)
        self.rotation = 0  # in degrees

    # in the player class
    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]
    
    #override the draw method
    def draw(self, screen):
        pygame.draw.polygon(screen, (255, 255, 255), self.triangle(), width=2)

    def rotate(self, dt):
        self.rotation += constants.PLAYER_TURN_SPEED * dt 

    def shoot(self):
        bullet = bullets.Shot(self.position.x, self.position.y, constants.SHOT_RADIUS)
        #self.position = self.triangle.position
        shot_direction = pygame.Vector2(0, 1).rotate(self.rotation)
        #bullet.rotate(self.rotation)
        bullet.velocity = shot_direction * constants.PLAYER_SHOT_SPEED
        


    def update(self, dt):
        self.shot_time -= dt
        keys = pygame.key.get_pressed()

        if keys[pygame.K_a]:
            self.rotate(dt)
        if keys[pygame.K_d]:
            self.rotate(-1*dt)

        if keys[pygame.K_w]:
            self.move(dt)

        if keys[pygame.K_s]:
            self.move(-1*dt)

        if keys[pygame.K_SPACE]:
            if self.shot_time <= 0:
                self.shot_time = constants.PLAYER_SHOT_COOLDOWN
                self.shoot()

    def move(self, dt):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        self.position += forward * constants.PLAYER_SPEED * dt
        
       