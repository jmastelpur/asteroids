import pygame
from circleshape import CircleShape
import random
from constants import *


class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, width=2)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if (self.radius > ASTEROID_MIN_RADIUS):
            random_angle = random.uniform(20,50)
            asteroid1 = Asteroid(self.position.x, self.position.y, self.radius - ASTEROID_MIN_RADIUS)
            asteroid1.velocity = self.velocity.rotate(random_angle)
            asteroid1.velocity *= 1.2
            asteroid1.add(*Asteroid.containers)
            asteroid2 = Asteroid(self.position.x, self.position.y, self.radius - ASTEROID_MIN_RADIUS)
            asteroid2.velocity = self.velocity.rotate(-random_angle)
            asteroid2.velocity *= 1.2
            asteroid2.add(*Asteroid.containers)

        pass