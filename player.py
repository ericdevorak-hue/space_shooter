import pygame
from bullet import Bullet

class Player(pygame.sprite.Sprite):
    """Player ship class"""
    
    def __init__(self, screen_width, screen_height):
        """
        Initialize the player ship
        
        Args:
            screen_width: Width of the game screen
            screen_height: Height of the game screen
        """
        super().__init__()
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.speed = 5
        
        # Create player ship sprite (triangle shape pointing up)
        self.image = pygame.Surface((40, 40), pygame.SRCALPHA)
        # Outer shape
        pygame.draw.polygon(self.image, (0, 150, 255), [
            (20, 0),      # Top point
            (0, 35),      # Bottom left
            (10, 30),     # Left wing
            (30, 30),     # Right wing
            (40, 35)      # Bottom right
        ])
        # Inner highlight
        pygame.draw.polygon(self.image, (0, 200, 255), [
            (20, 0),      # Top point
            (10, 30),     # Left wing
            (20, 25),     # Center
            (30, 30),     # Right wing
        ])
        # Engine glow
        pygame.draw.circle(self.image, (100, 200, 255), (15, 32), 3)
        pygame.draw.circle(self.image, (100, 200, 255), (25, 32), 3)
        
        self.rect = self.image.get_rect()
        # Position at bottom center of screen
        self.rect.centerx = screen_width // 2
        self.rect.bottom = screen_height - 10
    
    def update(self, keys):
        """
        Update player position based on keyboard input
        
        Args:
            keys: pygame.key.get_pressed() result
        """
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.rect.x -= self.speed
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.rect.x += self.speed
        
        # Keep player on screen
        if self.rect.left < 0:
            self.rect.left = 0
        if self.rect.right > self.screen_width:
            self.rect.right = self.screen_width
    
    def shoot(self):
        """
        Create a bullet fired by the player
        
        Returns:
            Bullet object
        """
        bullet = Bullet(self.rect.centerx, self.rect.top, direction='up', speed=7)
        return bullet

