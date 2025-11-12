import random
from .animated_actor import AnimatedActor

class Bee(AnimatedActor):
    def __init__(self):
        x = random.randint(800, 2500)
        y = random.randint(100, 400)
        super().__init__("bee1", x, y, ["bee1", "bee2", "bee3", "bee4", "bee5", "bee6"], 0.1)

    def move(self):
        self.left -= 6
        if self.x < -50:
            self.x = random.randint(800, 2500)
            self.y = random.randint(100, 400)
