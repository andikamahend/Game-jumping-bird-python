import pygame
import sys
import random

# 1. INISIALISASI UTAMA
pygame.init()  
pygame.mixer.init()

# 2. LOAD & PUTAR MUSIK SEGERA (Agar tidak delay)
try:
    pygame.mixer.music.load("backsound.mp3")
    pygame.mixer.music.play(-1)
except pygame.error as e:
    print(
        f"Gagal memuat musik, pastikan file 'backsound.mp3' ada di folder yang sama: {e}"
    )

# 3. MEMBUAT VARIABLE UTAMA
WIDTH, HEIGHT = 800, 600
GRAVITY = 0.4
BIRD_VELOCITY = -7
GAP_HEIGHT = 200 
FPS = 60
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Flappy Bird")
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

# 4. MEMASUKKAN ASSET GAMBAR (Dilakukan setelah musik berjalan)
bird_image = pygame.image.load("burung.png").convert_alpha()
bird_rect = bird_image.get_rect()

pipe_image = pygame.image.load("pipa.png").convert_alpha()
pipe_rect = pipe_image.get_rect()

background_image = pygame.image.load("background.png").convert()

font = pygame.font.Font(None, 36)

# Tampilan burung
def draw_bird(x, y):
    screen.blit(bird_image, (x - bird_rect.width // 2, y - bird_rect.height // 2))

# Tampilan pipa
def draw_pipe(x, height):
    screen.blit(pipe_image, (x, height - pipe_rect.height))
    pipe_bottom_y = height + GAP_HEIGHT
    screen.blit(pipe_image, (x, pipe_bottom_y))

# Tampilan score
def display_score(score):
    score_text = font.render(f"Score: {score}", True, WHITE)
    screen.blit(score_text, (10, 10))

# Tampilan game over
def display_game_over():
    game_over_text = font.render("Game Over", True, WHITE)
    retry_text = font.render("Press R to Retry", True, WHITE)
    screen.blit(game_over_text, (WIDTH // 2 - 100, HEIGHT // 2 - 50))
    screen.blit(retry_text, (WIDTH // 2 - 120, HEIGHT // 2 + 20))

# Tampilan mulai game
def display_start_screen():
    start_text = font.render("Press SPACE to Start", True, WHITE)
    screen.blit(start_text, (WIDTH // 2 - 120, HEIGHT // 2 - 50))

# Definisi main game 
def main():
    global bird_rect, pipe_rect

    clock = pygame.time.Clock()

    bird_x = 100
    bird_y = HEIGHT // 2
    bird_velocity = 0

    pipes = [{"x": WIDTH, "height": random.randint(50, HEIGHT - GAP_HEIGHT - 50), "passed": False}]
    score = 0

    game_over = False
    start_screen = True
    
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
                
            if start_screen:
                if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                    start_screen = False
            elif not game_over:
                if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                    bird_velocity = BIRD_VELOCITY
            else:
                if event.type == pygame.KEYDOWN and event.key == pygame.K_r:
                    bird_y = HEIGHT // 2
                    bird_velocity = 0
                    pipes = [{"x": WIDTH, "height": random.randint(50, HEIGHT - GAP_HEIGHT - 50), "passed": False}]
                    score = 0
                    game_over = False

        if not start_screen and not game_over:
            bird_y += bird_velocity
            bird_velocity += GRAVITY

            if bird_y > HEIGHT or bird_y < 0:
                game_over = True

            if pipes[-1]["x"] < WIDTH - 300: 
                pipes.append({"x": WIDTH, "height": random.randint(50, HEIGHT - GAP_HEIGHT - 50), "passed": False})

            for pipe in pipes:
                pipe["x"] -= 4  

                if (
                    bird_x + bird_rect.width // 2 > pipe["x"]
                    and bird_x - bird_rect.width // 2 < pipe["x"] + pipe_rect.width
                    and (bird_y - bird_rect.height // 2 < pipe["height"] or bird_y + bird_rect.height // 2 > pipe["height"] + GAP_HEIGHT)
                ):
                    game_over = True

                if bird_x - bird_rect.width // 2 > pipe["x"] + pipe_rect.width and not pipe["passed"]:
                    score += 1
                    pipe["passed"] = True 

            pipes = [pipe for pipe in pipes if pipe["x"] + pipe_rect.width > 0]

        screen.blit(background_image, (0, 0))  
        
        if start_screen:
            display_start_screen()
        else:
            draw_bird(bird_x, int(bird_y))
            for pipe in pipes:
                draw_pipe(pipe["x"], pipe["height"])
            display_score(score)
            
            if game_over:
                display_game_over()

        pygame.display.flip()
        clock.tick(FPS)

if __name__ == "__main__":
    main()