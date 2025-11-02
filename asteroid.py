import pygame
import random
from constants import *
from circleshape import CircleShape

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
    
    def draw(self, screen):
        white = (255, 255, 255)
        pygame.draw.circle(screen, (white), self.position, self.radius, width=2)
    
    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        elif self.radius > ASTEROID_MIN_RADIUS:
            random_angle = random.uniform(20, 50)
            newvec1 = self.velocity.rotate(random_angle)
            newvec2 = self.velocity.rotate(-random_angle)
            new_radius = self.radius - ASTEROID_MIN_RADIUS
            baby1 = Asteroid(self.position.x, self.position.y, new_radius)
            baby2 = Asteroid(self.position.x, self.position.y, new_radius)
            baby1.velocity = newvec1 * 1.2
            baby2.velocity = newvec2 * 1.2


