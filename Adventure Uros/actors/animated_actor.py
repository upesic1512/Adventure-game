from pgzero.actor import Actor

class AnimatedActor(Actor):
    def __init__(self, image, x, y, images, animation_speed):
        super().__init__(image, (x, y))
        self.images = images
        self.current_frame = 0
        self.time_elapsed = 0
        self.animation_speed = animation_speed

    def animate(self, dt):
        self.time_elapsed += dt
        if self.time_elapsed > self.animation_speed:
            self.time_elapsed = 0
            self.current_frame = (self.current_frame + 1) % len(self.images)
            self.image = self.images[self.current_frame]
