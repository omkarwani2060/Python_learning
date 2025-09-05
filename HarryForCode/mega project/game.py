import pygame
import random

# Initialize Pygame
pygame.init()

# Game screen dimensions
screen_width = 800
screen_height = 600

# Colors
WHITE = (255, 255, 255)
RED = (255, 0, 0)
BLUE = (0, 0, 255)
GREEN = (0, 255, 0)

# Screen setup
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Aviator Game")

# Clock to manage game speed
clock = pygame.time.Clock()

# Game variables
plane_width = 50
plane_height = 60
plane_x = screen_width // 4
plane_y = screen_height // 2
plane_speed = 5

# Obstacle settings
obstacle_width = 50
obstacle_height = random.randint(100, 300)
obstacle_x = screen_width
obstacle_y = screen_height - obstacle_height
obstacle_speed = 5

# Score
score = 0
font = pygame.font.SysFont(None, 36)

# Main game loop
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Get key states
    keys = pygame.key.get_pressed()

    # Move the plane up and down
    if keys[pygame.K_UP] and plane_y > 0:
        plane_y -= plane_speed
    if keys[pygame.K_DOWN] and plane_y < screen_height - plane_height:
        plane_y += plane_speed

    # Move the obstacle to the left
    obstacle_x -= obstacle_speed

    # Check for collision
    if (plane_x < obstacle_x + obstacle_width and
        plane_x + plane_width > obstacle_x and
        plane_y < obstacle_y and
        plane_y + plane_height > obstacle_y - obstacle_height):
        print("Collision! Game Over!")
        running = False

    # If the obstacle moves off the screen, reset it
    if obstacle_x < 0:
        obstacle_x = screen_width
        obstacle_height = random.randint(100, 300)
        obstacle_y = screen_height - obstacle_height
        score += 1  # Increase score for avoiding an obstacle

    # Draw everything
    screen.fill(WHITE)
    pygame.draw.rect(screen, BLUE, (plane_x, plane_y, plane_width, plane_height))
    pygame.draw.rect(screen, RED, (obstacle_x, obstacle_y, obstacle_width, obstacle_height))

    # Display the score
    score_text = font.render(f"Score: {score}", True, GREEN)
    screen.blit(score_text, (10, 10))

    # Update the display
    pygame.display.flip()

    # Cap the frame rate
    clock.tick(30)

pygame.quit()
