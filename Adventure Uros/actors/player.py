from .animated_actor import AnimatedActor

class Player(AnimatedActor):
    def __init__(self):
        super().__init__("player_stand", 150, 460, ["player_walk1", "player_walk2"], 0.1)
        self.velocity = 0
        self.gravity = 1

    def heihgJump(self, soundOn, sounds):
        if self.y == 460:
            if soundOn:
                sounds.jump.play()
            self.image = "player_jump"
            self.velocity = -26
    
    def lowJump(self, soundOn, sounds):
        if self.y == 460:
            if soundOn:
                sounds.jump.play()
            self.image = "player_jump"
            self.velocity = -20

    def update_position(self):
        self.y += self.velocity
        self.velocity += self.gravity
        if self.y > 460:
            self.velocity = 0
            self.y = 460
