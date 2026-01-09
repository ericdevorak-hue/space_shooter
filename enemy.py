import pygame
import random
from bullet import Bullet

class Enemy(pygame.sprite.Sprite):
    """Enemy ship class"""
    
    def __init__(self, x, y, screen_width, screen_height):
        """
        Initialize an enemy ship
        
        Args:
            x: Starting x position
            y: Starting y position
            screen_width: Width of the game screen
            screen_height: Height of the game screen
        """
        super().__init__()
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.speed = 2
        self.shoot_timer = 0
        self.shoot_delay = 60  # Frames between shots
        
        # 20% chance to be a shooting enemy
        self.can_shoot = random.random() < 0.2
        
        # Create enemy ship sprite (triangle shape pointing down)
        self.image = pygame.Surface((35, 35), pygame.SRCALPHA)
        pygame.draw.polygon(self.image, (255, 100, 100), [
            (17, 35),     # Bottom point
            (0, 0),       # Top left
            (10, 5),      # Left wing
            (25, 5),      # Right wing
            (35, 0)       # Top right
        ])
        pygame.draw.polygon(self.image, (255, 150, 150), [
            (17, 35),     # Bottom point
            (10, 5),      # Left wing
            (17, 10),     # Center
            (25, 5),      # Right wing
        ])
        
        # If it's a shooting enemy, add a marker
        if self.can_shoot:
            pygame.draw.circle(self.image, (255, 255, 0), (17, 20), 3)
        
        self.rect = self.image.get_rect()
        self.rect.centerx = x
        self.rect.centery = y
    
    def update(self):
        """Update enemy position"""
        self.rect.y += self.speed
        
        # Remove if enemy goes off bottom of screen
        if self.rect.top > self.screen_height:
            self.kill()
        
        # Update shoot timer
        if self.can_shoot:
            self.shoot_timer += 1
    
    def should_shoot(self):
        """
        Check if enemy should shoot
        
        Returns:
            True if enemy should shoot, False otherwise
        """
        if not self.can_shoot:
            return False
        
        if self.shoot_timer >= self.shoot_delay:
            self.shoot_timer = 0
            return True
        return False
    
    def shoot(self):
        """
        Create a bullet fired by the enemy
        
        Returns:
            Bullet object
        """
        bullet = Bullet(self.rect.centerx, self.rect.bottom, direction='down', speed=4)
        return bullet

