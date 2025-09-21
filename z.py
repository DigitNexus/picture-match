import random
import pygame

pygame.init()

WIDTH = 600
HEIGHT = 600
white = (255, 255, 255)
black = (0, 0, 0)
blue = (0, 0, 255)
green = (0, 255, 0)
grey = (128, 128, 128)
fps = 60
timer = pygame.time.Clock()
rows = 4
cols = 4
correct = [[0, 0, 0, 0],
           [0, 0, 0, 0],
           [0, 0, 0, 0],
           [0, 0, 0, 0]]
options_list = []
spaces = []
used = []
new_board = True
first_guess = False
second_guess = False
first_guess_num = 0
second_guess_num = 0
score = 0
best_score = 0
matches = 0
game_over = False
catp = pygame.image.load('catface1.jpg')
cat1 = pygame.transform.scale(catp,(50,50))
catp = pygame.image.load('catface2.jpg')
cat2 = pygame.transform.scale(catp,(50,50))
catp = pygame.image.load('catface3.jpg')
cat3 = pygame.transform.scale(catp,(50,50))
catp = pygame.image.load('catface4.jpg')
cat4 = pygame.transform.scale(catp,(50,50))
catp = pygame.image.load('catface5.jpg')
cat5 = pygame.transform.scale(catp,(50,50))
catp = pygame.image.load('catface6.jpg')
cat6 = pygame.transform.scale(catp,(50,50))
catp = pygame.image.load('catface7.jpg')
cat7 = pygame.transform.scale(catp,(50,50))
catp = pygame.image.load('catface8.jpg')
cat8 = pygame.transform.scale(catp,(50,50))

cats=[cat1,cat2,cat3,cat4,cat5,cat6,cat7,cat8,cat1,cat2,cat3,cat4,cat5,cat6,cat7,cat8]
screen = pygame.display.set_mode([WIDTH, HEIGHT])
pygame.display.set_caption('Picture match')
title_font = pygame.font.Font('freesansbold.ttf', 56)
small_font = pygame.font.Font('freesansbold.ttf', 26)


def generate_board():
    global options_list
    global spaces
    global used
    for item in cats:
        options_list.append(item)

    for item in range(rows * cols):
        piece = random.choice(options_list)
        spaces.append(piece)
        options_list.remove(piece)
        if piece in used:
            used.remove(piece)
        else:
            used.append(piece)


def draw_backgrounds():
    top_menu = pygame.draw.rect(screen, black, [0, 0, WIDTH, 100])
    title_text = title_font.render('Picture match', True, white)
    screen.blit(title_text, (10, 20))
    board_space = pygame.draw.rect(screen, grey, [0, 100, WIDTH, HEIGHT - 200], 0)
    bottom_menu = pygame.draw.rect(screen, black, [0, HEIGHT - 100, WIDTH, 100], 0)
    restart_button = pygame.draw.rect(screen, grey, [10, HEIGHT - 90, 200, 80], 0, 5)
    restart_text = title_font.render('Restart', True, white)
    screen.blit(restart_text, (10, 520))
    score_text = small_font.render(f'Current Turns: {score}', True, white)
    screen.blit(score_text, (350, 520))
    best_text = small_font.render(f'Previous Best: {best_score}', True, white)
    screen.blit(best_text, (350, 560))
    return restart_button


def draw_board():
    global rows
    global cols
    global correct
    board_list = []
    
    for i in range(cols):
        for j in range(rows):
            
            piece = pygame.draw.rect(screen, white, [i * 75 + 12, j * 65 + 112, 50, 50], 0, 4)
            board_list.append(piece)
  
    for r in range(rows):
        for c in range(cols):
            if correct[r][c] == 1:
                pygame.draw.rect(screen, grey, [c* 75 + 10, r * 65 + 110, 54, 54])
                
    return board_list


def check_guesses(first, second):
    global spaces
    global correct
    global score
    global matches
    if spaces[first] == spaces[second]:
        col1 = first // rows
        col2 = second // rows
        row1 = first - (first // rows * rows)
        row2 = second - (second // rows * rows)
        if correct[row1][col1] == 0 and correct[row2][col2] == 0:
            correct[row1][col1] = 1
            correct[row2][col2] = 1
            score += 1
            matches += 1
    else:
        score += 1


running = True
while running:
    timer.tick(fps)
    screen.fill(white)
    if new_board:
        generate_board()
        new_board = False

    restart = draw_backgrounds()
    board = draw_board()

    if first_guess and second_guess:
        check_guesses(first_guess_num, second_guess_num)
        pygame.time.delay(1000)
        first_guess = False
        second_guess = False

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.MOUSEBUTTONDOWN:
            for i in range(len(board)):
                button = board[i]
                if not game_over:
                    if button.collidepoint(event.pos) and not first_guess:
                        first_guess = True
                        first_guess_num = i
                    if button.collidepoint(event.pos) and not second_guess and first_guess and i != first_guess_num:
                        second_guess = True
                        second_guess_num = i
            if restart.collidepoint(event.pos):
                options_list = []
                used = []
                spaces = []
                new_board = True
                score = 0
                matches = 0
                first_guess = False
                second_guess = False
                correct = [[0, 0, 0, 0],
                           [0, 0, 0, 0],
                           [0, 0, 0, 0],
                           [0, 0, 0, 0]]
                game_over = False


    if matches == rows * cols // 2:
        game_over = True
        winner = pygame.draw.rect(screen, grey, [10, HEIGHT - 300, WIDTH - 20, 80], 0, 5)
        winner_text = title_font.render(f'You Won in {score} moves!', True, white)
        screen.blit(winner_text, (10, HEIGHT - 290))
        if best_score > score or best_score == 0:
            best_score = score


    if first_guess:
        location = (first_guess_num // rows * 75 + 12, (first_guess_num - (first_guess_num // rows * rows)) * 65 + 112)
        screen.blit(spaces[first_guess_num], (location))

    if second_guess:
        location = (second_guess_num // rows * 75 + 12, (second_guess_num - (second_guess_num // rows * rows)) * 65 + 112)
        screen.blit(spaces[second_guess_num], (location))

    pygame.display.flip()
pygame.quit()