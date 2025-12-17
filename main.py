import asyncio
import pygame

# --- setup ---
pygame.init()
W, H = 800, 450
screen = pygame.display.set_mode((W, H))
pygame.display.set_caption("WASD Square (pygbag demo)")
clock = pygame.time.Clock()

player = pygame.Rect(W // 2 - 20, H // 2 - 20, 40, 40)
speed = 5

async def main():
    running = True
    while running:
        # Events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        # Input (WASD)
        keys = pygame.key.get_pressed()
        dx = (keys[pygame.K_d] - keys[pygame.K_a]) * speed
        dy = (keys[pygame.K_s] - keys[pygame.K_w]) * speed

        player.x += dx
        player.y += dy
        player.clamp_ip(screen.get_rect())

        # Draw
        screen.fill((25, 25, 30))
        pygame.draw.rect(screen, (230, 230, 240), player)
        pygame.display.flip()

        clock.tick(60)
        await asyncio.sleep(0)  # required for pygbag/pygame-web

asyncio.run(main())
