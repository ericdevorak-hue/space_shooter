import pygame
import random

class Bullet(pygame.sprite.Sprite):
    """Bullet class for both player and enemy bullets"""
    
    def __init__(self, x, y, direction='up', speed=5):
        """
        Initialize a bullet
        
        Args:
            x: Starting x position
            y: Starting y position
            direction: 'up' for player bullets, 'down' for enemy bullets
            speed: Bullet speed in pixels per frame
        """
        super().__init__()
        self.direction = direction
        self.speed = speed
        
        # Create a simple bullet sprite (small rectangle)
        self.image = pygame.Surface((4, 10))
        if direction == 'up':
            self.image.fill((0, 255, 0))  # Green for player bullets
        else:
            self.image.fill((255, 0, 0))  # Red for enemy bullets
        
        self.rect = self.image.get_rect()
        self.rect.centerx = x
        self.rect.centery = y
    
    def update(self, screen_height):
        """
        Update bullet position
        
        Args:
            screen_height: Height of the game screen for boundary checking
        """
        if self.direction == 'up':
            self.rect.y -= self.speed
        else:
            self.rect.y += self.speed
        
        # Remove bullet if it goes off screen
        if self.rect.y < -self.rect.height or self.rect.y > screen_height:
            self.kill()

