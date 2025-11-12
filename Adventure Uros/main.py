import pgzrun
from game import Game

game = Game(music, sounds)

def draw():
    game.draw(screen)

def update(dt):
    game.update(dt, keyboard)

def on_mouse_down(pos):
    game.on_mouse_down(pos)

pgzrun.go()
