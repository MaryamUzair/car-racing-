import pygame
from pygame.locals import *
import random
import sys

# Set up display
size = width, height = (800, 700)
road_w = int(width / 1.6)
roadmark_w = int(width / 80)
right_lane = width / 2 + road_w / 4
left_lane = width / 2 - road_w / 4

pygame.init()
screen = pygame.display.set_mode(size)
pygame.display.set_caption("Two-Lane Dodge Game")
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 72)

# Load player car
car = pygame.image.load("car.png")
car_loc = car.get_rect()
car_loc.center = right_lane, height * 0.8

# Load enemy car
car2 = pygame.image.load("otherCar.png")
car2_loc = car2.get_rect()
car2_loc.center = left_lane, -200

def show_game_over():
    screen.fill((0, 0, 0))
    msg = font.render("Game Over!", True, (255, 0, 0))
    screen.blit(msg, (width / 2 - msg.get_width() / 2, height / 2 - msg.get_height() / 2))
    pygame.display.update()
    pygame.time.wait(2000)

# Game loop
running = True
game_over = False
while running:
    clock.tick(60)
    if not game_over:
        screen.fill((60, 220, 0))

        # Draw road and lane lines
        pygame.draw.rect(screen, (50, 50, 50), (width / 2 - road_w / 2, 0, road_w, height))
        pygame.draw.rect(screen, (255, 240, 60), (width / 2 - roadmark_w / 2, 0, roadmark_w, height))
        pygame.draw.rect(screen, (255, 255, 255), (width / 2 - road_w / 2 + roadmark_w * 2, 0, 4, height))
        pygame.draw.rect(screen, (255, 255, 255), (width / 2 + road_w / 2 - roadmark_w * 2 - 4, 0, 4, height))

        # Move enemy car
        car2_loc[1] += 10
        if car2_loc[1] > height:
            if random.randint(0, 1) == 0:
                car2_loc.center = right_lane, -200
            else:
                car2_loc.center = left_lane, -200

        # Handle events
        for event in pygame.event.get():
            if event.type == QUIT:
                running = False
            if event.type == KEYDOWN:
                if event.key in [K_a, K_LEFT] and car_loc.centerx > left_lane:
                    car_loc = car_loc.move([-road_w / 2, 0])
                if event.key in [K_d, K_RIGHT] and car_loc.centerx < right_lane:
                    car_loc = car_loc.move([road_w / 2, 0])

        # Check collision
        if car_loc.colliderect(car2_loc):
            game_over = True
            show_game_over()

        # Draw cars
        screen.blit(car, car_loc)
        screen.blit(car2, car2_loc)
        pygame.display.update()

    else:
        # Wait for a moment then exit the loop
        pygame.time.wait(1500)
        running = False

pygame.quit()
sys.exit()