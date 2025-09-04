import pygame
from constants import *
from circleshape import CircleShape
from shot import Shot, Laser

class Player(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, PLAYER_RADIUS)
        self.player_radius = PLAYER_RADIUS
        self.rotation = 0
        self.spawn_timer = 0
        self.bullet_ammo = 50
        self.laser_ammo = 10

    # in the player class
    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]

    def rotate(self, dt):
        self.rotation += PLAYER_TURN_SPEED * dt

    def update(self, dt):
        keys = pygame.key.get_pressed()

        if keys[pygame.K_a]:
            self.rotate(-dt)
        if keys[pygame.K_d]:
            self.rotate(dt)
        if keys[pygame.K_w]:
            self.move(dt)
        if keys[pygame.K_s]:
            self.move(-dt)
        if keys[pygame.K_SPACE]:
            if self.spawn_timer <= PLAYER_SHOOT_COOLDOWN and self.bullet_ammo > 0:
                self.shoot(dt)
                self.spawn_timer += dt
                self.bullet_ammo -= 1
            else:
                self.spawn_timer -= dt
        if keys[pygame.K_q]:
            if self.laser_ammo > 0:
                self.laser(dt)
                self.laser_ammo -= 1

    def move(self, dt):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        self.position += forward * PLAYER_SPEED * dt

    def shoot(self, dt):
        bullet = Shot(self.position.x, self.position.y, SHOT_RADIUS)
        bullet.velocity = pygame.Vector2(0, 1)
        bullet.velocity = bullet.velocity.rotate(self.rotation)
        bullet.velocity *= PLAYER_SHOT_SPEED

    def laser(self, dt):
        laser = Laser(self.position.x, self.position.y, SHOT_RADIUS)
        laser.velocity = pygame.Vector2(0, 1)
        laser.velocity = laser.velocity.rotate(self.rotation)
        laser.velocity *= PLAYER_SHOT_SPEED