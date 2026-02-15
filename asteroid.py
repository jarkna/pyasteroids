import pygame
import random
from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from logger import log_event

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += (self.velocity * dt)

    def split(self):
        # Always kill the current asteroid
        self.kill()

        # If it's small, we don't spawn anything else
        if self.radius <= ASTEROID_MIN_RADIUS:
            return

        # It's a big or medium one, so split it!
        log_event("asteroid_split")
        
        # Determine the angle of the split
        random_angle = random.uniform(20, 50)
        
        # Create two new trajectories
        vel1 = self.velocity.rotate(random_angle)
        vel2 = self.velocity.rotate(-random_angle)
        
        # Calculate the new size
        new_radius = self.radius - ASTEROID_MIN_RADIUS
        
        # Spawn two smaller asteroids at the current position
        asteroid1 = Asteroid(self.position.x, self.position.y, new_radius)
        asteroid2 = Asteroid(self.position.x, self.position.y, new_radius)
        
        # Make the fragments move faster than the parent
        asteroid1.velocity = vel1 * 1.2
        asteroid2.velocity = vel2 * 1.2