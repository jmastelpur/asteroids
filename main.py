import pygame
from constants import *
from player import Player
from circleshape import CircleShape
from asteroid import Asteroid
from asteroidfield import AsteroidField
import sys
from shot import Shot, Laser
from ammobox import BulletAmmoBox, LaserAmmoBox

def main():
    print("Starting Asteroids!")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    bullets = pygame.sprite.Group()
    lasers = pygame.sprite.Group()
    ammo_boxes = pygame.sprite.Group()

    Player.containers = (updatable, drawable)
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)

    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable,)
    asteroid_field = AsteroidField()

    Shot.containers = (bullets, updatable, drawable)
    Laser.containers = (lasers, updatable, drawable)

    BulletAmmoBox.containers = (ammo_boxes, updatable, drawable)
    LaserAmmoBox.containers = (ammo_boxes, updatable, drawable)

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        updatable.update(dt)

        for asteroid in asteroids:
            if asteroid.collides_with(player):  
                print("Game over!")
                sys.exit()  

        for asteroid in asteroids:
            for bullet in bullets:
                if asteroid.collides_with(bullet):
                    asteroid.split()
                    bullet.kill()
            for laser in lasers:
                if asteroid.collides_with(laser):
                    asteroid.kill()

        for ammo_box in ammo_boxes:
            if ammo_box.collides_with(player):
                ammo_box.collect(player)

        screen.fill(color="black")
        for obj in drawable:
            obj.draw(screen)

        pygame.display.flip()
        dt = clock.tick(60) / 1000


if __name__ == "__main__":
    main()
