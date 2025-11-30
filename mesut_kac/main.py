import pygame
import random

# Pygame'i başlat
pygame.init()

# Ekran boyutları
screen_width = 800
screen_height = 600

# Pencereyi oluştur
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Mesut Kaç")

# Renkler
white = (255, 255, 255)
black = (0, 0, 0)
red = (255, 0, 0)
green = (0, 255, 0)

# Font
font = pygame.font.Font(None, 36)

# Saat (FPS için)
clock = pygame.time.Clock()
fps = 60

# Oyuncu ayarları
player_size = 100
player_x = 50
player_y = screen_height - player_size
player_y_velocity = 0
gravity = 1
jump_strength = -20
is_jumping = False
ground_level = screen_height - player_size

# Karakteri yükle
try:
    player_img = pygame.image.load('mesut_kac/assets/mesut.jpg').convert_alpha()
    player_img = pygame.transform.scale(player_img, (player_size, player_size))
except pygame.error as e:
    print(f"Oyuncu görseli yüklenemedi: {e}")
    player_img = pygame.Surface((player_size, player_size))
    player_img.fill(red)

player_rect = player_img.get_rect(topleft=(player_x, player_y))

# Esen (engel) karakterini yükle
try:
    esen_img = pygame.image.load('mesut_kac/assets/esen.jpg').convert_alpha()
    esen_img = pygame.transform.scale(esen_img, (player_size, player_size))
except pygame.error as e:
    print(f"Esen görseli yüklenemedi: {e}")
    esen_img = pygame.Surface((player_size, player_size))
    esen_img.fill(green)


# Engel ayarları
obstacle_speed = 5
obstacles = []
obstacle_spawn_timer = 0
obstacle_spawn_rate = 120 # Her 120 frame'de bir (yaklaşık 2 saniye)

# Oyun durumu
game_over = False
score = 0

# Oyun döngüsü
running = True
while running:
    # FPS'i ayarla
    clock.tick(fps)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and not is_jumping and not game_over:
                is_jumping = True
                player_y_velocity = jump_strength
            if event.key == pygame.K_r and game_over: # Yeniden başlatma
                # Oyunu sıfırla
                player_rect.y = ground_level
                is_jumping = False
                player_y_velocity = 0
                obstacles = []
                score = 0
                game_over = False


    if not game_over:
        # Skoru artır
        score += 1

        # Zıplama mekaniği
        if is_jumping:
            player_y_velocity += gravity
            player_rect.y += player_y_velocity
            if player_rect.y >= ground_level:
                player_rect.y = ground_level
                is_jumping = False
                player_y_velocity = 0

        # Engel oluşturma
        obstacle_spawn_timer += 1
        if obstacle_spawn_timer >= obstacle_spawn_rate:
            obstacle_spawn_timer = 0
            obstacle_rect = esen_img.get_rect(
                bottomleft=(screen_width, screen_height)
            )
            obstacles.append(obstacle_rect)

        # Engelleri hareket ettir
        for obstacle in obstacles:
            obstacle.x -= obstacle_speed

        # Ekran dışına çıkan engelleri sil
        obstacles = [obstacle for obstacle in obstacles if obstacle.right > 0]

        # Çarpışma tespiti
        for obstacle in obstacles:
            if player_rect.colliderect(obstacle):
                game_over = True

    # --- Çizim ---
    # Ekranı beyazla doldur
    screen.fill(white)

    # Karakteri ekrana çiz
    screen.blit(player_img, player_rect)

    # Engelleri ekrana çiz
    for obstacle in obstacles:
        screen.blit(esen_img, obstacle)

    # Skoru göster
    score_text = font.render(f"Puan: {score}", True, black)
    screen.blit(score_text, (10, 10))


    if game_over:
        # Oyun bitti ekranı
        # Arka planı biraz karartmak için yarı saydam bir yüzey oluştur
        overlay = pygame.Surface((screen_width, screen_height), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 128)) # Yarı saydam siyah
        screen.blit(overlay, (0, 0))

        # Oyun bitti yazısı
        large_font = pygame.font.Font(None, 74)
        game_over_text = large_font.render("Oyun Bitti", True, white)
        game_over_rect = game_over_text.get_rect(center=(screen_width/2, screen_height/2 - 100))
        screen.blit(game_over_text, game_over_rect)

        # Final skoru
        final_score_text = font.render(f"Final Puan: {score}", True, white)
        final_score_rect = final_score_text.get_rect(center=(screen_width/2, screen_height/2 - 20))
        screen.blit(final_score_text, final_score_rect)

        # Yeniden başlatma yazısı
        restart_text = font.render("Yeniden baslamak icin 'R' tusuna basin", True, white)
        restart_rect = restart_text.get_rect(center=(screen_width/2, screen_height/2 + 50))
        screen.blit(restart_text, restart_rect)


    # Ekranı güncelle
    pygame.display.flip()

# Pygame'den çık
pygame.quit()
