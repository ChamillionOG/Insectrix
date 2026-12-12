from main import effect_manager

import random
import math

class Petal:
    def __init__(self, scale_y, load_scaled):
        self.y = random.uniform(0, scale_y)
        self.size = random.uniform(1, 3)
        self.life = 3000

        self.image = load_scaled("assets/images/placeholder_icon.png", 64, 64)
        self.rect = self.image.get_rect()

    def update(self, dt, time):
        self.y += 0.5 * dt * 60
        self.x += math.sin((time + self.y) * 0.002) * 0.5
        self.life -= dt * 60

    def clicked(self, mouse_pos):
        if self.rect.collidepoint(mouse_pos):
            effect_manager.trigger("flower")

    def draw(self, screen):
        screen.blit(self.image, (0, self.y))