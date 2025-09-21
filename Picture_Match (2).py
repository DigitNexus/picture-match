import pygame
from pygame import mixer
import random
from gtts import gTTS
import time
import sqlite3


pygame.init()
mixer.init()

mixer.music.load('bgmusic.wav')
WIDTH = 600
HEIGHT = 600
fps = 60
timer = pygame.time.Clock()
screen = pygame.display.set_mode([WIDTH, HEIGHT])
main_menu = True
font = pygame.font.Font('freesansbold.ttf', 24)
menu_command = 0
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
score = 30
best_score = 0
matches = 0
game_over = False
ilist = []
dark_theme= False
music=False
btn_press =False
select=False
submission=False
user_text=''
username=''
x=[]

#loading and transforming pics 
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
arr = pygame.image.load('back_black.png')
arrow2 = pygame.transform.scale(arr,(50,50))
arr2 = pygame.image.load('back_grey.png')
arrow = pygame.transform.scale(arr2,(50,50))
arr1 = pygame.image.load('back_white.png')
arrow1 = pygame.transform.scale(arr1,(50,50))
sp= pygame.image.load("tts_grey.png")
sp2=pygame.transform.scale(sp, (50,50))
imp = pygame.image.load("sky.jpg")
imp1=pygame.transform.scale(imp, (600,900))
imp=pygame.image.load("snow1.jpg")
imp2=pygame.transform.scale(imp, (600,600))


a = [b1, d1, dk1, e1, f1, fg1, fl1, fy1, g1, gd1, gh1, i1, n1, p1, ps1, r1, s1, w1, b2, d2, dk2, e2, f2, fg2, b1, d1, dk1, e1, f1, fg1, fl1, fy1, g1, gd1, gh1, i1, n1, p1, ps1, r1, s1, w1, b2, d2, dk2, e2, f2, fg2]
b = [fl2, fy2, g2, gd2, gh2, i2, n2, p2, ps2, r2, s2, w2, b3, d3, dk3, e3, f3, fg3, fl3, fy3, g3, gd3, gh3, i3, fl2, fy2, g2, gd2, gh2, i2, n2, p2, ps2, r2, s2, w2, b3, d3, dk3, e3, f3, fg3, fl3, fy3, g3, gd3, gh3, i3]
c = [n3, p3, ps3, r3, s3, w3, b4, d4, dk4, e4, f4, fg4, fl4, fy4, g4, gd4, gh4, i4, n4, p4, ps4, r4, s4, w4, n3, p3, ps3, r3, s3, w3, b4, d4, dk4, e4, f4, fg4, fl4, fy4, g4, gd4, gh4, i4, n4, p4, ps4, r4, s4, w4]
ilist=[a, b, c]
x=random.choice(ilist)
screen = pygame.display.set_mode([WIDTH, HEIGHT])
pygame.display.set_caption('Picture Match')
title_font = pygame.font.Font('Cyborg Punk.ttf', 40)
ts_font = pygame.font.Font('Cyborg Punk.ttf', 30)
small_font = pygame.font.Font('freesansbold.ttf', 26)
if music:
    mixer.music.unpause()


def generate_board():
    global ilist
    global options_list
    global spaces
    global used
    x=random.choice(ilist)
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
    global ilist
    global x
    cnect = sqlite3.connect('Picture_Match_data.db')
    cursor =cnect.cursor()
    r=cursor.execute('''select max(Score) from Picture_Match_Data''')
    for i in r:
        best_score=i[0]
    cnect.close()
    
    if dark_theme:
        top_menu = pygame.draw.rect(screen, grey, [0, 0, WIDTH, 100])
        title_text = title_font.render('Picture Match!', True, black )
        screen.blit(title_text, (65, 15))
        board_space = pygame.draw.rect(screen, 'black', [0, 100, WIDTH, HEIGHT - 200], 0)
        bottom_menu = pygame.draw.rect(screen, grey, [0, HEIGHT - 100, WIDTH, 100], 0)
        restart_button = pygame.draw.rect(screen, 'lightgrey', [10, HEIGHT - 90, 240, 80], 0, 5)
        restart_text = ts_font.render('Restart', True, black)
        screen.blit(restart_text, (25, 523))
        score_text = small_font.render(f'Current Score: {score}', True, black)
        screen.blit(score_text, (350, 520))
        best_text = small_font.render(f'Previous Best: {best_score}', True, black)
        screen.blit(best_text, (350, 560))
    else:
        top_menu = pygame.draw.rect(screen, grey, [0, 0, WIDTH, 100])
        title_text = title_font.render('Picture Match!', True, white)
        screen.blit(title_text, (65, 15))
        board_space = pygame.draw.rect(screen, 'grey', [0, 100, WIDTH, HEIGHT - 200], 0)
        bottom_menu = pygame.draw.rect(screen, grey, [0, HEIGHT - 100, WIDTH, 100], 0)
        restart_button = pygame.draw.rect(screen, 'light grey', [10, HEIGHT - 90, 240, 80], 4, 5)
        restart_text = ts_font.render('Restart', True, white)
        screen.blit(restart_text, (25, 523))
        score_text = small_font.render(f'Current Score: {score}', True, white)
        screen.blit(score_text, (350, 520))
        best_text = small_font.render(f'Previous Best: {best_score}', True, white)
        screen.blit(best_text, (350, 560))
    x=random.choice(ilist)
    return restart_button


def draw_board():
    global rows
    global cols
    global correct
    board_list = []
    for i in range(cols):
        for j in range(rows):
            piece = pygame.draw.rect(screen, 'light grey', [i * 75 + 12, j * 65 + 112, 50, 50], 0, 4)
            border=pygame.draw.rect(screen, 'dark grey', [i * 75 + 10, j * 65 + 110, 52, 52], 5, 4)
            board_list.append(piece)
    for r in range(rows):
        for c in range(cols):
            if correct[r][c] == 1:
                if dark_theme:
                    pygame.draw.rect(screen, 'black', [c* 75 + 10, r * 65 + 110, 54, 54])
                else:
                    pygame.draw.rect(screen, 'grey', [c* 75 + 10, r * 65 + 110, 54, 54])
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
            score += 5
            matches += 1
    else:
        score -= 1


class Button:
    def __init__(self, txt, pos):
        self.text = txt
        self.pos = pos
        self.button = pygame.rect.Rect((self.pos[0], self.pos[1]), (250, 40))
    def draw(self):
        if dark_theme:
            pygame.draw.rect(screen, 'dark grey', self.button, 0, 5)
            pygame.draw.rect(screen, grey, [self.pos[0], self.pos[1], 250, 40], 5, 5)
        else:
            pygame.draw.rect(screen, 'light grey', self.button, 0, 5)
            pygame.draw.rect(screen, grey, [self.pos[0], self.pos[1], 250, 40], 5, 5)
        text2 = font.render(self.text, True, 'black')
        screen.blit(text2, (self.pos[0] + 15, self.pos[1] + 7))

    def check_clicked(self):
        if self.button.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0]:
            return True
        else:
            return False


def draw_menu():
    if music:
        mixer.music.unpause() 
    else:
        mixer.music.pause()
    command = -1
    if dark_theme:
        screen.blit(imp2, (0,0))
        title_text = title_font.render('Picture Match!', True, white)
    else:
        screen.blit(imp1,(0,0))
        title_text = title_font.render('Picture Match!', True, white)
    screen.blit(title_text, (42, 40))
    play = Button('Play', (175, 180))
    play.draw()
    button1 = Button('Instructions', (175, 240))
    button1.draw()
    button2 = Button('Settings', (175, 300))
    button2.draw()
    button3 = Button('Previous Data', (175, 360))
    button3.draw()
    button4 = Button('Quit', (175, 420))
    button4.draw()
    if play.check_clicked():
        command = 0
    if button1.check_clicked():
        command = 1
    if button2.check_clicked():
        command = 2
    if button3.check_clicked():
        command = 3
    if button4.check_clicked():
        command = 4
    return command


def show_data(font_color):
    cnect = sqlite3.connect('Picture_Match_data.db')
    cursor =cnect.cursor()
    q1 =  'Select * from Picture_Match_data'
    r=cursor.execute(q1)
    a=0
    for i in r:
        u=i[0]
        s=str(i[1])
        us=font.render(u, True, font_color)
        sc=font.render(s, True, font_color)
        screen.blit(us,(30,140+(a*40)))
        screen.blit(sc,(410,140+(a*40)))
        a=a+1


def draw_game(events_list):
    global new_board
    global first_guess
    global second_guess
    global restart
    global board
    global matches
    global options_list
    global used
    global run
    global correct
    global game_over
    global spaces
    global first_guess_num
    global second_guess_num
    global score
    global best_score
    global select
    global user_text
    global username
    global submission
    if dark_theme:
        arrow=arrow2
    else:
        arrow=arrow1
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
    for event in events_list:
        if event.type == pygame.QUIT:
            run = False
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
                score = 30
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
        winner = pygame.draw.rect(screen, grey, [0, 150, 600, 300], 0, 5)
        winner_text =ts_font.render(f'You Won scored {score}!', True, white)
        screen.blit(winner_text, (35, 165))
        submit=pygame.Rect(10, 380, 100, 40)
        rect_values=pygame.Rect(10, 303, 200, 41)
        request=small_font.render("Please enter your name in the given box", True, white)
        screen.blit(request, (10, 245))
        msg = font.render("Submit", True, grey)
        sub = pygame.draw.rect(screen, white, submit, 0, 5)
        screen.blit(msg, (15, 387))
        if best_score > score or best_score == 0:
            best_score = score
        for event in events_list:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_BACKSPACE:
                    user_text = user_text[:-1]
                else:
                    user_text += event.unicode
            if event.type == pygame.MOUSEBUTTONDOWN:
                if rect_values.collidepoint(event.pos):
                    select=True
                if submit.collidepoint(event.pos):
                    submission= 1
                    username=user_text
                    cnect = sqlite3.connect('Picture_Match_data.db')
                    cursor =cnect.cursor()
                    cursor.execute('''Create table if not exists Picture_Match_Data(
                                username varchar(50),
                                score int
                                    )''')
                    u=username
                    s=score
                    a=(u,s)
                    val=[a]
                    q=("Insert into Picture_Match_Data values(?,?)")
                    cursor.executemany(q,val)
                    cnect.commit()
                    cnect.close()
        if select:
            rect = pygame.draw.rect(screen, white, rect_values, 3, 5)
            usr_text = small_font.render(user_text, True, white)
            screen.blit(usr_text, (20, 312))
        else:
            rect = pygame.draw.rect(screen, white, rect_values,5,5)
            usr_text = small_font.render("Type Here", True, white)
            screen.blit(usr_text, (20, 312))
    if first_guess:
        location = (first_guess_num // rows * 75 + 10, (first_guess_num - (first_guess_num // rows * rows)) * 65 + 108 + 1)
        screen.blit(spaces[first_guess_num], (location))

    if second_guess:
        location = (second_guess_num // rows * 75 + 10, (second_guess_num - (second_guess_num // rows * rows)) * 65 + 108 + 1)
        screen.blit(spaces[second_guess_num], (location))
    menu_btn = screen.blit(arrow, (5,20))
    for event in events_list:
        if event.type == pygame.QUIT:
            run = False
            pygame.quit()
        if event.type == pygame.MOUSEBUTTONDOWN:
            menu = menu_btn.collidepoint(event.pos)
            return menu


def instructions(events_list):
    global btn_press
    if dark_theme:
        screen.blit(imp2, (0,0))
        font_color="grey"
    else:
        screen.blit(imp1, (0,0))
        font_color="black"
    text=["1. Match identical pictures.","2. On each mouse click the picture will be revealed.","3. For each correct match your score will","   increase by 5.","4. For each incorrect match you lose a point.","5. Play until every card is matched.","6. Try to beat the previous best score.","7. Enjoy!"]
    num=0
    for x in text:
        txt=font.render(x, True, font_color)
        screen.blit(txt, (5,100+num*40))
        num=num+1
    txt1=font.render('Instructions', True, font_color)
    screen.blit(txt1, (65,22))
    menu_btn = screen.blit(arrow, (5,10))
    btn = screen.blit(sp2, (545,10))
    if btn_press:
        pygame.mixer.Channel(1).play(pygame.mixer.Sound('speech1.wav'))
    else:
        if music:
            mixer.music.unpause()
    for event in events_list:
        if event.type == pygame.QUIT:
            run = False
            pygame.quit()
        if event.type == pygame.MOUSEBUTTONDOWN:
            if btn.collidepoint(event.pos):
                btn_press= not btn_press               
            menu = menu_btn.collidepoint(event.pos)
            return menu


def settings(events_list):
    global music
    global dark_theme
    global colour
    if music:
        mixer.music.unpause()
        msg1="Music: on"  
    else:
        mixer.music.pause()
        msg1="Music: off"
    if dark_theme:
        screen.blit(imp2, (0,0))
        colour="black"
        font_color="grey"
        msg="Theme: Dark"
    else:
        screen.blit(imp1, (0,0))
        colour=grey
        font_color="black"
        msg="Theme: Light"

    mixer.music.play(-1)
    ct_btn = pygame.draw.rect(screen, font_color, [100, 210, 380, 40], 5, 5)
    txt=font.render('Click me to change theme', True, font_color)
    screen.blit(txt, (106, 218))
    txt2=font.render(msg, True, font_color)
    screen.blit(txt2, (100,180))
    txt1=font.render('Settings', True, font_color)
    screen.blit(txt1, (245, 22))
    m_btn = pygame.draw.rect(screen, font_color, [100, 310, 388, 40], 5, 5)
    txt=font.render('Click me to switch on/off music', True, font_color)
    screen.blit(txt, (106,318))
    txt3=font.render(msg1, True, font_color)
    screen.blit(txt3, (100,280))
    menu_btn = screen.blit(arrow, (5, 10))
    for event in events_list:
        if event.type == pygame.QUIT:
            run = False
            pygame.quit()
        if event.type == pygame.MOUSEBUTTONDOWN:
            if ct_btn.collidepoint(event.pos):
                dark_theme=not dark_theme
            if m_btn.collidepoint(event.pos):
                music=not music
            menu = menu_btn.collidepoint(event.pos)
            return menu


def prev_data(events_list):
    if dark_theme:
        screen.blit(imp2, (0,0))
        font_color="grey"
    else:
        screen.blit(imp1, (0,0))
        font_color="black"
    txt1=font.render('Previous Score', True, font_color)
    screen.blit(txt1, (65, 22))
    show_data(font_color)
    user = small_font.render('Username', True, font_color)
    points = small_font.render('Score', True, font_color)
    screen.blit(user,(30,90))
    screen.blit(points,(390,90))
    menu_btn = screen.blit(arrow, (5, 10))
    for event in events_list:
        if event.type == pygame.QUIT:
            run = False
            pygame.quit()
        if event.type == pygame.MOUSEBUTTONDOWN:
            menu = menu_btn.collidepoint(event.pos)
            return menu


run = True
while run:
    if dark_theme:
        screen.blit(imp2, (0,0))
    else:
        screen.blit(imp1, (0,0))
    timer.tick(fps)
    if main_menu==True:
        menu_command = draw_menu()
        if menu_command != -1:
            main_menu = False
        events_list = pygame.event.get()
        for event in events_list:
            if event.type == pygame.QUIT:
                run = False
        pygame.display.flip()   
    else:
        events_list = pygame.event.get()
        if menu_command ==0:
            main_menu = draw_game(events_list)
        elif menu_command == 1:
            main_menu=instructions(events_list)
        elif menu_command == 2:
            main_menu=settings(events_list) 
        elif menu_command == 3:
            main_menu=prev_data(events_list)
        elif menu_command == 4:
            run=False
            pygame.quit()
        for event in events_list:
            if event.type == pygame.QUIT:
                run = False
        pygame.display.flip()
pygame.quit()