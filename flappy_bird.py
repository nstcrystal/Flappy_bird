import pygame, time, random
import sys, os

def resource_path(path):
    if hasattr(sys, "_MEIPASS"):
        return os.path.join(sys._MEIPASS, path)
    return os.path.join(os.path.abspath("."), path)


pygame.mixer.pre_init(frequency=44100, size=-16, channels=2, buffer=512)
pygame.init()

# function
def draw_floor():
    screen.blit(floor, (floor_x_position, 530))
    screen.blit(floor, (floor_x_position + 378, 530))

def create_pipe():
    random_pipi_position = random.choice(pipe_height)
    bottom_new_pipe = pipe.get_rect(midtop = (450, random_pipi_position))
    top_new_pipe = pipe.get_rect(midtop = (450, random_pipi_position - 670))
    return bottom_new_pipe, top_new_pipe

def pipe_space(pipe_list):
    for pipes in pipe_list:
        pipes.centerx -= 5
    return pipe_list

def draw_pipe(pipe_list):
    for pipes in pipe_list:
        if pipes.bottom >= 672:
            screen.blit(pipe, pipes)
        else:
            flip_pipe = pygame.transform.flip(pipe, False, True)
            screen.blit(flip_pipe, pipes)
        
def delete_pipe(pipe_list):
    for pipes in pipe_list:
        if pipes.centerx <= -20:
            pipe_list.remove(pipes)
    return pipe_list

def check_collision(pipe_list):
    for pipes in pipe_list:
        if bird_rectangle.colliderect(pipes):
            hit_sound.play()
            return True
    if bird_rectangle.top <= -20 or bird_rectangle.bottom >= 530:
        hit_sound.play()
        return True
    return False
        
def rotate_bird(old_bird):
    new_bird = pygame.transform.rotozoom(old_bird, -bird_movement*4, 1)
    return new_bird

def bird_animation():
    new_bird = bird_list[bird_wing]
    new_bird = pygame.transform.scale(new_bird, (52, 32))
    new_bird_rectangle = new_bird.get_rect(center = (bird_rectangle.centerx, bird_rectangle.centery))
    return new_bird, new_bird_rectangle

def draw_score():
    score_point = font_game.render("Score: " + str(score), True, WHITE) 
    screen.blit(score_point, (10, 10))
    
def score_increase(pipe_list, score):
    for pipes in pipe_list:
        if pipes.centerx == 140:
            score += 0.5
            score_sound.play()
    return int(score)

def draw_game_over():
    score_point = font_game.render("Score: " + str(score), True, WHITE) 
    hight_score_point = font_game.render("Hight Score: " + str(hight_score), True, WHITE)
    game_over_image = pygame.image.load(resource_path('assets/gameover.png'))
    game_over_image = pygame.transform.scale(game_over_image, (288, 63))
    replay = font_game_small.render('Space to Replay', True, WHITE)
    esc = font_game_smallest.render('Esc to come back Menu', True, WHITE)
    troll = font_troll.render('Ban choi ga VCL', True, GRAY)
    cre = font_cre.render('NSTCrystal', True, WHITE)
    # 189 
    score_rectangle = score_point.get_rect(center = (189,480))
    hight_score_rectangle = hight_score_point.get_rect(center = (189, 430))
    game_over_image_rectangle = game_over_image.get_rect(center = (189, 100))
    replay_rectangle = replay.get_rect(center = (189, 250))
    
    screen.blit(score_point, score_rectangle)
    screen.blit(hight_score_point, hight_score_rectangle)
    screen.blit(game_over_image, game_over_image_rectangle)
    screen.blit(replay, replay_rectangle)
    screen.blit(esc, (5, 5))
    screen.blit(troll, (5, 650))
    screen.blit(cre, (275, 655))
    

def draw_menu():
    menu_image = pygame.image.load(resource_path('assets/message.png')).convert_alpha()
    menu_image = pygame.transform.scale(menu_image, (290, 420))
    menu_image_rectangle = menu_image.get_rect(center = (189, 290))
    screen.blit(menu_image, menu_image_rectangle)


# variable game 
screen = pygame.display.set_mode((378,672))
pygame.display.set_caption("Flappy Bird")
clock = pygame.time.Clock()
# bool
running = True
menu = True
pause = False
game_over = False
gravity = 0.2
# font
font_game = pygame.font.Font(resource_path('fonts/04B_19.TTF'), 34)
font_game_small = pygame.font.Font(resource_path('fonts/04B_19.TTF'), 26)
font_game_smallest = pygame.font.Font(resource_path('fonts/04B_19.TTF'), 18)
font_cre = pygame.font.Font(resource_path('fonts/04B_19.TTF'), 17)
font_troll = pygame.font.Font(resource_path('fonts/04B_19.TTF'), 15)

# score
score = 0
hight_score = 0
# color
GREEN = (0, 238, 118)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
GRAY = (128,128,128)

# scale 1.75 all
# background
background = pygame.image.load(resource_path('assets/background-night.png')).convert()
background = pygame.transform.scale(background, (378, 672))
# floor
floor = pygame.image.load(resource_path('assets/floor.png')).convert()
floor = pygame.transform.scale(floor, (588, 196))
floor_x_position = 0
# bird
bird_down = pygame.image.load(resource_path('assets/yellowbird-downflap.png')).convert_alpha()
bird_mid = pygame.image.load(resource_path('assets/yellowbird-midflap.png')).convert_alpha()
bird_top = pygame.image.load(resource_path('assets/yellowbird-upflap.png')).convert_alpha()
# bird = pygame.image.load('assets/yellowbird-midflap.png').convert_alpha()
bird_list = [bird_down, bird_mid, bird_top]
bird_wing = 0
bird = bird_list[bird_wing]
bird = pygame.transform.scale(bird, (52, 32))
bird_rectangle = bird.get_rect(center = (150, 280))
bird_movement = 0
bird_flap = pygame.USEREVENT + 1
pygame.time.set_timer(bird_flap, 200)
# pipe
pipe = pygame.image.load(resource_path('assets/pipe-green.png'))
pipe = pygame.transform.scale(pipe, (68, 492))
pipe_list = []
spawn_pipe = pygame.USEREVENT
pygame.time.set_timer(spawn_pipe, 1200) #create pipe after 1.2 seconds
pipe_height = [240, 260, 280, 300, 320, 340, 360, 380, 400]


# sound
flap_sound = pygame.mixer.Sound(resource_path('sound/sfx_wing.wav'))
hit_sound = pygame.mixer.Sound(resource_path('sound/sfx_hit.wav'))
die_sound = pygame.mixer.Sound(resource_path('sound/sfx_die.wav'))
score_sound = pygame.mixer.Sound(resource_path('sound/sfx_point.wav'))

while running:
    clock.tick(60)
    
    if menu == False:
        if pause == False:
            # draw background
            screen.blit(background, (0, 0))
            
            # draw pipe
            pipe_list = pipe_space(pipe_list)
            draw_pipe(pipe_list)
            # delete pipe
            delete_pipe(pipe_list)
            
            # draw bird
            if game_over == False:
                bird_movement += gravity
                bird_rectangle.centery += bird_movement
                if check_collision(pipe_list):
                    game_over = True
                rotated_bird = rotate_bird(bird)
                score = score_increase(pipe_list, score) #score increase
            else:
                if bird_rectangle.bottom < 526:
                    bird_movement += gravity
                    bird_rectangle.centery += bird_movement
            screen.blit(rotated_bird, bird_rectangle)
            # print(bird_rectangle.bottom)
                
                    
            
            # draw the floor moving to the left
            if bird_rectangle.bottom < 526:
                floor_x_position -= 5.1
                if floor_x_position <= -378:
                    floor_x_position = 0
            draw_floor()
        if game_over == False:
            draw_score()
        else:
            if score > hight_score:
                hight_score = score
            if bird_rectangle.bottom >= 526:
                draw_game_over()
    else:
        screen.blit(background, (0, 0))
        draw_menu()
        
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                # birds fly up
                if pause == False and game_over == False and menu == False:
                    bird_movement = 0
                    bird_movement -= 6
                    flap_sound.play()
                # replay
                elif menu == True:
                    menu = False
                    game_over = False
                    pipe_list = []
                    bird_rectangle = bird.get_rect(center = (150, 280))
                    bird_movement = 0
                    bird_movement -= 6
                    flap_sound.play()
                    score = 0
                elif game_over == True and bird_rectangle.bottom >= 526:
                    game_over = False
                    pipe_list = []
                    bird_rectangle = bird.get_rect(center = (150, 280))
                    bird_movement = 0
                    bird_movement -= 6
                    flap_sound.play()
                    score = 0
            if event.key == pygame.K_ESCAPE:
                if pause == False and game_over == False and menu == False:
                    pause = True
                elif game_over == True:
                    menu = True
                elif pause == True:
                    pause = False
        if event.type == spawn_pipe:
            if pause == False and game_over == False:
                pipe_list.extend(create_pipe())
        if event.type == bird_flap:
            if pause == False and game_over == False:
                if bird_wing < 2:
                    bird_wing += 1
                else:
                    bird_wing = 0
                bird, bird_rectangle = bird_animation()
                
    pygame.display.flip()
pygame.quit()