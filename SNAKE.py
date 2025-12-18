import pygame
import random
import sys
import os
import json  # Added for multi-score support
from Setting import *

pygame.init()

# --- INITIALIZATION ---
dis = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption('Modern Snake Game')
clock = pygame.time.Clock()
font_style = pygame.font.SysFont("bahnschrift", 25)
score_font = pygame.font.SysFont("comicsansms", 35)

# --- UPDATED: Difficulty-Specific Score Logic ---
def get_all_scores():
    """Loads the entire score dictionary from the JSON file."""
    if not os.path.exists(SCORE_FILE):
        return {"1": 0, "2": 0, "3": 0} # Default scores
    with open(SCORE_FILE, "r") as f:
        try:
            return json.load(f)
        except:
            return {"1": 0, "2": 0, "3": 0}

def get_high_score(diff_level):
    """Gets the score for a specific level (1, 2, or 3)."""
    scores = get_all_scores()
    return scores.get(diff_level, 0)

def save_high_score(new_score, diff_level):
    """Updates the score for the specific level played."""
    scores = get_all_scores()
    if new_score > scores.get(diff_level, 0):
        scores[diff_level] = new_score
        with open(SCORE_FILE, "w") as f:
            json.dump(scores, f)

# --- UI FUNCTIONS ---
def show_score(score, high_score):
    val = score_font.render(f"Score: {score}", True, TEXT_COLOR)
    dis.blit(val, [15, 15])
    high_val = font_style.render(f"Best: {high_score}", True, SNAKE_COLOR)
    dis.blit(high_val, [15, 55])

def message_screen(text, color, y_displace=0):
    text_surface = font_style.render(text, True, color)
    text_rect = text_surface.get_rect(center=(WIDTH/2, HEIGHT/2 + y_displace))
    dis.blit(text_surface, text_rect)

# --- MENU AND GAME LOOP ---
def main_menu():
    while True:
        scores = get_all_scores() # Load all scores for display
        dis.fill(BG_COLOR)
        message_screen("SELECT DIFFICULTY", SNAKE_COLOR, -120)
        
        # Display individual records
        message_screen(f"1. EASY   (Record: {scores['1']})", TEXT_COLOR, -40)
        message_screen(f"2. MEDIUM (Record: {scores['2']})", TEXT_COLOR, 0)
        message_screen(f"3. HARD   (Record: {scores['3']})", TEXT_COLOR, 40)
        
        message_screen("Press Q to QUIT", DEAD_COLOR, 140)
        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_1: return "1", SPEEDS["1"]
                if event.key == pygame.K_2: return "2", SPEEDS["2"]
                if event.key == pygame.K_3: return "3", SPEEDS["3"]
                if event.key == pygame.K_q:
                    pygame.quit()
                    sys.exit()

def game_loop(diff_key, current_speed):
    game_over = False
    game_close = False
    high_score = get_high_score(diff_key)

    x1, y1 = WIDTH / 2, HEIGHT / 2
    x1_change, y1_change = 0, 0
    snake_list = []
    snake_len = 1

    foodx = round(random.randrange(0, WIDTH - SNAKE_BLOCK) / 20.0) * 20.0
    foody = round(random.randrange(0, HEIGHT - SNAKE_BLOCK) / 20.0) * 20.0

    while not game_over:
        while game_close:
            save_high_score(snake_len - 1, diff_key) # Save to correct key
            dis.fill(BG_COLOR)
            message_screen("GAME OVER!", DEAD_COLOR, -50)
            message_screen("Press C to Play Again or Q to Quit", TEXT_COLOR, 20)
            show_score(snake_len - 1, get_high_score(diff_key))
            pygame.display.flip()

            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_q:
                        game_over = True
                        game_close = False
                    if event.key == pygame.K_c:
                        new_diff, new_speed = main_menu()
                        game_loop(new_diff, new_speed)
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                game_over = True
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT and x1_change == 0:
                    x1_change, y1_change = -SNAKE_BLOCK, 0
                elif event.key == pygame.K_RIGHT and x1_change == 0:
                    x1_change, y1_change = SNAKE_BLOCK, 0
                elif event.key == pygame.K_UP and y1_change == 0:
                    y1_change, x1_change = -SNAKE_BLOCK, 0
                elif event.key == pygame.K_DOWN and y1_change == 0:
                    y1_change, x1_change = SNAKE_BLOCK, 0

        # Movement and Boundary logic
        x1 += x1_change
        y1 += y1_change
        if x1 >= WIDTH or x1 < 0 or y1 >= HEIGHT or y1 < 0:
            game_close = True

        dis.fill(BG_COLOR)
        pygame.draw.rect(dis, FOOD_COLOR, [foodx, foody, SNAKE_BLOCK, SNAKE_BLOCK])
        
        snake_head = [x1, y1]
        snake_list.append(snake_head)
        if len(snake_list) > snake_len:
            del snake_list[0]

        for segment in snake_list[:-1]:
            if segment == snake_head:
                game_close = True

        # Draw Snake
        for x in snake_list:
            pygame.draw.rect(dis, SNAKE_COLOR, [x[0], x[1], SNAKE_BLOCK, SNAKE_BLOCK])
            pygame.draw.rect(dis, BG_COLOR, [x[0], x[1], SNAKE_BLOCK, SNAKE_BLOCK], 1)

        show_score(snake_len - 1, high_score)
        pygame.display.flip()

        if x1 == foodx and y1 == foody:
            foodx = round(random.randrange(0, WIDTH - SNAKE_BLOCK) / 20.0) * 20.0
            foody = round(random.randrange(0, HEIGHT - SNAKE_BLOCK) / 20.0) * 20.0
            snake_len += 1

        clock.tick(current_speed)

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    diff_key, speed = main_menu()
    game_loop(diff_key, speed)