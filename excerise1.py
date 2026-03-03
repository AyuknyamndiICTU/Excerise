import pygame
import sys

# Initialize pygame
pygame.init()

# Screen settings
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Walking Character Animation")

# Colors
WHITE = (255, 255, 255)
SKY_BLUE = (135, 206, 235)

# Clock for controlling frame rate
clock = pygame.time.Clock()
FPS = 60

# Load sprite sheet
try:
    sprite_sheet = pygame.image.load("spritesheet.png").convert_alpha()
except pygame.error as e:
    print(f"Error loading sprite sheet: {e}")
    pygame.quit()
    sys.exit()

# Get sprite sheet dimensions
sheet_width = sprite_sheet.get_width()
sheet_height = sprite_sheet.get_height()
print(f"Sprite sheet size: {sheet_width}x{sheet_height}")

# Character settings
character_x = SCREEN_WIDTH // 2
character_y = SCREEN_HEIGHT // 2
character_speed = 200  # pixels per second

# Animation settings
# The sprite sheet is 160x120, appears to be a single image
# We'll use the entire image as one frame and simulate animation with bobbing
FRAME_WIDTH = sheet_width  # Use full width
FRAME_HEIGHT = sheet_height  # Use full height
ANIMATION_SPEED = 0.12  # seconds per frame
animation_timer = 0
current_frame = 0
total_frames = 1  # Single frame (we'll create animation effect differently)

# Direction: 1 for right, -1 for left
facing_direction = 1
is_moving = False

# For single image, we'll use the whole sprite
walk_frames = [pygame.Rect(0, 0, FRAME_WIDTH, FRAME_HEIGHT)]

# Animation bobbing effect
bob_offset = 0
bob_speed = 8  # Speed of bobbing animation

# Main game loop
running = True
while running:
    # Calculate delta time (time since last frame in seconds)
    dt = clock.tick(FPS) / 1000.0
    
    # Event handling
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False
    
    # Get keyboard input
    keys = pygame.key.get_pressed()
    
    # Reset movement flag
    is_moving = False
    
    # Handle right arrow key
    if keys[pygame.K_RIGHT]:
        character_x += character_speed * dt
        facing_direction = 1
        is_moving = True
        
        # Keep character on screen
        if character_x > SCREEN_WIDTH - FRAME_WIDTH:
            character_x = SCREEN_WIDTH - FRAME_WIDTH
    
    # Handle left arrow key (Bonus Challenge)
    if keys[pygame.K_LEFT]:
        character_x -= character_speed * dt
        facing_direction = -1
        is_moving = True
        
        # Keep character on screen
        if character_x < 0:
            character_x = 0
    
    # Update animation only when moving
    if is_moving:
        animation_timer += dt
        
        # Create bobbing animation effect
        bob_offset = abs(int(10 * pygame.math.Vector2(1, 0).rotate(animation_timer * 360 * bob_speed).y))
        
        # Advance to next frame when timer exceeds animation speed
        if animation_timer >= ANIMATION_SPEED:
            animation_timer = 0
            current_frame = (current_frame + 1) % total_frames
    else:
        # Reset to first frame when not moving
        current_frame = 0
        animation_timer = 0
        bob_offset = 0
    
    # Clear screen
    screen.fill(SKY_BLUE)
    
    # Get current frame from sprite sheet
    current_frame_rect = walk_frames[current_frame]
    frame_surface = sprite_sheet.subsurface(current_frame_rect)
    
    # Flip sprite if facing left
    if facing_direction == -1:
        frame_surface = pygame.transform.flip(frame_surface, True, False)
    
    # Draw the character with bobbing offset
    screen.blit(frame_surface, (character_x, character_y - bob_offset))
    
    # Draw instructions
    font = pygame.font.Font(None, 36)
    instructions = [
        "Use LEFT and RIGHT arrow keys to move",
        "Press ESC to quit"
    ]
    
    y_offset = 10
    for text in instructions:
        text_surface = font.render(text, True, (0, 0, 0))
        screen.blit(text_surface, (10, y_offset))
        y_offset += 40
    
    # Draw debug info
    debug_font = pygame.font.Font(None, 24)
    debug_info = [
        f"Position: ({int(character_x)}, {int(character_y)})",
        f"Frame: {current_frame + 1}/{total_frames}",
        f"Direction: {'Right' if facing_direction == 1 else 'Left'}",
        f"Moving: {is_moving}"
    ]
    
    y_offset = SCREEN_HEIGHT - 100
    for text in debug_info:
        text_surface = debug_font.render(text, True, (50, 50, 50))
        screen.blit(text_surface, (10, y_offset))
        y_offset += 25
    
    # Update display
    pygame.display.flip()

# Quit pygame
pygame.quit()
sys.exit()
