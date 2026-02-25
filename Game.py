import pygame
import random

pygame.init()

WIDTH = 900
HEIGHT = 500
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Car Game - Level Mode")

clock = pygame.time.Clock()

WHITE = (255,255,255)
BLACK = (0,0,0)

# تصاویر
car_img = pygame.image.load("car.png")
person_img = pygame.image.load("person.png")
cactus_img = pygame.image.load("cactus.png")

car_img = pygame.transform.scale(car_img, (80, 50))
person_img = pygame.transform.scale(person_img, (50, 80))
cactus_img = pygame.transform.scale(cactus_img, (60, 70))

# ماشین
car_rect = car_img.get_rect()
car_rect.x = 150
car_rect.y = HEIGHT - 100
car_speed = 6

# متغیرهای مرحله
level = 1
score = 0
score_to_next_level = 5
lives = 3

font = pygame.font.SysFont(None, 40)
big_font = pygame.font.SysFont(None, 70)

def create_obstacle():
    obstacle_type = random.choice(["person", "cactus"])
    img = person_img if obstacle_type == "person" else cactus_img
    rect = img.get_rect()
    rect.x = WIDTH + random.randint(0, 400)
    rect.y = HEIGHT - rect.height - 30
    return img, rect

obstacles = [create_obstacle()]

game_over = False
stage_complete = False
running = True

while running:
    clock.tick(60)
    screen.fill((180,180,180))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if stage_complete:
            if event.type == pygame.KEYDOWN and event.key == pygame.K_n:
                stage_complete = False

        if game_over:
            if event.type == pygame.KEYDOWN and event.key == pygame.K_r:
                level = 1
                score = 0
                lives = 3
                car_rect.y = HEIGHT - 100
                obstacles = [create_obstacle()]
                game_over = False

    if not game_over and not stage_complete:
        keys = pygame.key.get_pressed()
        if keys[pygame.K_UP]:
            car_rect.y -= car_speed
        if keys[pygame.K_DOWN]:
            car_rect.y += car_speed

        if car_rect.y < 0:
            car_rect.y = 0
        if car_rect.y > HEIGHT - car_rect.height:
            car_rect.y = HEIGHT - car_rect.height

        for i in range(len(obstacles)):
            img, rect = obstacles[i]
            rect.x -= (5 + level * 2)

            if rect.x < -rect.width:
                obstacles[i] = create_obstacle()
                score += 1

            if car_rect.colliderect(rect):
                lives -= 1
                obstacles[i] = create_obstacle()
                pygame.time.delay(300)

                if lives <= 0:
                    game_over = True

            screen.blit(img, rect)

        if score >= score_to_next_level:
            level += 1
            score = 0
            obstacles.append(create_obstacle())
            stage_complete = True

    screen.blit(car_img, car_rect)

    level_text = font.render("Level: " + str(level), True, BLACK)
    score_text = font.render("Score: " + str(score), True, BLACK)
    lives_text = font.render("Lives: " + str(lives), True, BLACK)

    screen.blit(level_text, (20, 20))
    screen.blit(score_text, (20, 60))
    screen.blit(lives_text, (20, 100))

    if stage_complete:
        text1 = big_font.render("STAGE COMPLETE!", True, (0,150,0))
        text2 = font.render("Press N for Next Level", True, BLACK)
        screen.blit(text1, (WIDTH//2 - 250, HEIGHT//2 - 50))
        screen.blit(text2, (WIDTH//2 - 180, HEIGHT//2 + 20))

    if game_over:
        over_text = big_font.render("GAME OVER", True, (200,0,0))
        restart_text = font.render("Press R to Restart", True, BLACK)
        screen.blit(over_text, (WIDTH//2 - 200, HEIGHT//2 - 50))
        screen.blit(restart_text, (WIDTH//2 - 150, HEIGHT//2 + 20))

    pygame.display.update()

pygame.quit()
