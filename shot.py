import pygame
from constants import SHOT_COLOR
from constants import SHOT_RADIUS
from circleshape import CircleShape

class Shot(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, SHOT_RADIUS)

    def draw(self, screen):
        pygame.draw.circle(screen, SHOT_COLOR, tuple(map(int, self.position)), self.radius, width=2)

    def update(self, dt):
        self.position += self.velocity * dt
    
    def collision(self, circle):
        if self.position.distance_to(circle.position) <= self.radius + circle.radius:
            return True
        return False