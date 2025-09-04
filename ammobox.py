import pygame
import random
from circleshape import CircleShape

class BulletAmmoBox(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "green", self.position, self.radius, width=2)

    def update(self, dt):
        self.position += self.velocity * dt

    def collect(self, player):
        player.bullet_ammo += 50
        self.kill()

class LaserAmmoBox(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "red", self.position, self.radius, width=2)

    def update(self, dt):
        self.position += self.velocity * dt

    def collect(self, player):
        player.laser_ammo += 20
        self.kill()