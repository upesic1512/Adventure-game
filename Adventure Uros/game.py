import random
import pgzero


# Setting game window and title
WIDTH = 800
HEIGHT = 600
TITLE = "Adventure Uros"


# Actor is a Pygame Zero object representing a sprite.


# setting player animation for walking and position
player = Actor("player_stand")
player.x = 150
player.y = 460
player.images = ["player_walk1", "player_walk2"]
player.current_frame = 0
player.time_elapsed = 0

#setting bee position and animation

bee = Actor("bee1")
bee.x = random.randint(800, 2500)
bee.y = random.randint(100, 400)
bee.images = ["bee1", "bee2", "bee3", "bee4", "bee5", "bee6"]
bee.current_frame = 0
bee.time_elapsed = 0

# setting coin animation and position

coin = Actor("coin1")
coin.x = random.randint(800, 2500)
coin.y = random.randint(100, 400)
coin.images = ["coin1", "coin2", "coin3", "coin4", "coin5", "coin6"]
coin.current_frame = 0
coin.time_elapsed = 0


blocks = []
block_timeout = 0

#game variables

player_animation_speed = 0.1
coin_animation_speed = 0.1
bee_animation_speed = 0.1
velocity = 0
gravity = 1
score = 0

#colors 

green = (50, 205, 50)
red = (255, 0, 0)
yellow = (255, 223, 0)
gray = (60, 60, 60)
white = (255, 255, 255)


#game states

gameOver = False
gameActive = False
gameStartScreen = True

#music and sound settings
musicOn = True
soundOn = True

#butttons

start_button_rect = Rect((300, 200), (200, 60))
music_button_rect = Rect((300, 280), (200, 60))
sound_button_rect = Rect((300, 360), (200, 60))
exit_button_rect = Rect((300, 440), (200, 60))
play_again_button_rect = Rect((300, 300), (200, 60))
main_menu_button_rect = Rect((300, 380), (200, 60))



if musicOn:
    music.play("run")
else:
    music.stop()

#drawing screens for menu, game and game overs states

def draw():
    if gameStartScreen:
        draw_start_menu()
    elif gameActive:
        draw_game()
    elif gameOver:
        draw_gameover()


def draw_start_menu():
    screen.clear()
    screen.blit("start_bg", (0, 0))
    screen.draw.text("MAIN MENU", center=(400, 120), fontsize=64, color="white", owidth=3, ocolor="black")

   
    draw_button(start_button_rect, "START GAME", green)
   
    music_color = yellow if musicOn else red
    draw_button(music_button_rect, f"MUSIC: {'ON' if musicOn else 'OFF'}", music_color)


    sound_color = yellow if soundOn else red
    draw_button(sound_button_rect, f"SOUND: {'ON' if soundOn else 'OFF'}", sound_color)

    draw_button(exit_button_rect, "EXIT", red)


def draw_button(rect, text, color):
    screen.draw.filled_rect(rect, color)
    screen.draw.text(text, center=rect.center, fontsize=32, color="black")


def draw_game():
    screen.clear()
    screen.blit("bg", (0, 0))
    bee.draw()
    player.draw()
    coin.draw()
    screen.draw.text("Score: " + str(score), (20, 20), owidth=5, color=green)
    for block in blocks:
        block.draw()


def draw_gameover():
    screen.clear()
    screen.blit("gameover_bg", (0, 0))
    
    if score >= 5:
        screen.draw.text("YOU WIN!", center=(400, 160), owidth=3, fontsize=48, color="green")
    else:
        screen.draw.text("GAME OVER!", center=(400, 160), owidth=3, fontsize=48, color="red")
    
    screen.draw.text("SCORE: " + str(score), center=(400, 220), owidth=3, fontsize=36, color="yellow")
    
    
    draw_button(play_again_button_rect, "PLAY AGAIN", green)
    draw_button(main_menu_button_rect, "MAIN MENU", yellow)

    #game mehanics

def update(dt):
    global velocity, score, block_timeout, gameOver, gameActive, gameStartScreen

    if gameActive:
        if score >= 5:
            gameActive = False
            gameOver = True

        bee.left -= 6
        coin.left -= 4

        if bee.x < -50:
            bee.x = random.randint(800, 2500)
            bee.y = random.randint(100, 400)
        if coin.x < -50:
            coin.x = random.randint(800, 2500)
            coin.y = random.randint(100, 400)

        if keyboard.space and player.y == 460:
            if soundOn:
                sounds.jump.play()
            player.image = "player_jump"
            velocity = -26
        if keyboard.up and player.y == 460:
            if soundOn:
                sounds.jump.play()
            player.image = "player_jump"
            velocity = -20

        player.y += velocity
        velocity += gravity

        if player.y > 460:
            velocity = 0
            player.y = 460

        if player.colliderect(coin):
            if soundOn:
                sounds.coin.play()
            score += 1
            coin.x = random.randint(800, 2500)
            coin.y = random.randint(100, 400)

        if player.colliderect(bee):
            player.image = "player_hurt"
            if soundOn:
                sounds.sting.play()
            score -= 1
            bee.x = random.randint(800, 2500)
            bee.y = random.randint(100, 400)

        block_timeout += 1
        if block_timeout > random.randint(60, 4000):
            blockNumber = random.randint(0, 2)
            if blockNumber == 0:
                block = Actor("block1", (800, 485))
            elif blockNumber == 1:
                block = Actor("block2", (800, 455))
            else:
                block = Actor("block3", (800, 425))
            blocks.append(block)
            block_timeout = 0

        for block in blocks:
            block.x -= 8
            if block.right < 0:
                blocks.remove(block)

        if player.collidelist(blocks) != -1:
            if soundOn:
                sounds.gameover.play()
            gameOver = True
            gameActive = False
            blocks.clear()

        
        animate(player, dt, player_animation_speed)
        animate(coin, dt, coin_animation_speed)
        animate(bee, dt, bee_animation_speed)

        if keyboard.down:
            if soundOn:
                sounds.slide.play()
            player.image = "player_slide"
            player.y += 10
            if player.y > 460:
                player.y = 460

   


def animate(obje, dt, speed):
    obje.time_elapsed += dt
    if obje.time_elapsed > speed:
        obje.time_elapsed = 0
        obje.current_frame = (obje.current_frame + 1) % len(obje.images)
        obje.image = obje.images[obje.current_frame]

#buttons click
def on_mouse_down(pos):
    global gameActive, gameStartScreen, gameOver, score, musicOn, soundOn

    if gameStartScreen:
        
        if start_button_rect.collidepoint(pos):
            score = 0
            gameStartScreen = False
            gameActive = True

        elif music_button_rect.collidepoint(pos):
            musicOn = not musicOn
            if musicOn:
                music.play("run")
            else:
                music.stop()

        elif sound_button_rect.collidepoint(pos):
            soundOn = not soundOn

        elif exit_button_rect.collidepoint(pos):
            exit()

    elif gameOver:
        
        if play_again_button_rect.collidepoint(pos):
            score = 0
            gameOver = False
            gameActive = True

        elif main_menu_button_rect.collidepoint(pos):
            score = 0
            gameOver = False
            gameStartScreen = True