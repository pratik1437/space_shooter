import pygame, random, sys

# Setup
pygame.init()
WIDTH, HEIGHT = 600, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Space Shooter with Sprites")
clock = pygame.time.Clock()

# Colors
WHITE = (255, 255, 255)

# Load images (replace with your own PNGs)
bg = pygame.image.load(r"C:\Users\pratik mishra\Downloads\WhatsApp Image 2026-02-16 at 9.36.46 PM.jpeg")
bg = pygame.transform.scale(bg, (WIDTH, HEIGHT))

player_img = pygame.image.load(r"C:\Users\pratik mishra\Downloads\WhatsApp Image 2026-02-16 at 9.35.33 PM.jpeg")
player_img = pygame.transform.scale(player_img, (50, 30))

bullet_img = pygame.image.load(r"C:\Users\pratik mishra\Downloads\WhatsApp Image 2026-02-16 at 9.41.41 PM.jpeg")
bullet_img = pygame.transform.scale(bullet_img, (6, 12))

enemy_img = pygame.image.load(r"C:\Users\pratik mishra\Downloads\WhatsApp Image 2026-02-16 at 9.47.17 PM.jpeg")
enemy_img = pygame.transform.scale(enemy_img, (30, 30))

# Player setup
player = pygame.Rect(WIDTH // 2, HEIGHT - 50, 50, 30)

# Lists
bullets, enemies = [], []
score = 0
font = pygame.font.SysFont(None, 36)

def draw():
    screen.blit(bg, (0, 0))
    screen.blit(player_img, player)
    for b in bullets:
        screen.blit(bullet_img, b)
    for e in enemies:
        screen.blit(enemy_img, e)
    screen.blit(font.render(f"Score: {score}", True, WHITE), (10, 10))
    pygame.display.flip()

running, frame = True, 0
while running:
    clock.tick(60)
    frame += 1
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            running = False

    # Controls
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and player.left > 0:
        player.move_ip(-5, 0)
    if keys[pygame.K_RIGHT] and player.right < WIDTH:
        player.move_ip(5, 0)
    if keys[pygame.K_SPACE] and len(bullets) < 5:
        bullets.append(pygame.Rect(player.centerx - 3, player.top, 6, 12))

    # Update bullets
    for b in bullets[:]:
        b.move_ip(0, -7)
        if b.bottom < 0:
            bullets.remove(b)

    # Spawn enemies
    if frame % 30 == 0:
        enemies.append(pygame.Rect(random.randint(0, WIDTH - 30), 0, 30, 30))

    # Update enemies
    for e in enemies[:]:
        e.move_ip(0, 3)
        if e.top > HEIGHT:
            enemies.remove(e)

    # Collisions
    for e in enemies[:]:
        for b in bullets[:]:
            if e.colliderect(b):
                enemies.remove(e)
                bullets.remove(b)
                score += 1
                break  # prevent double removal

    draw()

pygame.quit()
sys.exit()
