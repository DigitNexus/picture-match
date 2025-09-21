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
rows = 6
cols = 8
correct = [[0, 0, 0, 0, 0, 0, 0, 0],
           [0, 0, 0, 0, 0, 0, 0, 0],
           [0, 0, 0, 0, 0, 0, 0, 0],
           [0, 0, 0, 0, 0, 0, 0, 0],
           [0, 0, 0, 0, 0, 0, 0, 0],
           [0, 0, 0, 0, 0, 0, 0, 0]]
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
ilist = []


#importing and loading pics 
p = pygame.image.load('b1.png')
b1 = pygame.transform.scale(p,(54,54))
p = pygame.image.load('b2.png')
b2 = pygame.transform.scale(p,(54,54))
p = pygame.image.load('b3.png')
b3 = pygame.transform.scale(p,(54,54))
p = pygame.image.load('b4.png')
b4 = pygame.transform.scale(p,(54,54))
p = pygame.image.load('d1.png')
d1 = pygame.transform.scale(p,(54,54))
p = pygame.image.load('d2.png')
d2 = pygame.transform.scale(p,(54,54))
p = pygame.image.load('d3.png')
d3 = pygame.transform.scale(p,(54,54))
p = pygame.image.load('d4.png')
d4 = pygame.transform.scale(p,(54,54))
p = pygame.image.load('dk1.png')
dk1 = pygame.transform.scale(p,(54,54))
p = pygame.image.load('dk2.png')
dk2 = pygame.transform.scale(p,(54,54))
p = pygame.image.load('dk3.png')
dk3 = pygame.transform.scale(p,(54,54))
p = pygame.image.load('dk4.png')
dk4 = pygame.transform.scale(p,(54,54))
p = pygame.image.load('e1.png')
e1 = pygame.transform.scale(p,(54,54))
p = pygame.image.load('e2.png')
e2 = pygame.transform.scale(p,(54,54))
p = pygame.image.load('e3.png')
e3 = pygame.transform.scale(p,(54,54))
p = pygame.image.load('e4.png')
e4 = pygame.transform.scale(p,(54,54))
p = pygame.image.load('f1.png')
f1 = pygame.transform.scale(p,(54,54))
p = pygame.image.load('f2.png')
f2 = pygame.transform.scale(p,(54,54))
p = pygame.image.load('f3.png')
f3 = pygame.transform.scale(p,(54,54))
p = pygame.image.load('f4.png')
f4 = pygame.transform.scale(p,(54,54))
p = pygame.image.load('fg1.png')
fg1 = pygame.transform.scale(p,(54,54))
p = pygame.image.load('fg2.png')
fg2 = pygame.transform.scale(p,(54,54))
p = pygame.image.load('fg3.png')
fg3 = pygame.transform.scale(p,(54,54))
p = pygame.image.load('fg4.png')
fg4 = pygame.transform.scale(p,(54,54))
p = pygame.image.load('fl1.png')
fl1 = pygame.transform.scale(p,(54,54))
p = pygame.image.load('fl2.png')
fl2 = pygame.transform.scale(p,(54,54))
p = pygame.image.load('fl3.png')
fl3 = pygame.transform.scale(p,(54,54))
p = pygame.image.load('fl4.png')
fl4 = pygame.transform.scale(p,(54,54))
p = pygame.image.load('fy1.png')
fy1 = pygame.transform.scale(p,(54,54))
p = pygame.image.load('fy2.png')
fy2 = pygame.transform.scale(p,(54,54))
p = pygame.image.load('fy3.png')
fy3 = pygame.transform.scale(p,(54,54))
p = pygame.image.load('fy4.png')
fy4 = pygame.transform.scale(p,(54,54))
p = pygame.image.load('g1.png')
g1 = pygame.transform.scale(p,(54,54))
p = pygame.image.load('g2.png')
g2 = pygame.transform.scale(p,(54,54))
p = pygame.image.load('g3.png')
g3 = pygame.transform.scale(p,(54,54))
p = pygame.image.load('g4.png')
g4 = pygame.transform.scale(p,(54,54))
p = pygame.image.load('gd1.png')
gd1 = pygame.transform.scale(p,(54,54))
p = pygame.image.load('gd2.png')
gd2 = pygame.transform.scale(p,(54,54))
p = pygame.image.load('gd3.png')
gd3 = pygame.transform.scale(p,(54,54))
p = pygame.image.load('gd4.png')
gd4 = pygame.transform.scale(p,(54,54))
p = pygame.image.load('gh1.png')
gh1 = pygame.transform.scale(p,(54,54))
p = pygame.image.load('gh2.png')
gh2 = pygame.transform.scale(p,(54,54))
p = pygame.image.load('gh3.png')
gh3 = pygame.transform.scale(p,(54,54))
p = pygame.image.load('gh4.png')
gh4 = pygame.transform.scale(p,(54,54))
p = pygame.image.load('i1.png')
i1 = pygame.transform.scale(p,(54,54))
p = pygame.image.load('i2.png')
i2 = pygame.transform.scale(p,(54,54))
p = pygame.image.load('i3.png')
i3 = pygame.transform.scale(p,(54,54))
p = pygame.image.load('i4.png')
i4 = pygame.transform.scale(p,(54,54))
p = pygame.image.load('n1.png')
n1 = pygame.transform.scale(p,(54,54))
p = pygame.image.load('n2.png')
n2 = pygame.transform.scale(p,(54,54))
p = pygame.image.load('n3.png')
n3 = pygame.transform.scale(p,(54,54))
p = pygame.image.load('n4.png')
n4 = pygame.transform.scale(p,(54,54))
p = pygame.image.load('p1.png')
p1 = pygame.transform.scale(p,(54,54))
p = pygame.image.load('p2.png')
p2 = pygame.transform.scale(p,(54,54))
p = pygame.image.load('p3.png')
p3 = pygame.transform.scale(p,(54,54))
p = pygame.image.load('p4.png')
p4 = pygame.transform.scale(p,(54,54))
p = pygame.image.load('ps1.png')
ps1 = pygame.transform.scale(p,(54,54))
p = pygame.image.load('ps2.png')
ps2 = pygame.transform.scale(p,(54,54))
p = pygame.image.load('ps3.png')
ps3 = pygame.transform.scale(p,(54,54))
p = pygame.image.load('ps4.png')
ps4 = pygame.transform.scale(p,(54,54))
p = pygame.image.load('r1.png')
r1 = pygame.transform.scale(p,(54,54))
p = pygame.image.load('r2.png')
r2 = pygame.transform.scale(p,(54,54))
p = pygame.image.load('r3.png')
r3 = pygame.transform.scale(p,(54,54))
p = pygame.image.load('r4.png')
r4 = pygame.transform.scale(p,(54,54))
p = pygame.image.load('s1.png')
s1 = pygame.transform.scale(p,(54,54))
p = pygame.image.load('s2.png')
s2 = pygame.transform.scale(p,(54,54))
p = pygame.image.load('s3.png')
s3 = pygame.transform.scale(p,(54,54))
p = pygame.image.load('s4.png')
s4 = pygame.transform.scale(p,(54,54))
p = pygame.image.load('w1.png')
w1 = pygame.transform.scale(p,(54,54))
p = pygame.image.load('w2.png')
w2 = pygame.transform.scale(p,(54,54))
p = pygame.image.load('w3.png')
w3 = pygame.transform.scale(p,(54,54))
p = pygame.image.load('w4.png')
w4 = pygame.transform.scale(p,(54,54))

#storing them in an array
a = [b1, d1, dk1, e1, f1, fg1, fl1, fy1, g1, gd1, gh1, i1, n1, p1, ps1, r1, s1, w1, b2, d2, dk2, e2, f2, fg2, b1, d1, dk1, e1, f1, fg1, fl1, fy1, g1, gd1, gh1, i1, n1, p1, ps1, r1, s1, w1, b2, d2, dk2, e2, f2, fg2]
b = [fl2, fy2, g2, gd2, gh2, i2, n2, p2, ps2, r2, s2, w2, b3, d3, dk3, e3, f3, fg3, fl3, fy3, g3, gd3, gh3, i3, fl2, fy2, g2, gd2, gh2, i2, n2, p2, ps2, r2, s2, w2, b3, d3, dk3, e3, f3, fg3, fl3, fy3, g3, gd3, gh3, i3]
c = [n3, p3, ps3, r3, s3, w3, b4, d4, dk4, e4, f4, fg4, fl4, fy4, g4, gd4, gh4, i4, n4, p4, ps4, r4, s4, w4, n3, p3, ps3, r3, s3, w3, b4, d4, dk4, e4, f4, fg4, fl4, fy4, g4, gd4, gh4, i4, n4, p4, ps4, r4, s4, w4]
ilist=[a, b, c]

screen = pygame.display.set_mode([WIDTH, HEIGHT])
pygame.display.set_caption('Picture Match')
title_font = pygame.font.Font('Cyborg Punk.ttf', 40)
small_font = pygame.font.Font('freesansbold.ttf', 26)


def generate_board():
    global options_list
    global spaces
    global used

    x = random.choice(ilist)
    for item in x:        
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
    title_text = title_font.render('Picture Match!', True, white)
    screen.blit(title_text, (10, 20))
    board_space = pygame.draw.rect(screen, grey, [0, 100, WIDTH, HEIGHT - 200], 0)
    bottom_menu = pygame.draw.rect(screen, black, [0, HEIGHT - 100, WIDTH, 100], 0)
    restart_button = pygame.draw.rect(screen, grey, [10, HEIGHT - 90, 200, 80], 0, 5)
    restart_text = small_font.render('Restart', True, white)
    screen.blit(restart_text, (10, 520))
    score_text = small_font.render(f'Current Turns: {score}', True, white)
    screen.blit(score_text, (350, 520))
    best_text = small_font.render(f'Previous Best: {best_score}', True, white)
    screen.blit(best_text, (350, 560))
    x = random.choice(ilist)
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
                correct = [[0, 0, 0, 0, 0, 0, 0, 0],
                           [0, 0, 0, 0, 0, 0, 0, 0],
                           [0, 0, 0, 0, 0, 0, 0, 0],
                           [0, 0, 0, 0, 0, 0, 0, 0],
                           [0, 0, 0, 0, 0, 0, 0, 0],
                           [0, 0, 0, 0, 0, 0, 0, 0]]
                game_over = False


    if matches == rows * cols // 2:
        game_over = True
        winner = pygame.draw.rect(screen, grey, [10, HEIGHT - 300, WIDTH - 20, 80], 0, 5)
        winner_text = title_font.render(f'You Won in {score} moves!', True, white)
        screen.blit(winner_text, (10, HEIGHT - 290))
        if best_score > score or best_score == 0:
            best_score = score


    if first_guess:
        piece_text = small_font.render(f'{spaces[first_guess_num]}', True, blue)
        location = (first_guess_num // rows * 75 + 10, (first_guess_num - (first_guess_num // rows * rows)) * 65 + 108 + 1)
        screen.blit(spaces[first_guess_num], (location))

    if second_guess:
        piece_text = small_font.render(f'{spaces[second_guess_num]}', True, blue)
        location = (second_guess_num // rows * 75 + 10, (second_guess_num - (second_guess_num // rows * rows)) * 65 + 108 + 1)
        screen.blit(spaces[second_guess_num], (location))

    pygame.display.flip()
pygame.quit()