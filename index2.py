import pygame

# Initialize Pygame
pygame.init()

# Constants for screen dimensions and colors
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
WHITE = (255, 255, 255)
BLUE = (0, 0, 255)
RED = (255, 0, 0)

# Create the game window
screen = pygame.display.set_display_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Pygame Sprite Movement")

class Player(pygame.sprite.Sprite):
    """A sprite that the user can control."""
    def __init__(self, color, width, height):
        super().__init__()
        self.image = pygame.Surface([width, height])
        self.image.fill(color)
        self.rect = self.image.get_rect()
        self.velocity = 5

    def update(self):
        """Update the position based on key presses."""
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            self.rect.x -= self.velocity
        if keys[pygame.K_RIGHT]:
            self.rect.x += self.velocity
        if keys[pygame.K_UP]:
            self.rect.y -= self.velocity
        if keys[pygame.K_DOWN]:
            self.rect.y += self.velocity

# Create a static sprite class
class StaticBox(pygame.sprite.Sprite):
    def __init__(self, color, width, height, x, y):
        super().__init__()
        self.image = pygame.Surface([width, height])
        self.image.fill(color)
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y

# Sprite Group setup
all_sprites = pygame.sprite.Group()

# Create instances
player = Player(BLUE, 50, 50)
player.rect.center = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)

obstacle = StaticBox(RED, 60, 60, 200, 150)

# Add sprites to the group
all_sprites.add(player)
all_sprites.add(obstacle)

# Game Loop variables
running = True
clock = pygame.time.Clock()

while running:
    # 1. Event Handling
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # 2. Update Logic
    all_sprites.update()

    # 3. Rendering (Drawing)
    screen.fill(WHITE)  # Clear screen with background color
    all_sprites.draw(screen)  # Draw all sprites in the group
    
    pygame.display.flip()  # Update the display
    clock.tick(60)  # Limit to 60 frames per second

pygame.quit()