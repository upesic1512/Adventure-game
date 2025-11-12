import random
from pgzero.rect import Rect
from actors.player import Player
from actors.bee import Bee
from actors.coin import Coin
from pgzero.actor import Actor
from pgzero.rect import Rect




class Game:
    def __init__(self, music, sounds):
        self.music = music
        self.sounds = sounds

        self.player = Player()
        self.bee = Bee()
        self.coin = Coin()

        self.blocks = []
        self.block_timeout = 0
        self.score = 0

        self.gameOver = False
        self.gameActive = False
        self.gameStartScreen = True
        self.musicOn = True
        self.soundOn = True

        self.green = (50, 205, 50)
        self.red = (255, 0, 0)
        self.yellow = (255, 223, 0)

        self.start_button_rect = Rect((300, 200), (200, 60))
        self.music_button_rect = Rect((300, 280), (200, 60))
        self.sound_button_rect = Rect((300, 360), (200, 60))
        self.exit_button_rect = Rect((300, 440), (200, 60))
        self.play_again_button_rect = Rect((300, 300), (200, 60))
        self.main_menu_button_rect = Rect((300, 380), (200, 60))

        if self.musicOn:
            self.music.play("run")

    # --- Crtanje ---
    def draw(self, screen):
        if self.gameStartScreen:
            self.draw_start_menu(screen)
        elif self.gameActive:
            self.draw_game(screen)
        elif self.gameOver:
            self.draw_gameover(screen)

    def draw_button(self, screen, rect, text, color):
        screen.draw.filled_rect(rect, color)
        screen.draw.text(text, center=rect.center, fontsize=32, color="black")

    def draw_start_menu(self, screen):
        screen.clear()
        screen.blit("start_bg", (0, 0))
        screen.draw.text("MAIN MENU", center=(400, 120), fontsize=64, color="white", owidth=3, ocolor="black")

        self.draw_button(screen, self.start_button_rect, "START GAME", self.green)
        music_color = self.yellow if self.musicOn else self.red
        self.draw_button(screen, self.music_button_rect, f"MUSIC: {'ON' if self.musicOn else 'OFF'}", music_color)
        sound_color = self.yellow if self.soundOn else self.red
        self.draw_button(screen, self.sound_button_rect, f"SOUND: {'ON' if self.soundOn else 'OFF'}", sound_color)
        self.draw_button(screen, self.exit_button_rect, "EXIT", self.red)

    def draw_game(self, screen):
        screen.clear()
        screen.blit("bg", (0, 0))
        self.bee.draw()
        self.player.draw()
        self.coin.draw()
        screen.draw.text(f"Score: {self.score}", (20, 20), owidth=5, color=self.green)
        for block in self.blocks:
            block.draw()

    def draw_gameover(self, screen):
        screen.clear()
        screen.blit("gameover_bg", (0, 0))
        text = "YOU WIN!" if self.score >= 5 else "GAME OVER!"
        color = "green" if self.score >= 5 else "red"
        screen.draw.text(text, center=(400, 160), fontsize=48, color=color, owidth=3)
        screen.draw.text(f"SCORE: {self.score}", center=(400, 220), fontsize=36, color="yellow", owidth=3)
        self.draw_button(screen, self.play_again_button_rect, "PLAY AGAIN", self.green)
        self.draw_button(screen, self.main_menu_button_rect, "MAIN MENU", self.yellow)

    # --- Mehanika ---
    def update(self, dt, keyboard):
        if not self.gameActive:
            return

        if self.score >= 5:
            self.gameActive = False
            self.gameOver = True

        self.bee.move()
        self.coin.move()
        self.player.update_position()

        if keyboard.space:
            self.player.heihgJump(self.soundOn, self.sounds)
        if keyboard.up:
            self.player.lowJump(self.soundOn, self.sounds)
    

        if self.player.colliderect(self.coin):
            if self.soundOn:
                self.sounds.coin.play()
            self.score += 1
            self.coin.x = random.randint(800, 2500)
            self.coin.y = random.randint(100, 400)

        if self.player.colliderect(self.bee):
            self.player.image = "player_hurt"
            if self.soundOn:
                self.sounds.sting.play()
            self.score -= 1
            self.bee.x = random.randint(800, 2500)
            self.bee.y = random.randint(100, 400)

        self.block_timeout += 1
        if self.block_timeout > random.randint(60, 4000):
            blockNumber = random.randint(0, 2)
            block = Actor(["block1", "block2", "block3"][blockNumber], (800, 485 - blockNumber * 30))
            self.blocks.append(block)
            self.block_timeout = 0

        for block in list(self.blocks):
            block.x -= 8
            if block.right < 0:
                self.blocks.remove(block)

        if self.player.collidelist(self.blocks) != -1:
            if self.soundOn:
                self.sounds.gameover.play()
            self.gameOver = True
            self.gameActive = False
            self.blocks.clear()

        self.player.animate(dt)
        self.coin.animate(dt)
        self.bee.animate(dt)

    # --- Klik mišem ---
    def on_mouse_down(self, pos):
        if self.gameStartScreen:
            if self.start_button_rect.collidepoint(pos):
                self.score = 0
                self.gameStartScreen = False
                self.gameActive = True
            elif self.music_button_rect.collidepoint(pos):
                self.musicOn = not self.musicOn
                if self.musicOn:
                    self.music.play("run")
                else:
                    self.music.stop()
            elif self.sound_button_rect.collidepoint(pos):
                self.soundOn = not self.soundOn
            elif self.exit_button_rect.collidepoint(pos):
                exit()

        elif self.gameOver:
            if self.play_again_button_rect.collidepoint(pos):
                self.score = 0
                self.gameOver = False
                self.gameActive = True
            elif self.main_menu_button_rect.collidepoint(pos):
                self.score = 0
                self.gameOver = False
                self.gameStartScreen = True
