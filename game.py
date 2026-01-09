import pygame
import random
import sys
from player import Player
from enemy import Enemy
from bullet import Bullet

# Initialize Pygame
pygame.init()

# Constants
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
FPS = 60
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
YELLOW = (255, 255, 0)

class Game:
    """Main game class"""
    
    def __init__(self):
        """Initialize the game"""
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Space Shooter")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.Font(None, 36)
        self.small_font = pygame.font.Font(None, 24)
        
        # Game state
        self.running = True
        self.game_over = False
        self.level = 0
        
        # Sprite groups
        self.all_sprites = pygame.sprite.Group()
        self.player_bullets = pygame.sprite.Group()
        self.enemy_bullets = pygame.sprite.Group()
        self.enemies = pygame.sprite.Group()
        
        # Create player
        self.player = Player(SCREEN_WIDTH, SCREEN_HEIGHT)
        self.all_sprites.add(self.player)
        
        # Spawn first wave
        self.spawn_wave()
    
    def spawn_wave(self):
        """Spawn a new wave of enemies"""
        # Random number of enemies (1-15)
        num_enemies = random.randint(1, 15)
        
        # Spawn enemies at random x positions at the top
        for _ in range(num_enemies):
            x = random.randint(20, SCREEN_WIDTH - 20)
            enemy = Enemy(x, -20, SCREEN_WIDTH, SCREEN_HEIGHT)
            self.enemies.add(enemy)
            self.all_sprites.add(enemy)
        
        self.level += 1
    
    def handle_events(self):
        """Handle game events"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.running = False
                
                # Spacebar to shoot (allows rapid firing)
                if event.key == pygame.K_SPACE and not self.game_over:
                    bullet = self.player.shoot()
                    self.player_bullets.add(bullet)
                    self.all_sprites.add(bullet)
                
                # Restart game on R key when game over
                if event.key == pygame.K_r and self.game_over:
                    self.restart()
    
    def update(self):
        """Update game state"""
        if self.game_over:
            return
        
        keys = pygame.key.get_pressed()
        
        # Update player
        self.player.update(keys)
        
        # Update enemies
        self.enemies.update()
        
        # Update bullets
        for bullet in self.player_bullets:
            bullet.update(SCREEN_HEIGHT)
        for bullet in self.enemy_bullets:
            bullet.update(SCREEN_HEIGHT)
        
        # Enemy shooting
        for enemy in self.enemies:
            if enemy.should_shoot():
                bullet = enemy.shoot()
                self.enemy_bullets.add(bullet)
                self.all_sprites.add(bullet)
        
        # Collision detection: Player bullets vs Enemies
        hits = pygame.sprite.groupcollide(self.player_bullets, self.enemies, True, True)
        
        # Collision detection: Enemy bullets vs Player
        if pygame.sprite.spritecollide(self.player, self.enemy_bullets, True):
            self.game_over = True
        
        # Check if all enemies are destroyed
        if len(self.enemies) == 0:
            self.spawn_wave()
    
    def draw(self):
        """Draw everything"""
        self.screen.fill(BLACK)
        
        if not self.game_over:
            # Draw all sprites
            self.all_sprites.draw(self.screen)
            
            # Draw level info
            level_text = self.font.render(f"Level: {self.level}", True, WHITE)
            self.screen.blit(level_text, (10, 10))
            
            # Draw enemy count
            enemy_text = self.small_font.render(f"Enemies: {len(self.enemies)}", True, WHITE)
            self.screen.blit(enemy_text, (10, 50))
        else:
            # Game over screen
            game_over_text = self.font.render("GAME OVER", True, YELLOW)
            game_over_rect = game_over_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 50))
            self.screen.blit(game_over_text, game_over_rect)
            
            level_text = self.font.render(f"Reached Level: {self.level}", True, WHITE)
            level_rect = level_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
            self.screen.blit(level_text, level_rect)
            
            restart_text = self.small_font.render("Press R to Restart or ESC to Quit", True, WHITE)
            restart_rect = restart_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 50))
            self.screen.blit(restart_text, restart_rect)
        
        pygame.display.flip()
    
    def restart(self):
        """Restart the game"""
        # Clear all sprites
        self.all_sprites.empty()
        self.player_bullets.empty()
        self.enemy_bullets.empty()
        self.enemies.empty()
        
        # Reset game state
        self.game_over = False
        self.level = 0
        
        # Recreate player
        self.player = Player(SCREEN_WIDTH, SCREEN_HEIGHT)
        self.all_sprites.add(self.player)
        
        # Spawn first wave
        self.spawn_wave()
    
    def run(self):
        """Main game loop"""
        while self.running:
            self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(FPS)
        
        pygame.quit()
        sys.exit()

def main():
    """Entry point"""
    game = Game()
    game.run()

if __name__ == "__main__":
    main()

