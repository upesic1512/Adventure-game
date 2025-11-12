import random
from .animated_actor import AnimatedActor

class Coin(AnimatedActor):
    def __init__(self):
        x = random.randint(800, 2500)
        y = random.randint(100, 400)
        super().__init__("coin1", x, y, ["coin1", "coin2", "coin3", "coin4", "coin5", "coin6"], 0.1)

    def move(self):
        self.left -= 4
        if self.x < -50:
            self.x = random.randint(800, 2500)
            self.y = random.randint(100, 400)
