import pygame, random

pygame.init()

WINDOW_WIDTH, WINDOW_HEIGHT = 945, 600
display_surface = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption("Balls Game")

#Set up  the clock for a decent framerate
FPS = 60
clock = pygame.time.Clock()

#Set Game variables
PLAYER_STARTING_LIVES = 5
BALLS_STARTING_VELOCITY = 3
BALLS_ACCELERATION = 0.5

score = 0
player_lives = PLAYER_STARTING_LIVES
ball_velocity = BALLS_STARTING_VELOCITY
ball_dx = random.choice([-1, 1])
ball_dy = random.choice([-1, 1])

#Set up  the colors
RED = (255, 0, 0)
YELLOW = (37, 150, 190)
BLUE = (0, 0, 255)

#Set up  the fonts
font = pygame.font.Font("DripOctober-vm0JA.ttf", 32)

#Set Text
title_text = font.render("Balls Game", True, BLUE)
title_rect = title_text.get_rect()
title_rect.topleft = (50,10)

score_text = font.render("Score: " + str(score), True, YELLOW)
score_rect = score_text.get_rect()
score_rect.topright = (WINDOW_WIDTH - 50, 10)

lives_text = font.render("Lives: " + str(player_lives), True, YELLOW)
lives_rect = lives_text.get_rect()
lives_rect.topright = (WINDOW_WIDTH - 50, 50)

game_over_text = font.render("GAME OVER", True, BLUE, YELLOW)
game_over_rect = game_over_text.get_rect()
game_over_rect.center = (WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2)

continue_text = font.render("Click anywhere to play again", True, YELLOW, BLUE)
continue_rect = continue_text.get_rect()
continue_rect.center = (WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 + 64)

#Set up  sounds
click_sound = pygame.mixer.Sound("Click_sound.wav")
miss_sound = pygame.mixer.Sound("Miss_Sound.wav")
pygame.mixer.music.load("Song.wav")

#Set images
background_image = pygame.image.load("Background.png")
# Scale background to match the window size so it fills the display
background_image = pygame.transform.scale(background_image, (WINDOW_WIDTH, WINDOW_HEIGHT))
background_rect = background_image.get_rect()
background_rect.topleft = (0,0)

# Load balls image and scale it down while preserving aspect ratio.
# Change BALL_IMAGE_SCALE (fraction of window width) to make the ball bigger/smaller.
BALL_IMAGE_SCALE = 0.10  # 10% of window width by default
balls_image = pygame.image.load("Balls.png")
orig_w, orig_h = balls_image.get_size()
target_w = max(1, int(WINDOW_WIDTH * BALL_IMAGE_SCALE))
scale_factor = target_w / orig_w
target_h = max(1, int(orig_h * scale_factor))
# Use smoothscale for better quality when resizing (falls back if not available)
try:
    balls_image = pygame.transform.smoothscale(balls_image, (target_w, target_h))
except AttributeError:
    balls_image = pygame.transform.scale(balls_image, (target_w, target_h))
balls_rect = balls_image.get_rect()
balls_rect.center = (WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2)



#The main game 
pygame.mixer.music.play(-1)
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            
        #A click is made
        if event.type == pygame.MOUSEBUTTONDOWN:
            mouse_x, mouse_y = event.pos
            #Check if the click is on the balls
            if balls_rect.collidepoint(mouse_x, mouse_y):
                click_sound.play()
                score += 1
                ball_velocity += BALLS_ACCELERATION
                #Update score text
                score_text = font.render("Score: " + str(score), True, YELLOW)
                #Reposition the balls randomly
                previous_dx = ball_dx
                previous_dy = ball_dy
                while(ball_dx == previous_dx and ball_dy == previous_dy):
                    ball_dx = random.choice([-1,1])
                    ball_dy = random.choice([-1,1])

            else:
                miss_sound.play()
                player_lives -= 1
                #Update lives text
                lives_text = font.render("Lives: " + str(player_lives), True, YELLOW)
                if player_lives <= 0:
                    #Game over
                    display_surface.blit(game_over_text, game_over_rect)
                    display_surface.blit(continue_text, continue_rect)
                    pygame.display.update()
                    pygame.mixer.music.stop()
                    waiting = True
                    while waiting:
                        for event in pygame.event.get():
                            if event.type == pygame.QUIT:
                                waiting = False
                                running = False
                            if event.type == pygame.MOUSEBUTTONDOWN:
                                #Reset the game variables
                                score = 0
                                player_lives = PLAYER_STARTING_LIVES
                                ball_velocity = BALLS_STARTING_VELOCITY
                                ball_dx = random.choice([-1, 1])
                                ball_dy = random.choice([-1, 1])
                                #Update texts
                                score_text = font.render("Score: " + str(score), True, YELLOW)
                                lives_text = font.render("Lives: " + str(player_lives), True, YELLOW)
                                pygame.mixer.music.play(-1)
                                waiting = False

    #Move the balls
    balls_rect.x += ball_dx * ball_velocity
    balls_rect.y += ball_dy * ball_velocity
    #Bounce the balls off the walls
    if balls_rect.left <= 0 or balls_rect.right >= WINDOW_WIDTH:
        ball_dx *= -1
    if balls_rect.top <= 0 or balls_rect.bottom >= WINDOW_HEIGHT:
        ball_dy *= -1   
    


    # Clear screen, draw background and game objects in the correct order
    display_surface.fill((0, 0, 0))
    display_surface.blit(background_image, background_rect)
    display_surface.blit(balls_image, balls_rect)
    display_surface.blit(title_text, title_rect)
    display_surface.blit(score_text, score_rect)
    display_surface.blit(lives_text, lives_rect)

    pygame.display.update()
    clock.tick(FPS)

pygame.quit()
